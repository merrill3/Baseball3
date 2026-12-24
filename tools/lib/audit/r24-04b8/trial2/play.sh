#!/bin/sh
# Seasons for 4b8's second trial, JOBS=4 at a time, those already read skipped. The pitches (.rec, .probe) stay in PIT_DIR; the season and its sums go to out/seasons.
#   play.sh PIT_DIR < lines of: ARM COPY LEVERS.json|none SEED     from the repo's root; COPY is a probe copy (r24-04b4/probe.py)
# 104 to 115 may be played freely; 122 to 127 and 269 to 280 only by today's engine, for the noise check; 305 to 328 only with RULE=1, which has season.js check that the rule is committed. Nothing else.
export P=$1 D=./tools/lib/audit; export H=$D/r24-04b8; export O=$H/trial2/out/seasons; mkdir -p "$P" $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; C=$1; L={}; [ -f "$2" ] && L=$(cat "$2"); s=$3; [ -s $O/$A-$s.w8.json ] && exit 0; R=
case $s in 10[4-9]|11[0-5]) ;; 12[2-7]|269|27[0-9]|280) [ $A = today ] || { echo "seed $s is for the noise check"; exit 255; };; 30[5-9]|31[0-9]|32[0-8]) [ -n "$RULE" ] || { echo "seed $s only with RULE"; exit 255; }; R=--rule=$H/trial2/rule.json;; *) echo "seed $s is not allowed"; exit 255;; esac
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b4/hook.js -r $H/trial2/hook2.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" $R > $P/$A-$s.log 2>&1 && OMP_NUM_THREADS=1 python3 $H/sum8.py $P/$A-$s.rec $O && OMP_NUM_THREADS=1 python3 $H/trial2/sumw.py $P/$A-$s.rec $P && cp $P/$A-$s.json $P/$A-$s.cells.json $O/ && mv $P/$A-$s.w8.json $O/ || { echo "FAILED $A $s"; tail -3 $P/$A-$s.log; exit 255; }'
echo "queue ended"
