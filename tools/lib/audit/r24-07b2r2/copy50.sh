#!/bin/sh
# 7b2r2 (550): 7b2r's copy of the engine with rec50.js.   copy50.sh COPY
set -e; cd "$(dirname "$0")"; sh ../r24-07b2r/copy49.sh $1; mkdir -p $1/tools/lib/audit/r24-07b2r2; cp rec50.js $1/tools/lib/audit/r24-07b2r2/
