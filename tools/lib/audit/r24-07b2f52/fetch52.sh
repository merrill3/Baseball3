#!/bin/sh
# 7b2f52 (720): Savant's positioning rows, 36 pages, one request at a time, curl's own User-Agent, stops at the first refusal; into /root/w/pos (never committed).   sh fetch52.sh
mkdir -p /root/w/pos; cd /root/w/pos || exit 1
for y in 2024 2025 2026; do for b in R L; do for f in 0 1 27; do for h in 0 1; do o=p-$y-$b-$f-$h.json; [ -s $o ] && continue
curl -s -m 60 -o $o.t "https://baseballsavant.mlb.com/visuals/position_data?type=player&teamId=&firstBase=$f&shift=$h&batSide=$b&season=$y&position=&attempts=10" && [ "$(head -c 1 $o.t)" = '{' ] && mv $o.t $o || { echo "stopped at $o"; head -c 15 $o.t; exit 1; }; sleep 1; done; done; done; done; echo "pos $(ls | grep -c json$)"
