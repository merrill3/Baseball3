#!/bin/sh
# 7b2y3a (729): MLB's rows, then the readers.   sh run.sh 1 3 5 | sh run.sh 2
cd "$(dirname "$0")"; [ -e /root/w/m729.pkl ] || { python3 -I -W ignore mlb729.py > out/mlb729.txt && python3 -I -W ignore -c "import sys;sys.path.insert(0,'.');from lib729 import *;load()" > /dev/null; } || exit 1
for p in "$@"; do (python3 -I -W ignore part$p.py > out/part$p.txt 2>/root/w/p$p.err || { echo "part$p failed"; tail -2 /root/w/p$p.err | cut -c1-300; }) & done; wait
