#!/bin/sh
# 7b2g1: 7b2f's copy of the engine with rec.js.   rec.sh COPY
set -e; cd "$(dirname "$0")"; C=$1; sh ../r24-07b2f-reach/rec43.sh $C; mkdir -p $C/tools/lib/audit/r24-07b2g1; cp rec.js $C/tools/lib/audit/r24-07b2g1/
python3 - $C/js/core/pitch.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="dv: dv, tm: tm,"; assert s.count(a)==2; s=s.replace(a,a+" g: g, depth: depth, un: unread(w, pitch),"); open(p,'w').write(s)
P
