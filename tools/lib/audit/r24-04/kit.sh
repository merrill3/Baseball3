#!/bin/bash
# The ladder part of the drift base on an UNSALTED copy: kit.sh COPY   writes kit/ and base-r24c.json (drift/pin.sh's rule: seeds 58-63, reference 58, band 4.7 x the
# range), then its own noise: two other seeds (64, 67) against it. The league and ledger parts (they need MLB's raw pitches) stay in drift/base-r24b.json.
C=$(realpath "$1"); H=$(dirname "$(realpath "$0")"); K=$H/kit; mkdir -p "$K"; export C K
one() { k=${1%:*} s=${1#*:} f=$K/$k-s$s; [ -s "$f.json" ] && exit 0; cd "$C"; if [ $k = bat ]; then node tools/batladder.js --links=both --seed=$s --json="$f.json" > "$f.txt"; else node tools/pitchladder.js --seed=$s --json="$f.json" > "$f.txt"; fi; }
export -f one; for s in 58 59 60 61 62 63 64 67; do echo pitch:$s; echo bat:$s; done | xargs -P "${JOBS:-4}" -I{} bash -c 'one {}'
l() { local o= s; for s in 58 59 60 61 62 63; do o="$o,$K/$1-s$s.json"; done; echo "${o:1}"; }
D="node $H/../../../driftcheck.js"; $D base --bat=$(l bat) --pitch=$(l pitch) --ref-seed=58 --x=4.7 --note="R2.4 step 4: ladders on commit 98ab2e0 (step 3's arsenals)" --out="$H/base-r24c.json"
for s in 58 64 67; do echo "seed $s against it:"; $D "$H/base-r24c.json" --bat="$K/bat-s$s.json" --pitch="$K/pitch-s$s.json" --skip-time --partial | tail -3; done; rm -f "$K"/*.txt
