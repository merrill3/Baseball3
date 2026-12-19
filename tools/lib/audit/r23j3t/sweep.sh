#!/bin/bash
# R2.3j3t part (c): the alone-sweeps' grid (fixed in c-table.js's header before any number), one point after another.
# WT=<scratch worktree> SCR=<scratch folder> sweep.sh
H=$(cd "$(dirname "$0")" && pwd)
P() { [ -s $H/out/sweep/$1.json ] || $H/point.sh "$@"; }
P base ""
# L1: the outfield depth, corners (LF, RF) and CF apart, 0 / 7.5 / 15 ft each (15 / 15 is the closest point)
for c in 0 7.5 15; do for f in 0 7.5 15; do [ "$c$f" = "1515" ] || P "of${c}_${f}" "B3_OFC=$c B3_OFF=$f"; done; done
# L2: the wall bounce, the share of speed a ball keeps off the wall (0.2 at the closest point)
for w in 0 0.1 0.4 0.6; do P "wb$w" "B3_WB=$w"; done
# L3: the roll on the warning track (outfield rolls only; 9 ft/s^2 at the closest point), and every rolling ball for comparison
for r in 12 6 4.5 3; do P "ro$r" "B3_RO=$r"; done
P "rog6" "B3_ROG=6"
# L4: the batter-runner's send rule for the next base (dare 0.08 s at the closest point), the turn lost at a base (0.12), the judge (0.14)
for d in 0 -0.2 -0.4 -0.8; do P "db$d" "B3_DB=$d"; done
for t in 0.06 0; do P "turn$t" "B3_TURN=$t"; done
for j in 0.3 0.6; do P "judge$j" "B3_JUDGE=$j"; done
# AMENDMENT 1 (added after L4's first numbers: dareBat also moves the stretch to second, so doubles rose with it): the same rule for third only
for d in 0 -0.2 -0.4 -0.6 -0.8; do P "db3_$d" "B3_DB3=$d"; done
