#!/bin/sh
# 7b2r5: a copy of the game with the season recorders' hooks (rec50.js and those under it), from js/ as it is now: before the build or after it.   sh copy75.sh COPY      Then clock75.py COPY, unless js/ already has the clock.
# It is 7b2r2's copy50.sh, but its hook finds the runner's question whatever he asks (copy49.sh looks for the old line, which part B changes).
set -e; cd "$(dirname "$0")"; sh ../r24-07b2f2-turn/rec48.sh $1; mkdir -p $1/tools/lib/audit/r24-07b2r $1/tools/lib/audit/r24-07b2r2 $1/tools/lib/audit/r24arch; cp ../r24-07b2r/rec49.js $1/tools/lib/audit/r24-07b2r/; cp ../r24arch/tweak.js $1/tools/lib/audit/r24arch/; cp ../r24-07b2r2/rec50.js $1/tools/lib/audit/r24-07b2r2/
python3 -I - $1/js/core/ball.js ../r24-07b2r/copy49.sh <<'P'
import sys,re; p,c=sys.argv[1:]; s=open(p).read(); L=[eval('('+l.strip()[4:-1]+')',{}) for l in open(c) if l.startswith('put(')]; assert len(L)==4
for i,(a,b) in enumerate(L):
    if i==0: q=re.findall(r'(?m)^        if \(est > .*\) to = nb; else break;$',s); assert len(q)==1,q; b=b.replace(a,q[0]); a=q[0]; b=b.replace("dare: dareFor(nb, g.outs)","dare: "+a[len('        if (est > '):-len(') to = nb; else break;')])
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
s=s.replace("tagupOdds: tagupOdds, tagTimes","cover: cover, unsure: unsure, turnShare: turnShare, tagupOdds: tagupOdds, tagTimes"); open(p,'w').write(s)
P
