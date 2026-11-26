#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 scripts/build-index.py
node scripts/style-research.mjs
