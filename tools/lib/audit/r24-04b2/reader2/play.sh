#!/bin/sh
# Seasons four at a time with hook.js and dump.js; those already there are skipped.   reader2/play.sh OUT_DIR ARM COPY LEVERS.json|{} SEED ...     from the repo's root
O=$1; A=$2; C=$3; L=$4; shift 4; [ -f "$L" ] && L=$(cat "$L"); mkdir -p $O; D=./tools/lib/audit/r24-04b2; export O A C L D
for s in "$@"; do [ -f $O/$A-$s.json ] || echo $s; done | xargs -P 4 -I{} sh -c 'if [ "$L" = "{}" ]; then set --; else set -- "--levers=$L"; fi; node -r $D/hook.js -r $D/reader2/dump.js tools/lib/audit/rule/season.js {} $O/$A-{}.json --root=$C "$@"'
