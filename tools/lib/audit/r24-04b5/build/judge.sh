#!/bin/sh
# The build's judge seasons, seeds 233 to 256, both engines, JOBS=4 at a time; season.js itself checks that rule.json is committed, and stamps each season with it. Seasons already stored are skipped.
#   judge.sh HEAD_COPY BUILD_COPY BIG_DIR     from the repo's root (salted copies; the pitch files stay in BIG_DIR)
export A=$1 B=$2 P=$3 D=./tools/lib/audit; export H=$D/r24-04b5; export O=$H/out/seasons; mkdir -p "$P"
for s in $(seq 233 256); do for a in jhead jbuild; do [ -s $O/$a-$s.sum.json ] || echo $a $s; done; done | xargs -P ${JOBS:-4} -L1 sh -c 'C=$A; [ $0 = jbuild ] && C=$B
 node -r $D/r24-04b2/hook.js -r $D/r24-04b2/reader2/dump.js -r $D/r24-04b4/hook.js $D/rule/season.js $1 $P/$0-$1.json --root=$C --rule=$H/rule.json > $P/$0-$1.log 2>&1 && cp $P/$0-$1.json $P/$0-$1.cells.json $O/ && python3 $H/sum.py $P/$0-$1.pit $O && echo "$0 $1 $(cat $P/$0-$1.log)" || { echo "FAILED $0 $1"; tail -3 $P/$0-$1.log; exit 255; }'
echo "queue ended"
