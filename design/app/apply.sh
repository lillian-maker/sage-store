#!/bin/sh
# Rebuild the App design reference: Sage-2.0 app at aecc23c plus the files in overlay/.
# Usage: design/app/apply.sh <path-to-Sage-2.0-clone> <target-dir>
set -eu
SAGE="$1"; OUT="$2"; HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
git -C "$SAGE" archive aecc23c app | tar -x -C "$OUT" --strip-components=1
cp -R "$HERE/overlay/." "$OUT/"
echo "Done. Next: cd $OUT && npm ci && npx vite --host 127.0.0.1 --port 5199"
