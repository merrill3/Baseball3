#!/bin/sh
# 7b2b: ladders, four at once.   IT=200 sh run.sh N ORDER ..
export XLA_FLAGS="--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1"; cd "$(dirname "$0")"; N=$1; shift; for a in "$@"; do echo $a; done | xargs -P 4 -I{} sh -c "IT=${IT:-200} timeout 250 python3 ladder.py $N {} > /root/w/l-$TAG{}.txt 2>&1"
