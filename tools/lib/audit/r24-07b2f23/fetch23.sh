#!/bin/sh
# 7b2f23 (692): MLB's balls in play, sprint pages and tracked infield plays into /root/w (never committed): one request at a time, curl's own User-Agent, stops at the first refusal.   sh fetch23.sh
sed 's/ -A Mozilla\/5.0//' "$(dirname "$0")/../r24-07b2f16/fetch16.sh" > "$(dirname "$0")/../r24-07b2f16/.f16.sh"; cd "$(dirname "$0")/.."; sh r24-07b2f16/.f16.sh > /root/w/fetch.log 2>&1; rm r24-07b2f16/.f16.sh
grep -q stopped /root/w/fetch.log && { tail -2 /root/w/fetch.log; exit 1; }; sh r24-07b2f19/fetchoaa.sh; tail -5 /root/w/fetch.log | cut -c1-100
