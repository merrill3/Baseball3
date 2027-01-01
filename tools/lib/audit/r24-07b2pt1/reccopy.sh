#!/bin/sh
# 7b2pt1 (726): a scratch copy of the repository's js/ and tools/ with every recorder of the two chains put back (recorders.patch: no lever, no draw).   sh reccopy.sh [/root/w/rpt]
set -e; H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../.." && pwd); C=${1:-/root/w/rpt}
case "$(realpath -m $C)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
rm -rf "$C"; mkdir -p "$C/tools/lib/audit"; cp -r "$R/js" "$R/index.html" "$C/"; cp "$R"/tools/*.js "$C/tools/"; cp "$R"/tools/lib/*.js "$C/tools/lib/"; (cd "$R/tools/lib"; for d in */; do [ $d = audit/ ] || cp -r $d "$C/tools/lib/"; done)
for d in "$R"/tools/lib/audit/*.js; do [ -f "$d" ] && cp "$d" "$C/tools/lib/audit/"; done; cp -r "$R/tools/lib/audit/r24arch" "$C/tools/lib/audit/"
for d in "$R"/tools/lib/audit/r24-07b2[fu]*; do n=$(basename $d); ls $d/*.js >/dev/null 2>&1 && mkdir -p "$C/tools/lib/audit/$n" && cp $d/*.js "$C/tools/lib/audit/$n/" || true; done
cd "$C"; patch -s -p1 --no-backup-if-mismatch < "$H/recorders.patch"; node --check js/core/ball.js; node --check js/core/pitch.js; echo "$C ready"
