#!/bin/sh
# 7b2g4d (737): MLB's balls in play (728's fetch.sh, without its tracked plays), then 734's fouls, into /root/w, never committed. One request at a time; stops at a refusal.
H=$(cd "$(dirname "$0")"; pwd); sed '/^for y in 2024/,$d' $H/../r24-07b2g4a/fetch.sh > /root/w/fetch-bip.sh; sh /root/w/fetch-bip.sh && sh $H/../r24-07b2g4c/fouls.sh
