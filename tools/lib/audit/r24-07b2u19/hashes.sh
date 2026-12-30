#!/bin/sh
# 7b2u19: the replayed seasons are the games already judged or read (every hash kept then, against now).   sh hashes.sh > out/replay.txt
cd "$(dirname "$0")"; D=/root/w/r668
for f in ../r24-07b2u17/out/e4-hashes.txt ../r24-07b2u17/out/e4h-hashes.txt ../r24-07b2u18/out/verdict/hashes.txt ../r24-07b2u9/out/verdict/hashes.txt; do s=0; d=0; n=0
while read h x; do case $x in who*) continue;; esac; [ -e $D/$x ] || { n=$((n+1)); continue; }; [ "$(sha256sum $D/$x | cut -c1-16)" = "$(echo $h | cut -c1-16)" ] && s=$((s+1)) || { d=$((d+1)); echo "  differs: $x"; }; done < $f; echo "${f#../}: same $s, different $d, not replayed $n"; done
