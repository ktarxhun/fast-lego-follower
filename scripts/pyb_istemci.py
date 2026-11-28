#!/usr/bin/env python3
"""Surekli bagli BLE koprusu (/tmp/pyb3_kopru.sock) uzerinden script calistirir."""
import argparse
import os
import socket
import sys

SOCK_YOLU = "/tmp/pyb3_kopru.sock"


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--sock", default=SOCK_YOLU)
    p.add_argument("script")
    args = p.parse_args()

    script_abs = os.path.abspath(args.script)
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as s:
        s.connect(args.sock)
        s.sendall(f"RUN {script_abs}\n".encode("utf-8"))
        buf = b""
        while True:
            parca = s.recv(4096)
            if not parca:
                break
            buf += parca
            while b"\n" in buf:
                satir, buf = buf.split(b"\n", 1)
                print(satir.decode("utf-8", errors="replace"), flush=True)
        if buf:
            print(buf.decode("utf-8", errors="replace"), end="", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
