#!/bin/sh
# 7b2y3d3 (751): 747's two recorder copies (c740, rpt) and its guard, with this step's arms added.   sh setup751.sh   (after ../r24-07b2pt2/mirror.sh; run again once arms/ holds y8)
H=$(cd "$(dirname "$0")" && pwd); O=$H/../r24-07b2y3d2; mkdir -p /root/w/arms
[ -e /root/w/c740/js ] || sh $O/setup747.sh || exit 1
for f in $H/arms/*.json; do [ -f "$f" ] && cp $f /root/w/arms/ && a=$(basename $f .json) && cp /root/w/m/tools/lib/audit/r24-07b2u17/arms/le4.json /root/w/m/tools/lib/audit/r24-07b2u17/arms/l$a.json; done; ls /root/w/arms | tr '\n' ' '
