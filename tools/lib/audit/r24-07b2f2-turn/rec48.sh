#!/bin/sh
# 7b2f2 (548): 7b2f's copy of the engine with rec48.js.   rec48.sh COPY
set -e; cd "$(dirname "$0")"; sh ../r24-07b2f-reach/rec43.sh $1; mkdir -p $1/tools/lib/audit/r24-07b2f2-turn; cp rec48.js $1/tools/lib/audit/r24-07b2f2-turn/
