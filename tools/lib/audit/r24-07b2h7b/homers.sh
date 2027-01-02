#!/bin/sh
# 7b2h7b: homers of 100 fair in the game's own flight, in a scratch copy with the two inputs a ball (height, turn).   sh homers.sh
R=$(cd "$(dirname "$0")/../../../.." && pwd); C=/root/w/copyB; rm -rf $C; mkdir -p $C/tools/lib/audit/r24-07b2h4; cp -r $R/js $R/index.html $C/; cp $R/tools/lib/*.js $C/tools/lib/; cp -r $R/tools/lib/audit/r24-07b2h6 $C/tools/lib/audit/; cp -r $R/tools/lib/audit/r24-07b2h4/arms $C/tools/lib/audit/r24-07b2h4/
python3 - $C <<'P'
import sys; C=sys.argv[1]
def e(f,L):
    s=open(C+f).read()
    for a,b in L: assert s.count(a)==1,a; s=s.replace(a,b)
    open(C+f,'w').write(s)
e('/js/core/ball.js',[('const back = c.la - V.u0','const back0 = c.la - V.u0'),('const cut = V.k * (side - V.at + V.sd * (c.cutZ || 0)), S =','const cut0 = V.k * (side - V.at + V.sd * (c.cutZ || 0)), ct = Math.cos(c.tn || 0), si = Math.sin(c.tn || 0), und = c.form === "under", back = und ? back0 * ct : back0 * ct + cut0 * si, cut = und ? cut0 - back0 * si : cut0 * ct - back0 * si, S ='),('low.height + (B.startHeight - low.height)','low.height + ((c.h0 || B.startHeight) - low.height)'),('- low.over[0]))) : B.startHeight, t = 0','- low.over[0]))) : (c.h0 || B.startHeight), t = 0')])
e('/tools/lib/audit/r24-07b2h6/fly.js',[('W = 10,','W = 12,'),('airZ: q[8] }','airZ: q[8], h0: q[10], tn: q[11] * Math.PI / 180, form: process.env.FORM }')])
P
H6=$C/tools/lib/audit/r24-07b2h6 python3 -W ignore "$(dirname "$0")/homers.py"
