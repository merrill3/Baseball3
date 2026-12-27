#!/bin/sh
# 7b2f2b: field.js on four processes.   sh field.sh COPY NAME ARM.json|{levers} [IN] [DRAWS]    (/root/w/t/NAME.f32)
cd "$(dirname "$0")/../../../.."; mkdir -p /root/w/t; for i in 0 1 2 3; do echo $i; done | C=$1 N=$2 A=$3 L=${4:-/root/w/hl.f32} K=${5:-2} xargs -P 4 -I{} sh -c 'node tools/lib/audit/r24-07b2f2b/field.js $C "$A" $L /root/w/t/$N.{} {} 4 $K' && cat /root/w/t/$2.[0-3] > /root/w/t/$2.f32 && rm /root/w/t/$2.[0-3]
