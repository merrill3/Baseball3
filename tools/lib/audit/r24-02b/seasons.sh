#!/bin/bash
# seasons.sh COPY WORK [seeds...]   one export a seed, four at a time, into WORK/s<seed>
copy=$(realpath "$1"); work=$2; shift 2; here=$(dirname "$(realpath "$0")"); mkdir -p "$work"
for s in ${@:-104 105 106 107 108 109}; do
  echo "$s"
done | xargs -P 4 -I{} sh -c "SALT={}- B3_TWEAK=${TWEAK:-$copy/tools/lib/audit/r24b/tweak.js} node $here/play.js $copy {} $work/s{} > $work/s{}.log 2>&1 || echo FAIL {}"
cat "$work"/s*.log | grep -v '^season'
