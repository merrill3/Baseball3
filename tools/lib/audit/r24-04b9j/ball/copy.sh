#!/bin/sh
# Packet 1's copy with packet 2's ball levers (off until set).   copy.sh NEW_FOLDER     from the repo's root
set -e; J=./tools/lib/audit/r24-04b9j; sh $J/copy.sh $1; python3 $J/ball/ballever.py $1
