#!/bin/sh
# 7b2h: fits side by side, one thread each, in the background's log.   sh many.sh LOG "NAME=free;fix" ..
L=$1; shift; printf '%s\n' "$@" | NUMBA_NUM_THREADS=1 xargs -P4 -d '\n' -I{} python3 fit.py {} > $L 2>&1
