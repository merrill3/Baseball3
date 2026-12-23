#!/bin/bash
# The worth guard's runs: worthrun.sh HEAD_COPY COPY NAME OUTDIR [GAMES]   leagues 104-115, four at a time (salted copies); then worth.py OUTDIR HEADNAME NAME 104-115
H=$1 C=$2 N=$3 O=$4 G=${5:-60}; mkdir -p "$O"; D=$(dirname "$(realpath "$0")")/../r24-03
for s in $(seq 104 115); do echo $s; done | xargs -P 4 -I{} sh -c "[ -s $O/$N-{}.json ] || node $D/staffs.js $H $C {} $G $O/$N-{}.json"
