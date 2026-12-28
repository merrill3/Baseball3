# 7b2f3 (559): a runner on third and a fly to the outfield under two out, our seasons 104 to 107: scores of 100, tries, outs of 100 tries (MLB's from 551: 80.4 score, 2.3 outs of 100 tries).   python3 -W ignore flies.py ARM ..
import sys,os; A=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r'); from both import *
for a in A:
    d=ours(a,[int(x) for x in os.environ.get('SEEDS','104 105 106 107').split()],'/root/w/r8')
    if a==A[0]: print(sorted(d.kind.unique()),list(d.columns))
    for k in sorted(d.kind.unique()):
        q=d[d.kind==k]; print(a,k,len(q),{c:round(100*q[c].astype(float).mean(),1) for c in ('go','safe','x','out','tried') if c in q})
