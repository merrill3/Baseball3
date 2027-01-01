#!/bin/sh
# 7b2pt2 (727): MLB's side for the ground ball's reader (the steal's rows read MLB's numbers from ../r24-07b2u18/rule684.json and need no download). One request after another, curl's own User-Agent, one try each, stops at the first refusal. Counts only.   sh fetch727.sh      (after mirror.sh)
A=/root/w/m/tools/lib/audit; mkdir -p /root/w/oaa /root/w/arms; cd $A
sh r24-07b2f23/fetch23.sh > /root/w/f23.log 2>&1 || { echo "STOPPED"; tail -1 /root/w/f23.log | cut -c1-100; }
echo "bip $(ls /root/w/bip/*.csv | wc -l) oaa $(ls /root/w/oaa/*.json | wc -l) of 90, sprint $(ls /root/w/sprint-*.csv | wc -l)"
