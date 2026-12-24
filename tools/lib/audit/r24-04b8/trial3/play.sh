#!/bin/sh
# Seasons for 4b8's third trial, JOBS=4 at a time, those already read skipped. The pitches (.rec, .probe, .swg) stay in PIT_DIR; the season and its sums go to out/seasons.
#   play.sh PIT_DIR < lines of: ARM COPY LEVERS.json|none SEED     from the repo's root; COPY is a probe copy (r24-04b4/probe.py, then trial2/probe2.py)
# 104 to 115: any arm. 116 to 127: only `today` and `point`, and only once point.json is committed (the second look). 305 to 328: only with RULE=1, which has season.js check that the rule is committed; the same two engines as jhead and jbuild. Nothing else.
export P=$1 D=./tools/lib/audit; export H=$D/r24-04b8; export O=$H/trial3/out/seasons; mkdir -p "$P" $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; C=$1; L={}; [ -f "$2" ] && L=$(cat "$2"); s=$3; [ -s $O/$A-$s.w8.json ] && exit 0; R=
frozen() { git ls-files --error-unmatch $H/trial3/point.json > /dev/null 2>&1 && [ -z "$(git status --porcelain -- $H/trial3/point.json)" ]; }
case $s in 10[4-9]|11[0-5]) ;; 11[6-9]|12[0-7]) { [ $A = today ] || [ $A = point ]; } && frozen || { echo "seed $s is for the second look, once point.json is committed"; exit 255; };; 30[5-9]|31[0-9]|32[0-8]) [ -n "$RULE" ] && frozen && { [ $A = jhead ] || [ $A = jbuild ]; } || { echo "seed $s only for the read"; exit 255; }; R=--rule=$H/trial3/rule.json;; *) echo "seed $s is not allowed"; exit 255;; esac
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b4/hook.js -r $H/trial2/hook2.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" $R > $P/$A-$s.log 2>&1 && OMP_NUM_THREADS=1 python3 $H/sum8.py $P/$A-$s.rec $O && OMP_NUM_THREADS=1 python3 $H/trial2/sumw.py $P/$A-$s.rec $P && cp $P/$A-$s.json $P/$A-$s.cells.json $O/ && mv $P/$A-$s.w8.json $O/ || { echo "FAILED $A $s"; tail -3 $P/$A-$s.log; exit 255; }'
echo "queue ended"
