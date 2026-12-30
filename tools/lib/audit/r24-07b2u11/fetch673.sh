#!/bin/sh
# 7b2u11: Savant's catcher-throwing page's own list of tries of second, one catcher-season a request, one at a time, into $1 (outside the repository; they hold names). A file already there is kept; a refusal is printed and not tried another way.   sh fetch673.sh /root/w/svc     (after ../r24-07b2u3/fetch661.sh /root/w/sv)
D=$1; mkdir -p $D; S=https://baseballsavant.mlb.com/leaderboard/services/catcher-throwing
python3 -I -c "
import csv
for y in (2024,2025,2026):
    for r in csv.DictReader(open('/root/w/sv/cat-2B-%d.csv'%y,encoding='utf-8-sig')): print(r['player_id'],y)" | while read i y; do o=$D/$i-$y.json; [ -s $o ] && continue
c=$(curl -sL -m 60 -A Mozilla/5.0 -o $o.t -w '%{http_code}' "$S/$i?game_type=Regular&n=1&season_end=$y&season_start=$y&split=yes&target_base=2B"); [ "$c" = 200 ] && [ "$(head -c 8 $o.t)" = '{"data":' ] && mv $o.t $o || echo "REFUSED $y $c"; sleep .4; done; ls $D | grep -c json$
