#!/bin/sh
# 7b2r, 549b: every throw Savant shows for every outfielder, 2021 to 2026 (its arm-strength page's own lists: mph and play id), into /root/w/arm/t (never committed). After r24-07b2f2b/fetch.sh and fetch6.sh.   sh fetcharm.sh
W=/root/w/arm/t; mkdir -p $W
if [ "$1" = _one ]; then o=$W/$2-$3.json; [ -s $o ] && exit 0; for i in 1 2 3; do curl -s -m 40 --compressed -A Mozilla/5.0 -o $o.t "https://baseballsavant.mlb.com/leaderboard/arm-strength/$2/$3" && [ "$(head -c 1 $o.t)" = '[' ] && mv $o.t $o && exit 0; sleep 2; done; rm -f $o.t; echo "missing $2 $3"; exit 0; fi
python3 -I -c "
import csv,glob
for f in sorted(glob.glob('/root/w*/lb/arm-*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        if int(r['total_throws_of'] or 0)>0: print(r['player_id'],f[-8:-4])" | xargs -P 5 -L1 sh "$0" _one; ls $W | wc -l
