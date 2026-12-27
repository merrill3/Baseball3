#!/bin/sh
# 7b2f (543): toss43.js on four processes.   sh toss43.sh NAME ARM.json|{levers} [DRAWS]   (/root/w/t/NAME.f32; IN=file)
H=$(cd "$(dirname "$0")" && pwd); cd "$H/../../../.."; [ -f "$H/arms/$2.json" ] && set -- "$1" "$H/arms/$2.json" $3; mkdir -p /root/w/t; for i in 0 1 2 3; do echo $i; done | N=$1 A=$2 K=${3:-1} L=${IN:-/root/w/q.f32} xargs -P 4 -I{} sh -c 'node tools/lib/audit/r24-07b2f-reach/toss43.js . "$A" $L /root/w/t/$N.{} {} 4 $K' && cat /root/w/t/$1.[0-3] > /root/w/t/$1.f32 && rm /root/w/t/$1.[0-3]
