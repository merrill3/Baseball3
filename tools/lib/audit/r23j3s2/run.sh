#!/bin/bash
# R2.3j3s2: one-season engine caches of SEEDS of the engine checked out in WT (this repo by default), no tweak, r23j3b2/measure.js on
# them, and (LEDGER=1) each seed's run ledger against cache v2 (MLB=~/b3-audit/cache).  run.sh NAME "SEEDS" -> out/runs/NAME/
set -e
H=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$H/../../../.." && pwd)
NAME=$1; SEEDS=$2; WT=${WT:-$REPO}; SCR=${SCR:-/home/claude/scr}; MLB=${MLB:-$HOME/b3-audit/cache}
O=$H/out/runs/$NAME; E=$SCR/$NAME; mkdir -p $O $E; cd $WT
echo "seeds $SEEDS; engine $(git rev-parse --short HEAD)$(git diff --quiet -- js || echo '+dirty'); gametest checksum given in the report" > $O/info.txt
for k in $SEEDS; do echo $k; done | xargs -P ${B3_JOBS:-4} -I{} sh -c "rm -rf $E/s{} && node tools/audit.js engine-cache --seasons=1 --seed={} --out=$E/s{} > $E/s{}.log 2>&1"
if [ "$LEDGER" = 1 ]; then for k in $SEEDS; do echo $k; done | xargs -P 2 -I{} sh -c "node --max-old-space-size=6000 tools/runledger.js --mlb=$MLB --engine=$E/s{} --json=$O/ledger{}.json > $O/ledger{}.txt 2>&1"; fi
node $REPO/tools/lib/audit/r23j3b2/measure.js $(for k in $SEEDS; do echo $E/s$k; done) --json=$O/measure.json > $O/measure.txt
echo "done $NAME"
