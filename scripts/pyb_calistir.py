#!/home/kuzey/.local/share/pipx/venvs/pybricksdev/bin/python
"""Pybricks BLE calistirici: eski bekleme programini durdurur, yenisini baslatir,
KZD BEKLE satirini gorunce Hub'daki programi durdurmadan BLE baglantisini keser."""
import argparse
import asyncio
import sys

from pybricksdev.ble import find_device
from pybricksdev.connections.pybricks import PybricksHubBLE


async def calistir(hub_adi: str, script_yolu: str) -> int:
    print(f"Searching for {hub_adi}...", flush=True)
    cihaz = await find_device(hub_adi)
    hub = PybricksHubBLE(cihaz)
    await hub.connect()
    try:
        # Once varsa arka planda uyanik bekleyen programi durdur
        await hub.stop_user_program()
        await asyncio.sleep(0.2)

        await hub.run(script_yolu, wait=False, print_output=False, line_handler=True)

        satir_gorev = asyncio.create_task(hub.read_line())
        dur_gorev = asyncio.create_task(hub._wait_for_user_program_stop())

        while True:
            bitti, _ = await asyncio.wait(
                {satir_gorev, dur_gorev},
                return_when=asyncio.FIRST_COMPLETED,
            )
            if satir_gorev in bitti:
                try:
                    satir = satir_gorev.result()
                except Exception:
                    break
                print(satir, flush=True)
                if satir.strip() == "KZD BEKLE":
                    dur_gorev.cancel()
                    break
                satir_gorev = asyncio.create_task(hub.read_line())
            elif dur_gorev in bitti:
                # Kuyrukta bekleyen son satirlari da bosalt
                while not hub._stdout_line_queue.empty():
                    print(hub._stdout_line_queue.get_nowait(), flush=True)
                satir_gorev.cancel()
                break
        return 0
    finally:
        await hub.disconnect()


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--name", required=True)
    p.add_argument("script")
    args = p.parse_args()
    return asyncio.run(calistir(args.name, args.script))


if __name__ == "__main__":
    sys.exit(main())
