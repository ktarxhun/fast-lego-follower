#!/usr/bin/env bash
set -euo pipefail
SCRIPT="${1:-main.py}"
shift || true
exec pybricksdev run ble --name kuzeyking "$SCRIPT" "$@"
