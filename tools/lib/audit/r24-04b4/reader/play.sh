#!/bin/sh
# Seasons side by side, those already there skipped; every pitch kept beside each (.pit), and .probe from a probe copy.   reader/play.sh OUT_DIR ARM COPY LEVERS.json|{} SEED ...     from the repo's root (JOBS=4)
O=$1; A=$2; C=$3; L=$4; shift 4; [ -f "$L" ] && L=$(cat "$L"); mkdir -p $O; D=./tools/lib/audit; export O A C L D
for s in "$@"; do case $s in 104|105|106|107|108|109|11[0-9]|120|121) ;; *) echo "seed $s isn't allowed" >&2; exit 2;; esac; [ -f $O/$A-$s.json ] || echo $s; done | xargs -P ${JOBS:-4} -I{} sh -c 'if [ "$L" = "{}" ]; then set --; else set -- "--levers=$L"; fi; node -r $D/r24-04b2/hook.js -r $D/r24-04b2/reader2/dump.js -r $D/r24-04b4/hook.js $D/rule/season.js {} $O/$A-{}.json --root=$C "$@"'
