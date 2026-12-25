#!/bin/sh
# 4b14's copy with 4b21's levers (off until set).   copy.sh NEW_FOLDER     from the repo root
set -e; sh ./tools/lib/audit/r24-04b14/copy.sh $1; python3 ./tools/lib/audit/r24-04b21/lever21.py $1
