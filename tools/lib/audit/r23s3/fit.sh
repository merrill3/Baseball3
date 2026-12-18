#!/bin/sh
# R2.3s3: the pitch ladder (hanger rows) on seeds 1-3 (SEEDS) for each named point, PAR at a time. A point is NAME=SC;SPIN, each
# a list like SL:0.2,FS:0 (either may be empty: tune.js's value). Output: out/pl-NAME-sS.json.
#   sh tools/lib/audit/r23s3/fit.sh 'sl20=SL:0.2;' ...
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
for p in "$@"; do for s in ${SEEDS:-1 2 3}; do echo "$p|$s"; done; done | xargs -P ${PAR:-2} -I{} sh -c '
  p="{}"; s=${p##*|}; p=${p%|*}; n=${p%%=*}; v=${p#*=}; sc=${v%%;*}; sp=${v#*;}
  R23S3_SC="$sc" R23S3_SPIN="$sp" B3_TWEAK=$PWD/tweak.js node '"$R"'/tools/pitchladder.js --seed=$s --json=out/pl-$n-s$s.json > /dev/null'
