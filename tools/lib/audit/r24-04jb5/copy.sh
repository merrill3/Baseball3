#!/bin/sh
# The copy that plays 516's a3, to prove js/ against (state.md 517).   copy.sh NEW_FOLDER     from the root of a worktree at 7b7c970e^ (the last engine before 513) with r24-04jb, r24-04jb3, r24-04jb4 and r24-04b23 copied into its tools/lib/audit
# Then: node r24-04jb2/proof.js NEW_FOLDER r24-04b23/arms/a3.json SEED OUT, and the same on js/ (901: season.js prepare's salted copy) with none. The second column (all but the drawing) must be the same.
set -e; D=./tools/lib/audit; sh $D/r24-04b22/copy.sh $1; for l in 04b21b/lever21b 04b15m/lever15 04b18m/lever18 04b18b/lever18b; do python3 $D/r24-$l.py $1; done
patch $1/js/core/ball.js $D/r24-04b18b/time-cuts.diff; for l in 04b15c/lever15c 04b15d/lever15d 04b15e/lever15e 04b15e/lever15f 04jb/lever04jb 04jb4/lever15port 04jb4/lever06 04b23/lever23; do python3 $D/r24-$l.py $1; done
sed -i 's/^  function knocked(g, c, D, off, S, path, fd, k) {$/&\n    FX = dirOf(path.pts[k][1], path.pts[k][2]);/' $1/js/core/ball.js   # 513's logging fault, mended: the direction of a ball knocked down
