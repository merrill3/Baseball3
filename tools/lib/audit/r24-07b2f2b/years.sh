#!/bin/sh
# 7b2f2b, 544b: every reading, after all.sh's fetches and fields (it uses hl, hh, il, ih, pl, ph).   sh fetch6.sh; sh years.sh COPY
C=$1; cd "$(dirname "$0")"; A=$PWD/../r24-07b2a2/arms/i.json; python3 -I -W ignore years.py > out/years.txt; PLAIN=1 sh field.sh $C six $A /root/w6/h.f32 1; python3 -I -W ignore years_join.py >> out/years.txt
for t in apart apart2 throw leftright; do echo $t; done | xargs -P 4 -I{} sh -c 'python3 -W ignore {}.py > out/{}.txt 2>&1'; node tagours.js $C $A > out/tagours.txt
