#!/usr/bin/env bash
# Kullanim: ./run.sh [script.py] [pybricksdev ek argumanlari]
# Hub secimi: HUB=pyb-3 ./run.sh tests/pyb3_port_tani.py  (varsayilan: kuzeyking)
set -euo pipefail
SCRIPT="${1:-main.py}"
shift || true
exec pybricksdev run ble --name "${HUB:-kuzeyking}" "$SCRIPT" "$@"
