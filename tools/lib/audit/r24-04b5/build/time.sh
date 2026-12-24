#!/bin/sh
# The time guard (482b part 5): head twice and the build, all fresh copies in one folder, ROUNDS rounds of a season's first DAYS days (reader/time.js); the build's fastest run against the head's fastest, at most +5 %. Nothing else may run.
#   time.sh HEAD_TREE BUILD_TREE FOLDER ROUNDS DAYS     from the repo's root. Exit 1 over +5 %.
F=$3; [ -e "$F" ] && { echo "$F is already there" >&2; exit 2; }; mkdir -p "$F/A" "$F/A2" "$F/B"
for p in js tools/lib/load.js index.html; do for x in A A2 B; do T=$1; [ $x = B ] && T=$2; mkdir -p "$F/$x/$(dirname $p)"; cp -r "$T/$p" "$F/$x/$p"; done; done
node "$(dirname "$0")/../reader/time.js" "$F/A" "$F/A2" "$F/B" "$4" "$5" | tee "$F/out.txt"
awk '/^(A|A2|B) / && !/ over /{m=$2; for(i=2;i<=NF;i++) if($i<m) m=$i; v[$1]=m} END{r=100*(v["B"]/v["A"]-1); printf "fastest: head %.2f, the same head again %.2f (%+.1f %%), build %.2f: %+.1f %% (limit +5 %%)\n", v["A"], v["A2"], 100*(v["A2"]/v["A"]-1), v["B"], r; exit (r>5)}' "$F/out.txt"
