#!/bin/bash
# R2.3k4o (e): the probe's runs on SEED 45 only, on the build (k4f's point e). Usage: probe.sh WT OUTDIR response | fit1 FITJSON | ...
# response: the build and the head, then each knob alone and the three together at common factors.
H=$(cd "$(dirname "$0")" && pwd); WT=$1; O=$2; MODE=$3
BUILD="set=1,relc=1.35,cf=1,za=1.7,zb=3,m0=1.33,me=1.16,ma=0.79,mb=1.21,ss=1"
if [ "$MODE" = response ]; then
  { echo "$H/one.sh $WT $O build 45 '$BUILD' ''"; echo "$H/one.sh $WT $O head 45 '' ''"; echo "$H/one.sh $WT $O buildfix 45 '$BUILD' 'fix=1'"
    for f in 0.6 1.6 2.4; do echo "$H/one.sh $WT $O ch-$f 45 '$BUILD' 'ch=$f'"; done
    for f in 0.6 1.5; do echo "$H/one.sh $WT $O bo-$f 45 '$BUILD' 'bo=$f'"; done
    for f in 0.5 2; do echo "$H/one.sh $WT $O io-$f 45 '$BUILD' 'io=$f'"; done
    for f in 0.6 1.5 2.2; do echo "$H/one.sh $WT $O all3-$f 45 '$BUILD' 'ch=$f,bo=$f,io=$f'"; done
  } | xargs -P4 -I{} bash -c "{}"
elif [ "$MODE" = point ]; then # a named point: probe.sh WT OUTDIR point NAME K4O
  "$H/one.sh" $WT $O $4 45 "$BUILD" "$5"
fi
# (added after the first response read: the targets sat below the tested factors, so the response is extended downward; Claude's default, named in the report)
if [ "$MODE" = response2 ]; then
  { for f in 0.3; do echo "$H/one.sh $WT $O ch-$f 45 '$BUILD' 'ch=$f'"; echo "$H/one.sh $WT $O bo-$f 45 '$BUILD' 'bo=$f'"; done
    echo "$H/one.sh $WT $O io-0.2 45 '$BUILD' 'io=0.2'"
    for f in 0.3 0.15; do echo "$H/one.sh $WT $O all3-$f 45 '$BUILD' 'ch=$f,bo=$f,io=$f'"; done
  } | xargs -P4 -I{} bash -c "{}"
fi
# the fitted points (probefit.js; the ahead column left at 1 where the fit sat at 1; bo's 0-0 left at 1: no put-away at 0-0, the fit there is noise)
if [ "$MODE" = fitted ]; then
  { echo "$H/one.sh $WT $O fit-ch 45 '$BUILD' 'ch=0.3/0.3/1/0.3'"; echo "$H/one.sh $WT $O fit-bo 45 '$BUILD' 'bo=1/0.3/1/0.3'"; echo "$H/one.sh $WT $O fit-io 45 '$BUILD' 'io=0.2/0.2/1/0.2'"
    echo "$H/one.sh $WT $O fit-all3 45 '$BUILD' 'ch=0.15/0.15/1/0.15,bo=0.15/0.15/1/0.15,io=0.15/0.15/1/0.15'"
    echo "$H/one.sh $WT $O floor-all3 45 '$BUILD' 'ch=0.05/0.05/1/0.05,bo=0.05/0.05/1/0.05,io=0.05/0.05/1/0.05'"
  } | xargs -P4 -I{} bash -c "{}"
fi
