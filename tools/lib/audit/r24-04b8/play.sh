#!/bin/sh
# Seasons for step 4b8, JOBS=4 at a time, those already read skipped: the pitches (.rec, .probe) stay in PIT_DIR, the season and its sums go to out/seasons.   play.sh PIT_DIR < lines of: ARM COPY LEVERS.json|none SEED     from the repo's root
# Seeds 104 to 109 may be played freely; 269 to 280 only with RULE=1, which has season.js check that the rule is committed.
export P=$1 D=./tools/lib/audit; export H=$D/r24-04b8; mkdir -p "$P" $H/out/seasons
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; C=$1; L={}; [ -f "$2" ] && L=$(cat "$2"); s=$3; O=$H/out/seasons; [ -s $O/$A-$s.s8.json ] && exit 0
case $s in 10[4-9]) R=;; 269|27[0-9]|280) [ -n "$RULE" ] || { echo "seed $s only with RULE"; exit 255; }; R=--rule=$H/rule.json;; *) echo "seed $s is not allowed"; exit 255;; esac
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b4/hook.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" $R > $P/$A-$s.log 2>&1 && cp $P/$A-$s.json $P/$A-$s.cells.json $O/ && OMP_NUM_THREADS=1 python3 $H/sum8.py $P/$A-$s.rec $O || { echo "FAILED $A $s"; tail -3 $P/$A-$s.log; exit 255; }'
echo "queue ended"
