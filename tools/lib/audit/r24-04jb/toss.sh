#!/bin/sh
# Every cell of a list (NAME JSON) through toss04jb.js, 4 at a time.   toss.sh CELLS.txt COPY ARM.json BALLS.f32 OUT_DIR     from the repo's root
export C=$2 A=$3 B=$4 O=$5; mkdir -p $O; while read -r n c; do printf '%s\0%s\0' "$n" "$c"; done < $1 | xargs -0 -P4 -n2 sh -c 'node ./tools/lib/audit/r24-04jb/toss04jb.js $C $A "$1" $B $O/$0.bip'
