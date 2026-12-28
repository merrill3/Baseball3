#!/bin/sh
# 7b2p (552): the readers on played seasons, the first arm the base.   sh read52.sh TAG "SEEDS" ARM ..   (frames kept as /root/w/v/f-ARM.TAG.pkl; readings in out/*-TAG.txt)
cd "$(dirname "$0")"; W="python3 -W ignore"; t=$1; S=$2; shift 2; N=""; for a in "$@"; do N="$N $a.$t"; $W frame52.py $a.$t $a $S || exit 1; done
(for n in $N; do $W gates52.py read $n; done >/dev/null; $W gates52.py judge $N > out/gates-$t.txt) & $W told52.py $N > out/told-$t.txt & wait
$W kinds52.py $N > out/kinds-$t.txt & ($W runners52.py "$S" "$@"; python3 ../r24-07b2r2/chance50.py /root/w/r8 "$S" "$@") > out/runners-$t.txt & wait
