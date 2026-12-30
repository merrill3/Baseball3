#!/bin/sh
# 7b2u13: the proof, the handed start off: 670's nine checksums come back in the patched copy.   sh prove676.sh PLAIN
cd "$(dirname "$0")"; sh ../r24-07b2u4/prove662.sh $1 ../r24-07b2u4/arms/who.json; echo ../r24-07b2u6/arms/a1.json ../r24-07b2u8/arms/c2.json ../r24-07b2u9/arms/c4.json ../r24-07b2u7/arms/b2.json ../r24-07b2u12/arms/d1.json | tr ' ' '\n' | xargs -P 4 -L1 sh ../r24-07b2u6/prove668.sh $1
