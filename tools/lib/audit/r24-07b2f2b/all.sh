#!/bin/sh
# 7b2f2b: every reading, from r24-07b2f/fetch.sh, fetch.sh and r24-07b2f2/prep.py on.   sh all.sh COPY
C=$1; cd "$(dirname "$0")"; A=$PWD/../r24-07b2a2/arms/i.json; python3 -I inputs.py; sh copy.sh $C
PLAIN=1 sh field.sh $C pl $A /root/w/hl.f32 1; PLAIN=1 sh field.sh $C ph $A /root/w/hh.f32 1; sh field.sh $C il $A /root/w/hl.f32 2; sh field.sh $C ih $A /root/w/hh.f32 1
python3 -I -W ignore ../r24-07b2f2/tail.py > /dev/null; sh ../r24-07b2f2/toss.sh ti $A; for b in 2 4 -2; do BEND=$b sh field.sh $C bend$b $A /root/w/hl.f32 1; done
python3 -I -W ignore links.py > out/links-mlb.txt; node ours.js $C $A > out/links-ours.txt; node land.js $C $A /root/w/hl.f32 /root/w/t/land.f32
python3 -I br.py > out/br.txt; python3 -W ignore away.py > out/away.txt
for t in meter turn lines wall bend savant split levers check small; do echo $t; done | xargs -P 4 -I{} sh -c 'python3 -W ignore {}.py > out/{}.txt 2>&1'
