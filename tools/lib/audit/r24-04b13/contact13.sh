#!/bin/sh
# Ten points of one rating in several settings, on the same paired games.   contact13.sh OUT RATING GAMES 'SEED SEED ..' < lines of NAME COPY LEVERS.json|none     JOBS at a time (4); those done are skipped
O=$1 R=$2 G=$3 Q=$4; mkdir -p $O; cat > $O/arms; for s in $Q; do sed "s/\$/ $s/" $O/arms; done | O=$O R=$R G=$G xargs -P ${JOBS:-4} -L1 sh -c 'f=$O/$0-$3.json; [ -s $f ] || { node ./tools/lib/audit/r24-04b12/worth12.js $1 $2 $G $3 $R > $f.t && mv $f.t $f; }'
