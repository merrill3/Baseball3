#!/bin/bash
# the finished pictures: final.sh OUTDIR "view-time view-time ..." ; add "phone" to a name for the tall one: high-night-phone
O=$1; D=$(dirname "$0"); mkdir -p "$O"; for x in $2; do IFS=- read v w p <<< "$x"; if [ "$p" = phone ]; then S="--w=1440 --h=1920"; else S="--w=2560 --h=1440"; fi
s=$(date +%s); ${PY:-python} -u "$D/park.py" ${PARK:-MTL} $v $w "$O/$x.png" $S --spp=${SPP:-32} --fine ${WORK:+--work=$WORK} 2>&1 | grep "rror" ; echo "$x $(( $(date +%s) - s )) s"; done
