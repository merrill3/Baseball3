#!/bin/sh
# Loose games for one group of settings, four at a time.   SCR=.. run21.sh TAG SETS.json|none GAMES LEAGUES..     from the repo's root; COPY: ${COPY:-$SCR/copy} (r24-04b14/copy.sh); BASE: u1
D=./tools/lib/audit; T=$1 J=$2 N=$3; shift 3; mkdir -p $SCR/g; printf '%s\n' "$@" | xargs -P 4 -I{} node --max-old-space-size=3500 $D/r24-04b21b/loose21b.js ${COPY:-$SCR/copy} ${BASE:-$D/r24-04b14/arms/u1.json} $J {} $N $SCR/g/$T-{}
