#!/bin/sh
# 4b13s copy with 4b14s levers (off until set).   copy.sh NEW_FOLDER     from the repo root
set -e; sh ./tools/lib/audit/r24-04b13/copy.sh $1; python3 ./tools/lib/audit/r24-04b14/lever14.py $1
