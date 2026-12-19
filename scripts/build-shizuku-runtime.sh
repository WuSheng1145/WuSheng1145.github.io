#!/usr/bin/env bash
set -euo pipefail
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
git clone --depth 1 https://github.com/xiazeyu/live2d-widget.js.git "$WORK/live2d-widget"
cd "$WORK/live2d-widget"
python3 "$GITHUB_WORKSPACE/scripts/patch-live2d-widget.py"
npm install --no-audit --no-fund
npm run build:prod
DEST="$GITHUB_WORKSPACE/assets/live2d/runtime"
mkdir -p "$DEST"
cp lib/L2Dwidget.min.js "$DEST/"
cp lib/L2Dwidget."*".min.js "$DEST/" 2>/dev/null || true
cp lib/manifest.json "$DEST/" 2>/dev/null || true
cp LICENSE "$DEST/LICENSE" 2>/dev/null || true
