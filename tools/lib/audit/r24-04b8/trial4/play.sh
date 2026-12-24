#!/bin/sh
# Seasons for 4b8's fourth trial, JOBS=4 at a time, those already read skipped. The pitches (.rec, .probe, .swg) stay in PIT_DIR; the season and its sums go to out/seasons.
#   play.sh PIT_DIR < lines of: ARM COPY LEVERS.json|none SEED     from the repo's root; COPY is a probe copy (r24-04b4/probe.py, then trial2/probe2.py)
# 104 to 127: any arm. 305 to 328: only with RULE=1, once point.json is committed, and only the two engines of the read, jhead and jbuild, jbuild with point.json (season.js checks that the rule is committed). Nothing else; 281 to 304 are the build's judge.
export P=$1 D=./tools/lib/audit; export H=$D/r24-04b8; export T=$H/trial4; export O=$T/out/seasons; mkdir -p "$P" $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; C=$1; L={}; [ -f "$2" ] && L=$(cat "$2"); s=$3; [ -s $O/$A-$s.w8.json ] && exit 0; R=
frozen() { git ls-files --error-unmatch $T/point.json > /dev/null 2>&1 && [ -z "$(git status --porcelain -- $T/point.json)" ]; }
case $s in 10[4-9]|11[0-9]|12[0-7]) ;; 30[5-9]|31[0-9]|32[0-8]) [ -n "$RULE" ] && frozen && { [ $A = jhead ] && [ $2 = none ] || { [ $A = jbuild ] && cmp -s $2 $T/point.json; }; } || { echo "seed $s only for the read"; exit 255; }; R=--rule=$T/rule.json;; *) echo "seed $s is not allowed"; exit 255;; esac
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b4/hook.js -r $H/trial2/hook2.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" $R > $P/$A-$s.log 2>&1 && OMP_NUM_THREADS=1 python3 $H/sum8.py $P/$A-$s.rec $O && OMP_NUM_THREADS=1 python3 $H/trial2/sumw.py $P/$A-$s.rec $P && python3 $T/fcsum.py $P/$A-$s.rec $O && cp $P/$A-$s.json $P/$A-$s.cells.json $O/ && mv $P/$A-$s.w8.json $O/ || { echo "FAILED $A $s"; tail -3 $P/$A-$s.log; exit 255; }'
echo "queue ended"
