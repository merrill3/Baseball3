#!/bin/bash
# several pictures: run.sh OUTDIR "views" "times" [park.py options]; PY is the python that has bpy
O=$1; V=$2; W=$3; shift 3; D=$(dirname "$0"); mkdir -p "$O"
for w in $W; do for v in $V; do ${PY:-python} -u "$D/park.py" ${PARK:-MTL} $v $w "$O/$v-$w.png" "$@" 2>&1 | grep -v "^Fra\|^$\|Saved\|Time:\|^[0-9:.]* *render\|Reading\|Info" | tail -${LINES_MAX:-25}; done; done
