#!/bin/sh
# The build's seasons, both engines, JOBS=4 at a time; those already stored are skipped. The pitches (.rec, .probe, .swg) stay in BIG_DIR.
#   play.sh HEAD_COPY BUILD_COPY BIG_DIR proof     seeds 305 and 306 again (spent), written to BIG_DIR/proof only
#   play.sh HEAD_COPY BUILD_COPY BIG_DIR judge     seeds 281 to 304, once, to out/seasons; season.js itself checks that rule.json is committed and stamps each season with it
# From the repo's root. The copies: season.js prepare, r24-04b4/probe.py, then trial2/probe2.py (no random number is drawn by either).
export A=$1 B=$2 P=$3 D=./tools/lib/audit; export H=$D/r24-04b8; export Q=$H/build; mkdir -p "$P/proof"
case $4 in proof) L="305 306"; export O=$P/proof R=;; judge) L=$(seq 281 304); export O=$Q/out/seasons R=--rule=$Q/rule.json;; *) echo "proof or judge"; exit 2;; esac
for s in $L; do for a in jbuild jhead; do [ -s $O/$a-$s.w8.json ] || echo $a $s; done; done | xargs -P ${JOBS:-4} -L1 sh -c 'a=$0; s=$1; C=$A; [ $a = jbuild ] && C=$B
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b4/hook.js -r $H/trial2/hook2.js $D/rule/season.js $s $P/$a-$s.json --root=$C $R > $P/$a-$s.log 2>&1 && export OMP_NUM_THREADS=1 && python3 $H/sum8.py $P/$a-$s.rec $O && python3 $H/trial2/sumw.py $P/$a-$s.rec $P && python3 $H/trial4/fcsum.py $P/$a-$s.rec $O && cp $P/$a-$s.json $P/$a-$s.cells.json $O/ && mv $P/$a-$s.w8.json $O/ && echo "$a $s $(cat $P/$a-$s.log)" || { echo "FAILED $a $s"; tail -3 $P/$a-$s.log; exit 255; }'
echo "queue ended"
