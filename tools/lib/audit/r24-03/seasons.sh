#!/bin/bash
# seasons.sh COPY ARM OUTDIR SEEDS...   seasons of a salted copy, four at a time (LEVERS: season.js's --levers). A file already there is kept.
root=$1 arm=$2 out=$3; shift 3; mkdir -p "$out"
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "[ -s $out/$arm-{}.json ] || node $(dirname "$0")/../rule/season.js {} $out/$arm-{}.json --root=$root ${LEVERS:+--levers='$LEVERS'}"
