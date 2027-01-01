#!/bin/sh
# 7b2pt1 (726): both scratch copies from nothing (c49 the ground ball, p684 and r684c the steal; r684c has the recorders). Needs /root/w/arms.   sh tools/lib/audit/r24-07b2pt1/copies.sh
set -e; cd "$(dirname "$0")/.."; mkdir -p /root/w/arms /root/w/oaa
sh r24-07b2f33/chain33.sh
p=31; for k in 33 34 36 37; do sh r24-07b2f$k/copy$k.sh /root/w/c$p /root/w/c$k; p=$k; done
sh r24-07b2f38b/copy38.sh /root/w/c37 /root/w/c38
sh r24-07b2f40/copy40.sh /root/w/c38 /root/w/c40
sh r24-07b2f47/copy47.sh /root/w/c40 /root/w/c47
sh r24-07b2f49/copy49.sh /root/w/c47 /root/w/c49
echo STEAL; sh r24-07b2u17/copy684.sh /root/w/p684 /root/w/r684c
