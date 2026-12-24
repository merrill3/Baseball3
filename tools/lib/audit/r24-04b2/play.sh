#!/bin/sh
# Seasons four at a time, those already stored skipped.   tools/lib/audit/r24-04b2/play.sh ARM COPY [LEVERS.json] SEED ...      from the repo's root
A=$1; C=$2; shift 2; L='{}'; case "$1" in *.json) L=$(cat "$1"); shift;; esac; D=tools/lib/audit/r24-04b2/out/seasons; mkdir -p $D; export A C L D
for s in "$@"; do [ -f $D/$A-$s.json ] || echo $s; done | xargs -P 4 -I{} sh -c 'if [ "$L" = "{}" ]; then set --; else set -- "--levers=$L"; fi; node -r ./tools/lib/audit/r24-04b2/hook.js tools/lib/audit/rule/season.js {} $D/$A-{}.json --root=$C "$@"'
