#!/bin/sh
# 7b2f6f (583): the same plays through ours (same.py).   sh same.sh DRAWS ARM:E|E1|W|N ..   -> /root/w/t/ARM-E.f32
H=$(cd "$(dirname "$0")" && pwd); K=$1; shift; export H K COPY EASE; for n in "$@"; do for i in 0 1 2 3; do echo ${n%:*} ${n#*:} $i; done; done | xargs -P 4 -L1 sh -c 'node $H/tossp.js ${COPY:-/root/w/c70} $H/arms/$0.json /root/w/$1.f32 /root/w/t/$0-$1${EASE:+z}.$2 $2 4 $K /root/w/st$1.f32'
for n in "$@"; do m=${n%:*}-${n#*:}${EASE:+z}; cat /root/w/t/$m.[0-3] > /root/w/t/$m.f32; rm /root/w/t/$m.[0-3]; done
