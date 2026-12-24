#!/bin/sh
# Seasons four at a time, those already stored skipped, each summed up by sum.py; the pitch files stay in PIT_DIR.   r24-04b4/play.sh PIT_DIR ARM COPY LEVERS.json|{} SEED ...     from the repo's root
P=$1; A=$2; C=$3; L=$4; shift 4; [ -f "$L" ] && L=$(cat "$L"); H=tools/lib/audit/r24-04b4; O=$H/out/seasons; mkdir -p $O $P; export P A C L H O
for s in "$@"; do [ -f $O/$A-$s.corner.json ] || echo $s; done | xargs -P 4 -I{} sh -c 'if [ "$L" = "{}" ]; then set --; else set -- "--levers=$L"; fi; node -r ./tools/lib/audit/r24-04b2/reader2/dump.js -r ./$H/hook.js tools/lib/audit/rule/season.js {} $P/$A-{}.json --root=$C "$@" && python3 $H/sum.py $P/$A-{}.pit && mv $P/$A-{}.json $O/'
