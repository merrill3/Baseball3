#!/bin/sh
# 7b2f19 (685): the tracked infield plays, 90 files, one request at a time after the other fetch is done, curl's own User-Agent, stops at the first refusal; into /root/w/oaa (never committed)
while ! grep -q '^bip\|stopped' /root/w/fetch.log; do sleep 5; done; sleep 15
for y in 2024 2025 2026; do for t in 108 109 110 111 112 113 114 115 116 117 118 119 120 121 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 158; do o=/root/w/oaa/$y-$t.json; [ -s $o ] && continue
curl -sL -m 170 -o $o.t "https://baseballsavant.mlb.com/visuals/oaa-data?type=Fielder&playerId=$t&startYear=$y&endYear=$y" && [ "$(head -c 1 $o.t)" = '[' ] && mv $o.t $o || { rm -f $o.t; echo "refused or broken at $y $t: stopped"; exit 1; }; done; done; echo "oaa $(ls /root/w/oaa | wc -l)"
