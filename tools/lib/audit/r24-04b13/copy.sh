#!/bin/sh
# Packet 2's copy with the field's levers and the recorder of balls in play.   copy.sh NEW_FOLDER     from the repo's root
set -e; sh ./tools/lib/audit/r24-04b9j/ball/copy.sh $1; python3 ./tools/lib/audit/r24-04b13/fieldlever.py $1
python3 ./tools/lib/audit/r24-04b13/speedlever.py $1
python3 ./tools/lib/audit/r24-04b13/backlever.py $1
