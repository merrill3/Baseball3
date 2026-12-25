#!/bin/sh
# 4b19's copy with 4b22's levers (off until set).   copy.sh NEW_FOLDER     from the repo root
set -e; sh ./tools/lib/audit/r24-04b19/copy.sh $1; python3 ./tools/lib/audit/r24-04b22/lever22.py $1
