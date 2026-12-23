#!/bin/bash
# The drift base from a kit's runs (kit.sh), with base-r24's rule: ladders on seeds 58-63 (reference 58, band 4.7 x the range), the league
# line 3.5 x and the ledger 7 x the SD (run seeds 58-60). Then the self-check (0 moves) and the reshuffle test on seeds 64-69.
# Usage: tools/lib/audit/drift/pin.sh KIT_DIR OUT_BASE.json "NOTE"
set -e
K=$1; B=$2; N=$3; D="node $(dirname "$0")/../../../driftcheck.js"
l() { local o="" s; for s in $2; do o="$o,$K/$1$s$3"; done; echo "${o:1}"; }
six="58 59 60 61 62 63"
$D base --bat=$(l bat-s "$six" .json) --pitch=$(l pitch-s "$six" .json) --season=$(l season-s "$six" .json) --ref-seed=58 --x=4.7 --note="$N" --out=$B
$D league $B --season=$(l season-s "$six" .json) --run-seeds=58,59,60 --x=3.5 --note="$N" --out=$B
$D ledger $B --ledger=$(l ledger-s "$six" -n1.json) --ledger-ref=$K/ledger-s58-n3.json --run-seeds=58,59,60 --x=7 --note="$N" --out=$B
$D $B --bat=$K/bat-s58.json --pitch=$K/pitch-s58.json --season=$(l season-s "58 59 60" .json) --ledger=$K/ledger-s58-n3.json --ledger-seeds=58,59,60 > $K/self-check.txt && tail -3 $K/self-check.txt
R=$K/reshuffle
$D make --bat=$R/bat-s64.json --pitch=$R/pitch-s64.json --season=$(K=$R l season-s "64 65 66" .json) --ledger=$R/ledger-s64-n3.json --ledger-seeds=64,65,66 --out=$R/run-64-66.json
$D make --bat=$R/bat-s67.json --pitch=$R/pitch-s67.json --season=$(K=$R l season-s "67 68 69" .json) --ledger=$R/ledger-s67-n3.json --ledger-seeds=67,68,69 --out=$R/run-67-69.json
$D reshuffle $B $R/run-64-66.json $R/run-67-69.json | tee $R/reshuffle.txt
