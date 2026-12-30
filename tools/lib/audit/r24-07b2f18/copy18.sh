#!/bin/sh
# 7b2f18 (683): after ../r24-07b2f17/copy17.sh: shows the recorder infieldStop itself, so the paper can ask it about the same ball under other levers. No lever, no draw.   sh copy18.sh /root/w/c17 /root/w/c18
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a="  B3.ball = {\n"; assert s.count(a)==1
s=s.replace(a,"  B3.IS18 = infieldStop;\n"+a); open(p,'w').write(s)
P
grep -c IS18 $2/js/core/ball.js
