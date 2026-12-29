#!/bin/sh
# 7b2r7b: the scratch copy whole.   sh copy636.sh COPY
set -e; cd "$(dirname "$0")"; sh ../r24-07b2r5/copy75.sh $1; python3 -I ../r24-07b2q/build98.py $1; python3 -I ../r24-07b2r6/build632.py $1; python3 -I build636.py $1
