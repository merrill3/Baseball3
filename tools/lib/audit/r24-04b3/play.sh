#!/bin/sh
# Seasons four at a time, those already there skipped; only seeds 104 to 109.   r24-04b3/play.sh OUT_DIR ARM COPY LEVERS.json|{} SEED ...     from the repo's root
O=$1; A=$2; C=$3; L=$4; shift 4; [ -f "$L" ] && L=$(cat "$L"); mkdir -p $O; export O A C L
for s in "$@"; do case $s in 104|105|106|107|108|109) ;; *) echo "seed $s isn't allowed" >&2; exit 2;; esac; [ -f $O/$A-$s.json ] || echo $s; done | xargs -P ${JOBS:-4} -I{} sh -c 'if [ "$L" = "{}" ]; then set --; else set -- "--levers=$L"; fi; node -r ./tools/lib/audit/r24-04b3/dump.js tools/lib/audit/rule/season.js {} $O/$A-{}.json --root=$C "$@"'
