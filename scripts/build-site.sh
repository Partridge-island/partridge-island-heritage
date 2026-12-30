#!/usr/bin/env bash
set -euo pipefail

OUT_DIR="${1:-/tmp/site}"
MKDOCS_BIN="${MKDOCS_BIN:-mkdocs}"
STAGE_DIR="_build_docs"

rm -rf "$STAGE_DIR"
mkdir -p "$STAGE_DIR"

for item in README.md CREDITS.md LICENSE.md images assets 0* 1*; do
  if [ -e "$item" ]; then
    cp -a "$item" "$STAGE_DIR/"
  fi
done

trap 'rm -rf "$STAGE_DIR"' EXIT

NO_MKDOCS_2_WARNING=1 "$MKDOCS_BIN" build --strict --site-dir "$OUT_DIR"
PYTHON_BIN=python3
if [ "$MKDOCS_BIN" != "mkdocs" ] && [ -x "$(dirname "$MKDOCS_BIN")/python" ]; then
  PYTHON_BIN="$(dirname "$MKDOCS_BIN")/python"
fi
"$PYTHON_BIN" scripts/fix-html-links.py "$OUT_DIR"
