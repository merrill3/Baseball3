#!/bin/sh
# 7b2g4g (752): the five parts into out/ (after copy.sh, play.sh, ../r24-07b2g4d/fetch.sh, misses.sh, part0.sh).   sh all.sh [folder]
H=$(cd "$(dirname "$0")" && pwd); D=${1:-$H/out}; cd $H; rm -f /root/w/m752.pkl /root/w/o752.pkl; python3 -I -B -W ignore -c "
import sys; sys.path.insert(0,'$H'); from lib752 import *; both()" > $D/load.txt && echo 1 2 3 4 5 | tr ' ' '\n' | xargs -P 3 -I{} sh -c "python3 -I -B -W ignore part{}.py > $D/part{}.txt"
