#!/bin/sh
# Seasons for 4b9's trial, JOBS=4 at a time, those already read skipped. The pitches (.rec) and swings (.s9) stay in PIT_DIR; the season and its sums go to out/seasons.
#   SCR=SCRATCH play.sh PIT_DIR < lines of: ARM COPY LEVERS.json|none SEED     from the repo's root; COPY is a salted copy (season.js prepare; the build's with trial.patch), then probe9.py
# 104 to 115: any arm. 116 to 127: today's engine only (the noise check). 329 to 352: only with RULE=RULE_FILE once point.json is committed, and only the read's two engines, jhead and jbuild, jbuild with point.json. Nothing else; 353 to 376 are the build's judge.
export P=$1 D=./tools/lib/audit; export H=$D/r24-04b8; export T=$D/r24-04b9; export O=$T/out/seasons; mkdir -p "$P" $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; C=$1; L={}; [ -f "$2" ] && L=$(cat "$2"); s=$3; [ -s $O/$A-$s.json ] && exit 0; Q=
frozen() { git ls-files --error-unmatch $T/point.json > /dev/null 2>&1 && [ -z "$(git status --porcelain -- $T/point.json)" ]; }
case $s in 10[4-9]|11[0-5]) ;; 11[6-9]|12[0-7]) [ $A = today ] && [ $2 = none ] || { echo "seed $s: today only"; exit 255; };; 329|33[0-9]|34[0-9]|35[0-2]) [ -n "$RULE" ] && frozen && { [ $A = jhead ] && [ $2 = none ] || { [ $A = jbuild ] && cmp -s $2 $T/point.json; }; } || { echo "seed $s only for the read"; exit 255; }; Q=--rule=$RULE;; *) echo "seed $s is not allowed"; exit 255;; esac
export OMP_NUM_THREADS=1; node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $T/hook9.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" $Q > $P/$A-$s.log 2>&1 && python3 $H/sum8.py $P/$A-$s.rec $O && python3 $H/trial2/sumw.py $P/$A-$s.rec $O && python3 $T/sum9.py $P/$A-$s.rec $O && cp $P/$A-$s.cells.json $P/$A-$s.json $O/ || { echo "FAILED $A $s"; tail -3 $P/$A-$s.log; exit 255; }'
echo "queue ended"
