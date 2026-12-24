#!/bin/sh
# tools/release.sh VERSION: IPS patch + README -> release/*.zip (run tools/extract.py and tools/build.py first)
set -eu
cd "$(dirname "$0")/.."
V="$1"; OUT="release/Cyber_Knight_PCE_EN_v$V"
rm -rf "$OUT" "$OUT.zip"; mkdir -p "$OUT"
python3 tools/ips.py orig.pce cyberknight_en.pce "$OUT/cyber-knight-en.ips"
{ cat docs/PATCHING.txt; echo; echo "Patched ROM: $(stat -f %z cyberknight_en.pce) bytes, SHA-1 $(shasum cyberknight_en.pce | cut -d' ' -f1)"; } > "$OUT/README.txt"
(cd release && zip -q -r "$(basename "$OUT").zip" "$(basename "$OUT")") && ls -la "$OUT" "$OUT.zip"
