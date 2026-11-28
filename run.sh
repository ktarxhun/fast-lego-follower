#!/usr/bin/env bash
# Kullanim: ./run.sh [script.py] [pybricksdev ek argumanlari]
# Hub secimi: HUB=pyb-3 ./run.sh pyb3_main.py  (varsayilan: kuzeyking)
set -euo pipefail
SCRIPT="${1:-main.py}"
shift || true
if [ "${HUB:-kuzeyking}" = "pyb-3" ] && [ "$#" -eq 0 ]; then
  if [ -S /tmp/pyb3_kopru.sock ]; then
    exec python3 scripts/pyb_istemci.py "$SCRIPT"
  fi
  exec /home/kuzey/.local/share/pipx/venvs/pybricksdev/bin/python scripts/pyb_calistir.py --name "$HUB" "$SCRIPT"
fi
exec pybricksdev run ble --name "${HUB:-kuzeyking}" "$SCRIPT" "$@"
