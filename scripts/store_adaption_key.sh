#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
read -rsp 'Paste Adaption API key (input hidden): ' KEY
printf '\n'
if [[ ! "$KEY" =~ ^pt_live_[A-Za-z0-9_-]+$ ]]; then
  echo 'Key format did not match expected pt_live_ prefix; nothing saved.' >&2
  unset KEY
  exit 1
fi
umask 077
printf 'ADAPTION_API_KEY=%s\n' "$KEY" > "$ROOT/.env"
unset KEY
chmod 600 "$ROOT/.env"
echo 'Saved local Adaption key to .env with permissions 600. Do not commit this file.'
