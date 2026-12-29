# 7b2q4: the words against Retrosheet's codes: a man not forced on a grounder to an infielder, held, up, out, by state and outs. The codes' grounders are their own (/G, no /BG); no launch angle.   python3 -I -W ignore witness.py > out/witness.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib639 import *; import re
R=pd.read_pickle('/root/w/retro.pkl'); R=R[(R.type=='regular')&(R.home!='COL')&R.occ.isin((2,4,5,6))]; b=R.ev.str.split('.',n=1).str[0]
g=b.str.contains(r'/G')&~b.str.contains(r'/BG|/B')&b.str.contains(r'^(?:\d|FC|E|S[1-6]|D[1-6])')&~b.str.contains(r'^(?:SB|CS|PO|WP|PB|DI|OA|NP|HP|DGR)'); R=R[g].copy(); f=R.ev.str.extract(r'^(?:FC|S|D|E)?(\d)')[0].astype(float); f=f.fillna(R.ev.str.extract(r'X[23H]\((\d)')[0].astype(float)).fillna(R.ev.str.extract(r'\((\d)')[0].astype(float)); R=R[(f<7)]  # a bare FC names its fielder in the brackets
M=mlb(); print("codes' plays",len(R),"words' plays",len(M))
print('%-4s %4s %3s | %6s %6s %6s %6s | %6s %6s %6s'%('on','outs','man','codes','held','up','out','words held','up','out'))
for st,o in (('2',2),('3',4),('13',5),('23',6)):
    for k in (3,2):
        if not (o>>(k-1))&1: continue
        for u in (0,1):
            x=R[(R.occ==o)&(R.outs==u)]; x=x[(x.outs2<3)|x.ends.map(lambda z:z[k]==0)]; e=x.ends.map(lambda z:z[k]); m=M[(M.st==st)&(M.outs==u)]; m=m[m['r%d'%k]!='over']; c='r%d'%k
            print('%-4s %4d %3d | %6d %6.1f %6.1f %6.1f | %6d %6.1f %6.1f %6.1f'%(st,u,k,len(x),100*(e==k).mean(),100*(e>k).mean(),100*(e==0).mean(),len(m),pct(m,c,'held'),pct(m,c,'up'),pct(m,c,'out')+pct(m,c,'oth')))
