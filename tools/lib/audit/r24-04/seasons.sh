#!/bin/bash
# seasons.sh COPY ARM OUTDIR SEEDS...   seasons of a salted copy, four at a time. A file already there is kept.
# LEVERS: season.js's --levers. DUMP: a folder for every pitch (fits). LAST: an arm in DUMP whose whiffs pick the best pitch as "last season".
root=$1 arm=$2 out=$3; shift 3; mkdir -p "$out"; export root arm out LEVERS DUMP LAST RULE; export S=$(dirname "$(realpath "$0")")/../rule/season.js
one() { f=$out/$arm-$1.json; [ -s "$f" ] || node "$S" "$1" "$f" --root="$root" ${LEVERS:+"--levers=$LEVERS"} ${DUMP:+"--dump=$DUMP"} ${LAST:+"--last=$DUMP/$LAST-$1.best.json"} ${RULE:+"--rule=$RULE"}; }
export -f one; printf '%s\n' "$@" | xargs -P "${JOBS:-4}" -I{} bash -c 'one {}'
