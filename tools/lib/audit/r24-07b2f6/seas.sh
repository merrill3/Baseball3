#!/bin/sh
# 7b2f6g (588): our seasons' low balls through the field again (seas.py).   sh seas.sh DRAWS ARM:sT|sF ..
H=$(cd "$(dirname "$0")" && pwd); K=$1; shift; export H K COPY; for n in "$@"; do for i in 0 1 2 3; do echo ${n%:*} ${n#*:} $i; done; done | xargs -P 4 -L1 sh -c 'node $H/tossp.js ${COPY:-/root/w/c70} $H/arms/$0.json /root/w/qs.f32 /root/w/t/$0-$1.$2 $2 4 $K /root/w/st$1.f32'
for n in "$@"; do m=${n%:*}-${n#*:}; cat /root/w/t/$m.[0-3] > /root/w/t/$m.f32; rm /root/w/t/$m.[0-3]; done
