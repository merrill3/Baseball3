#!/bin/sh
# 7b2a2: 7b2e's copy of the engine, with who had each ball and where (rec.js).   rec.sh COPY
set -e; cd "$(dirname "$0")"; sh ../r24-07b2e/rec.sh $1; mkdir -p $1/tools/lib/audit/r24-07b2a2; cp rec.js $1/tools/lib/audit/r24-07b2a2/
