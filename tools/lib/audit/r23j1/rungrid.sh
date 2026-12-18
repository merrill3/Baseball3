#!/bin/bash
# R2.3j1: the whole grid, three points at a time: misLate 0 / 5 / 10 / 15 / 20 ms x sprayLA 2.25 / 1.5 / 1.0 / 0.5. rungrid.sh [P]
cd "$(dirname "$0")"
for m in 0 5 10 15 20; do for s in 2.25 1.5 1.0 0.5; do echo "m${m}s${s} misLate=${m},sprayLA=${s}"; done; done |
  xargs -P ${1:-3} -L1 bash -c './grid.sh "$0" "$1"'
