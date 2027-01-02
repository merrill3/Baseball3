#!/bin/sh
# 7b2g4e (749): the scratch copy with 737's recorder. 726's reccopy.sh no longer fits today's ball.js (one hunk of its recorders.patch, a counter of step 26, is refused), and 737's recorder needs none of that patch: the repository's js/ and tools/ copied plain, then 728's, 731's and 737's recorder lines.   sh copy.sh
set -e; H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../.." && pwd); C=/root/w/rpt; A=$C/tools/lib/audit
rm -rf $C; mkdir -p $A; cp -r $R/js $R/index.html $C/; cp $R/tools/*.js $C/tools/; cp $R/tools/lib/*.js $C/tools/lib/; for d in $R/tools/lib/*/; do n=$(basename $d); [ $n = audit ] || cp -r $d $C/tools/lib/; done
for d in $R/tools/lib/audit/*.js; do cp $d $A/; done; cp -r $R/tools/lib/audit/r24arch $A/
for s in r24-07b2g4a/see728.sh r24-07b2g4b/see731.sh r24-07b2g4d/see737.sh; do sh $H/../$s $C; done
