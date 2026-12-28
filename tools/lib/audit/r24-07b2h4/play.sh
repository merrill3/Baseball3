#!/bin/sh
# 7b2h4 (565): seasons, four at once, in a season copy (r24-07b2r2/copy50.sh COPY), to /root/w/r8/NAME-SEED; a job is COPY:ARM:NAME:SEED.   sh play.sh JOB ..
H=$(cd "$(dirname "$0")" && pwd); export H; printf '%s\n' "$@" | tr ':' ' ' | xargs -P 4 -L1 sh -c 'd=/root/w/r8/$2-$3; [ -e $d/ok ] && exit 0; mkdir -p $d; cd $0; OUT=$d.f32 LEVERS="$(cat $H/arms/$1.json)" B3_TWEAK=$0/tools/lib/audit/r24-07b2r2/rec50.js node tools/audit.js engine-cache --seasons=1 --seed=$3 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$2 $3 done" || { echo "FAILED $2 $3"; tail -n 3 $d.log; }'
