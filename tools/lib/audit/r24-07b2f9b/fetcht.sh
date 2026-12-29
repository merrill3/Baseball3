#!/bin/sh
# 7b2f9 (651): the same tracked plays listed by the team at bat (oaa-data, type=Batting_Team), a team-season a file: the fielder's number and the team at bat. Into /root/w/oat, never committed.   sh fetcht.sh
W=${W:-/root/w}; export W; mkdir -p $W/oat
if [ "$1" = _t ]; then o=$W/oat/$2-$3.json; [ -s $o ] && exit 0
  for i in 1 2 3; do curl -sL -m 170 -A Mozilla/5.0 -o $o.t "https://baseballsavant.mlb.com/visuals/oaa-data?type=Batting_Team&playerId=$3&startYear=$2&endYear=$2" && [ "$(head -c 1 $o.t)" = '[' ] && mv $o.t $o && exit 0; sleep 3; done; rm -f $o.t; echo "missing: $2 $3"; exit 0; fi
for y in 2024 2025 2026; do for t in 108 109 110 111 112 113 114 115 116 117 118 119 120 121 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 158; do echo $y $t; done; done | xargs -P 6 -L1 sh "$0" _t; echo "batting teams: $(ls $W/oat | grep -c json$) files"
