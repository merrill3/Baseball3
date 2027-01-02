#!/bin/sh
# 7b2g12 (755): all parts into out/, a minute (after HANDOFF.md's steps 1 and 2).   sh all.sh
H=$(cd "$(dirname "$0")" && pwd); cd $H; rm -f /root/w/m755.pkl /root/w/o755.pkl; python3 -I -B -W ignore part0.py > out/part0.txt && for p in 1 2 2s 3; do python3 -I -B -W ignore part$p.py > out/part$p.txt & done; wait; python3 -I -B -W ignore after.py > out/after.txt
