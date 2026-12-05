#!/home/kuzey/.local/share/pipx/venvs/pybricksdev/bin/python
"""Surekli bagli Pybricks BLE koprusu (daemon).
Hub ile BLE baglantisini kesmeden tutar; boylece KZD BEKLE dongusu hic durmaz ve
Hub 3 dk otomatik uykuya gecmez. Unix soket (/tmp/pyb3_kopru.sock) uzerinden
RUN <script_yolu> isteklerini alip ciktiyi canli aktarir.
"""
import argparse
import asyncio
import os
import sys

from pybricksdev.ble import find_device
from pybricksdev.connections import ConnectionState
from pybricksdev.connections.pybricks import PybricksHubBLE

SOCK_YOLU = "/tmp/pyb3_kopru.sock"


class PybKopru:
    def __init__(self, hub_adi: str, log_dosya: str = ""):
        self.hub_adi = hub_adi
        self.log_dosya = log_dosya
        self.hub: PybricksHubBLE | None = None
        self.kilit = asyncio.Lock()

    def _canli_yaz(self, satir: str):
        if self.log_dosya:
            with open(self.log_dosya, "a", encoding="utf-8") as f:
                f.write(satir + "\n")

    async def canli_dinle(self):
        while True:
            if self.hub is not None and not self.kilit.locked():
                try:
                    if hasattr(self.hub, "_stdout_line_queue") and self.hub._stdout_line_queue is not None:
                        while not self.hub._stdout_line_queue.empty():
                            s = self.hub._stdout_line_queue.get_nowait()
                            self._canli_yaz(s)
                except Exception:
                    pass
            await asyncio.sleep(0.05)

    async def baglan(self) -> PybricksHubBLE:
        if self.hub is not None and self.hub.connection_state_observable.value == ConnectionState.CONNECTED:
            return self.hub
        print(f"[kopru] {self.hub_adi} araniyor...", flush=True)
        cihaz = await find_device(self.hub_adi)
        hub = PybricksHubBLE(cihaz)
        await hub.connect()
        self.hub = hub
        print(f"[kopru] {self.hub_adi} baglandi.", flush=True)
        return hub

    async def istemci_isle(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
        try:
            komut_b = await reader.readline()
            komut = komut_b.decode("utf-8", errors="replace").strip()
            if not komut:
                return
            if komut == "PING":
                hub = await self.baglan()
                writer.write(b"OK\n")
                await writer.drain()
                return
            if komut.startswith("RUN "):
                script = komut[4:].strip()
                async with self.kilit:
                    hub = await self.baglan()
                    try:
                        await hub.stop_user_program()
                    except Exception:
                        pass
                    await asyncio.sleep(0.2)
                    await hub.run(script, wait=False, print_output=False, line_handler=True)

                    satir_g = asyncio.create_task(hub.read_line())
                    dur_g = asyncio.create_task(hub._wait_for_user_program_stop())

                    while True:
                        bitti, _ = await asyncio.wait(
                            {satir_g, dur_g},
                            return_when=asyncio.FIRST_COMPLETED,
                        )
                        if satir_g in bitti:
                            try:
                                satir = satir_g.result()
                            except Exception as exc:
                                writer.write(f"[kopru] okuma kesildi: {exc}\n".encode())
                                await writer.drain()
                                break
                            writer.write((satir + "\n").encode("utf-8"))
                            await writer.drain()
                            if satir.strip() == "KZD BEKLE":
                                dur_g.cancel()
                                await asyncio.gather(dur_g, return_exceptions=True)
                                break
                            satir_g = asyncio.create_task(hub.read_line())
                        elif dur_g in bitti:
                            while not hub._stdout_line_queue.empty():
                                s = hub._stdout_line_queue.get_nowait()
                                writer.write((s + "\n").encode("utf-8"))
                            await writer.drain()
                            satir_g.cancel()
                            await asyncio.gather(satir_g, return_exceptions=True)
                            break
        except Exception as exc:
            try:
                writer.write(f"[kopru] HATA: {exc}\n".encode("utf-8"))
                await writer.drain()
            except Exception:
                pass
            # Baglanti koptuysa sonraki istekte yeniden baglanmasi icin sifirla
            if self.hub is not None and self.hub.connection_state_observable.value != ConnectionState.CONNECTED:
                self.hub = None
        finally:
            try:
                writer.close()
                await writer.wait_closed()
            except Exception:
                pass


async def sunucu_calistir(hub_adi: str, sock_yolu: str, log_dosya: str = ""):
    if os.path.exists(sock_yolu):
        os.unlink(sock_yolu)
    kopru = PybKopru(hub_adi, log_dosya=log_dosya)
    # Ilk acilista hemen baglan ve bekle
    try:
        hub = await kopru.baglan()
        if log_dosya and hasattr(hub, "_enable_line_handler"):
            hub._enable_line_handler()
    except Exception as exc:
        print(f"[kopru] Ilk baglanti uyarisi: {exc}", flush=True)

    dinle_g = asyncio.create_task(kopru.canli_dinle())
    server = await asyncio.start_unix_server(kopru.istemci_isle, path=sock_yolu)
    print(f"[kopru] Dinleniyor: {sock_yolu} (canli log: {log_dosya or 'kapali'})", flush=True)
    try:
        async with server:
            await server.serve_forever()
    finally:
        dinle_g.cancel()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", default="pyb-3")
    p.add_argument("--sock", default=SOCK_YOLU)
    p.add_argument("--log-dosya", default="")
    args = p.parse_args()
    try:
        asyncio.run(sunucu_calistir(args.name, args.sock, args.log_dosya))
    except KeyboardInterrupt:
        pass
    finally:
        if os.path.exists(args.sock):
            os.unlink(args.sock)


if __name__ == "__main__":
    sys.exit(main())
