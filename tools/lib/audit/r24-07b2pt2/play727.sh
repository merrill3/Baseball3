#!/bin/sh
# 7b2pt2 (727): plays arms on 631 to 634 on the recorder copy, once for each recorder.   sh play727.sh gb|st ARM ..      gb: rec48.js into /root/w/s31; st: rec670.js into /root/w/r727. A season already played is kept.
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/rpt; export A=$H/..; K=$1; shift; S="631 632 633 634"
if [ $K = gb ]; then sed 's#C=/root/w/c49;#C=/root/w/rpt;#' $H/../r24-07b2f50/play50.sh > /root/w/m/tools/lib/audit/r24-07b2f50/play727.sh; SEEDS="$S" sh /root/w/m/tools/lib/audit/r24-07b2f50/play727.sh "$@"
else for d in $H/../r24-07b2*; do n=$(basename $d); ls $d/*.js > /dev/null 2>&1 && mkdir -p $C/tools/lib/audit/$n && cp $d/*.js $C/tools/lib/audit/$n/; done   # reccopy.sh leaves these recorders out
L=; for a in "$@"; do L="$L /root/w/arms/$a.json"; done; sh $H/../r24-07b2u8/play670.sh /root/w/r727 $C "$L" $S; ls /root/w/r727/*/ok | wc -l; fi
