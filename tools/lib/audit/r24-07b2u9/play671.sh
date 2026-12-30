#!/bin/sh
# 7b2u9: seasons of the old arms, then nothing else (675 to 678).   sh play671.sh
cd "$(dirname "$0")"; D=/root/w/r668; S="675 676 677 678"
sh ../r24-07b2u6/play668.sh $D /root/w/r670c $PWD/../r24-07b2u4/arms/who.json $S; sh ../r24-07b2u8/play670.sh $D /root/w/r670c "$PWD/../r24-07b2u7/arms/b2.json $PWD/../r24-07b2u8/arms/c2.json" $S
(cd $D; sha256sum c2-67[5678].st c2-67[5678].tr c2-67[5678].ch c2-67[5678].hz | cut -c1-16,65-) | diff - ../r24-07b2u8/out/c2-hashes.txt && echo c2 as 670; ls $D/*/ok | wc -l
