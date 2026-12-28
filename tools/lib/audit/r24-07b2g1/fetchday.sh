#!/bin/sh
# 7b2g1: every pitch of 2024 to 2026 (balls in play, fouls, misses, takes) from Savant's search, one file a day, then the audit's cache and 2026 on the older ruler (24-rule2). About 2 GB raw, never committed. A stopped run goes on.   sh fetchday.sh ; the readers want /root/b3-audit/ruled
R=$(cd "$(dirname "$0")/../../../.." && pwd); A=${A:-/root/b3-audit}; mkdir -p $A/raw
if [ "$1" = _one ]; then [ -s $2 ] && exit 0
  for i in 1 2 3 4; do curl -s -m 200 --compressed -A Mozilla/5.0 -o $2.t "$3" && head -c 300 $2.t | grep -q pitch_type && mv $2.t $2 && exit 0; sleep 4; done; rm -f $2.t; echo "missing: $2"; exit 0; fi
cd $R; for y in 2024 2025 2026; do node tools/audit.js urls --set=sc$y --dir=$A/raw; done | awk -F'\t' '{d=substr($1,length($1)-8,5); if (d>="03-20" && d<="10-01") print $1,$2}' | xargs -P ${P:-6} -L1 sh "$0" _one
ls $A/raw | wc -l; [ -n "$RAWONLY" ] || { node tools/audit.js reduce $A/raw $A/cache --years=2024,2025,2026 && python3 -I tools/lib/audit/r24-rule2/ruler.py $A/cache $A/ruled; }
