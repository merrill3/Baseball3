#!/bin/sh
# An arm on paper: re-throw S2's seasons with it and read the tables.   sh try.sh NAME [KEY=JSON ..]
D=$(cd "$(dirname "$0")" && pwd); n=$1; shift; mkdir -p /root/w/re /root/w/arms; python3 $D/arm.py /root/w/arms/$n.json "$@" || exit 1; f=""
for s in ${SEEDS:-104 105 106 107}; do node $D/rethrow.js /root/w/ec/s2-$s /root/w/re/$n-$s.f32 /root/w/arms/$n.json & f="$f${f:+,}/root/w/re/$n-$s.f32"; done; wait
python3 -W ignore -I $D/base.py $n=$f | grep -v ^MLB
