#!/bin/sh
# 7b2f (543): 7b2a2's copy of the engine with rec43.js.   rec43.sh COPY
set -e; cd "$(dirname "$0")"; sh ../r24-07b2a2/rec.sh $1; mkdir -p $1/tools/lib/audit/r24-07b2f-reach; cp rec43.js $1/tools/lib/audit/r24-07b2f-reach/
