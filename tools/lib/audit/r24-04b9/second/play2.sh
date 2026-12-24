#!/bin/sh
# The second trial's seasons, 4 at a time, those already read skipped.   play2.sh PIT_DIR < lines of: ARM COPY LEVERS.json|none SEED     from the repo's root
#   COPY: a salted copy (season.js prepare); "new" also with trial.patch and reader/one.patch; then probe9.py (in "new" its share learns `one` as well).
#   104 to 127 and 329 to 352: any arm. 401 to 424: only once mend.json is committed, today's engine or mend.json. 377 to 400: only once frozen.json is committed, jhead or jbuild with it. 353 to 376 never.
export P=$1 D=./tools/lib/audit OMP_NUM_THREADS=1; export H=$D/r24-04b8 T=$D/r24-04b9; export O=$T/out/seasons N=$T/second; mkdir -p "$P"
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; C=$1; L={}; [ "$2" = none ] || L=$(cat "$2") || exit 255; s=$3; [ -s $O/$A-$s.json ] && exit 0; Q=
held() { git ls-files --error-unmatch $1 $N/rule2.json > /dev/null 2>&1 && [ -z "$(git status --porcelain -- $1 $N/rule2.json)" ]; }
case $s in 10[4-9]|11[0-9]|12[0-7]|329|33[0-9]|34[0-9]|35[0-2]) ;;
40[1-9]|41[0-9]|42[0-4]) held $N/mend.json && { [ $2 = none ] || cmp -s $2 $N/mend.json; } || { echo "seed $s only for the mend"; exit 255; }; Q=--rule=$N/rule2.json;;
37[7-9]|38[0-9]|39[0-9]|400) held $N/frozen.json && { { [ $A = jhead ] && [ $2 = none ]; } || { [ $A = jbuild ] && cmp -s $2 $N/frozen.json; }; } || { echo "seed $s only for the read"; exit 255; }; Q=--rule=$N/rule2.json;;
*) echo "seed $s is not allowed"; exit 255;; esac
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $T/hook9.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" $Q > $P/$A-$s.log 2>&1 && python3 $H/sum8.py $P/$A-$s.rec $O && python3 $H/trial2/sumw.py $P/$A-$s.rec $O && python3 $T/sum9.py $P/$A-$s.rec $O && cp $P/$A-$s.cells.json $P/$A-$s.json $O/ || { echo "FAILED $A $s"; tail -3 $P/$A-$s.log; exit 255; }'
echo "queue ended"
