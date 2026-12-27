#!/bin/sh
# 7b2f2b: every reading, from r24-07b2f/fetch.sh, fetch.sh and r24-07b2f2/prep.py on.   sh all.sh COPY
C=$1; cd "$(dirname "$0")"; A=$PWD/../r24-07b2a2/arms/i.json; python3 -I inputs.py; sh copy.sh $C
PLAIN=1 sh field.sh $C pl $A /root/w/hl.f32 1; PLAIN=1 sh field.sh $C ph $A /root/w/hh.f32 1; sh field.sh $C il $A /root/w/hl.f32 2; sh field.sh $C ih $A /root/w/hh.f32 1
for t in meter turn lines wall bend; do echo $t; done | xargs -P 4 -I{} sh -c 'python3 -W ignore {}.py > out/{}.txt 2>&1'
