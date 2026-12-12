#!/usr/bin/env bash
# Validate presets and pack filament/ + process/ into dist/ugh-k2-pro-presets.zip.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate.py
mkdir -p dist
rm -f dist/ugh-k2-pro-presets.zip
zip -qr dist/ugh-k2-pro-presets.zip filament process -i '*.json'
echo "wrote dist/ugh-k2-pro-presets.zip"
