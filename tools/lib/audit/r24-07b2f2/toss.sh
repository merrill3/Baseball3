#!/bin/sh
# 7b2f2: toss.js on four processes.   sh toss.sh NAME ARM.json [DRAWS]   (/root/w/t/NAME.f32; LOW=file; COPY=another copy of the engine)
cd "$(dirname "$0")/../../../.."; mkdir -p /root/w/t; for i in 0 1 2 3; do echo $i; done | N=$1 A=$2 K=${3:-1} L=${LOW:-/root/w/low.f32} xargs -P 4 -I{} sh -c 'node tools/lib/audit/r24-07b2f2/toss.js ${COPY:-.} "$A" $L /root/w/t/$N.{} {} 4 $K' && cat /root/w/t/$1.[0-3] > /root/w/t/$1.f32 && rm /root/w/t/$1.[0-3]
