#!/bin/sh
# 7b2f46 (715): MLB's balls in play only (Savant's search files, ten days a file), one request at a time, curl's own User-Agent, stops at the first refusal; outside the repository.   sh fetch46.sh
cd "$(dirname "$0")/.."; W=/root/w; mkdir -p $W/bip
python3 -I -c "
import datetime as D
for y,a,b in ((2024,'03-20','09-30'),(2025,'03-18','09-28'),(2026,'03-25','09-28')):
    s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
    while s<=e: t=min(e,s+D.timedelta(9)); print(s,t); s=t+D.timedelta(1)" > $W/ranges.txt
while read a b; do sh r24-07b2f/fetch.sh _bip $a $b < /dev/null; [ -s $W/bip/bip-$a.csv ] || { echo "stopped at $a"; exit 1; }; done < $W/ranges.txt; echo "files $(ls $W/bip | grep -c csv$) of $(wc -l < $W/ranges.txt)"
