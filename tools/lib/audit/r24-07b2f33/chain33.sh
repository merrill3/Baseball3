#!/bin/sh
# 7b2f33 (702): every scratch copy from nothing, copy13 to copy31, and the arms, into /root/w (a minute); then sh copy33.sh /root/w/c31 /root/w/c33.   sh chain33.sh
set -e; L=/home/user/Baseball3/tools/lib/audit; cd $L; W=/root/w
sh r24-07b2f13/copy13.sh $W/c651; for k in r24-07b2f10 r24-07b2f11 r24-07b2f12 r24-07b2f13 r24-07b2f9b; do cp -r $k $W/c651/tools/lib/audit/; done
sh r24-07b2f14/copy14.sh $W/c651; sh r24-07b2f15/copy15.sh $W/c651 $W/c15; p=15
for k in 17 18 19 20 24 26 29 30 31; do sh r24-07b2f$k/copy$k.sh $W/c$p $W/c$k; p=$k; done
for k in 20 21 22 26 29 30 31; do cp r24-07b2f$k/arms/*.json $W/arms/ 2>/dev/null || true; done; cp r24-07b2w/arms/hbfw2.json $W/arms/; echo '{}' > $W/arms/none.json
