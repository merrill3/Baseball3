#!/bin/sh
# 7b2f42 (711): one arm on its own copy, rec42.js loaded: its checksum (gametest 1000 7), then 631 to 634.   sh play42.sh ARM COPY
H=$(cd "$(dirname "$0")" && pwd); a=$1; C=/root/w/$2; mkdir -p /root/w/s42; cd $C
sum=$(LEVERS="$(cat /root/w/arms/$a.json)" B3_TWEAK=$H/rec42.js OUT=/root/w/s42/check-$a.f32 node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " "); rm -f /root/w/s42/check-$a.*
echo "$2 $a (rec42 loaded): $sum" | tee $H/out/check-$a.txt
case "$sum" in *$3*) ;; *) echo "CHECKSUM DID NOT COME BACK ($3): not played"; exit 1;; esac
for s in 631 632 633 634; do echo $s; done | xargs -P 4 -I{} sh -c "d=/root/w/s42/$a-{}; mkdir -p \$d; B3_TWEAK=$H/rec42.js OUT=\$d.f32 LEVERS=\"\$(cat /root/w/arms/$a.json)\" node tools/audit.js engine-cache --seasons=1 --seed={} --out=\$d > \$d.log 2>&1 || { echo FAILED {}; tail -3 \$d.log; }"
ls /root/w/s42/$a-*.f32.q
