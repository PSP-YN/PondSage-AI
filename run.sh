#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/server.py --host 127.0.0.1 --port "${PORT:-8765}"
