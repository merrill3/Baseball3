# 7b2f6e (582), 5: each candidate on the bench alone and together, one draw of MLB's balls: balls through, third's side of the field, close to him, reach at equal seconds, outs.   python3 -W ignore bench.py ARMS.. [YEARS=2026]
import sys; A_=[a for a in sys.argv[1:] if '=' not in a]; sys.argv=[sys.argv[0],A_[0]]+[a for a in sys.argv[1:] if '=' in a]
from sec import *
m=mlbj(); M=real(YR); z=lambda d,R,a,b:d[(d.R==R)&(d.q>=a)&(d.q<b)]
def row(n,o,D):
    t=[1000*o.thru.mean()]+[1000*o[o.R==R].thru.mean() for R in (True,False)]; c=[1000*(z(o,R,a,b).thru.sum())/(o.R==R).sum() for R in (True,False) for a,b in ((-45,-38),(-38,-32),(-32,-26),(-26,-20),(-20,-10))]
    near=[(lambda x:100*np.average(x.st,weights=x.w))(D[(D.pos==p)&(D.own.abs()<5)]) for p in (5,6,4)]; s=[eq(cut(m,p,s_,(85,130)),cut(D,p,s_,(85,130)),s_)[0] if n!='MLB' else 0. for p,s_,_ in SD]
    print('%-6s through of 1,000 %4.0f (R %4.0f L %4.0f) | through to third\'s side, of 1,000, from -45 -38 -32 -26 -20 to -10: R %s L %s | stopped within 5 ft, 85 up, 3B SS 2B %s | feet farther at equal seconds %s | outs %.1f infield hits %.0f'%(n,*t,f5(c[:5]),f5(c[5:]),f5(near),s4(s,'%+.1f'),100*o.out.mean(),1000*((o.hit>0)&~o.thru).mean()))
print(YR,'(balls through charged to the nearest for the last two reads; by direction for none) ',' '.join(n for *_,n in SD)); row('MLB',M,m)
for a in A_: row(a,toss(a,YR),ourj(oursown(a,near=True)))
