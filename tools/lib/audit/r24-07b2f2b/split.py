# 7b2f2b: where the time goes, on the balls Savant judged (away.py's j2.pkl): ours, Savant's estimate from the tracked distances, what MLB did; seconds late against each. The first is what our fielder's way to the ball lacks (or has over), the second what the distances don't tell: which way he is going, the turn, the hands, the choice.   python3 -W ignore split.py
from lib import *; j=pd.read_pickle('/root/w/j2.pkl').dropna(subset=['w']).set_index('ab')[['w','pp','tr']]
def pair(d):
    if d.ab.nunique()<40: return '   .'
    M=d.m2.values; W=(d.w*(1-d.pc)).values; f=lambda s:np.average(pr(M,s,0),weights=W); n=d.ab.nunique(); r=[100*f(0)]
    for c in ('pp','tr'):
        q=np.average(d[c]*1.,weights=d.w); a,b=-3,5
        for _ in range(26): m=(a+b)/2; a,b=(m,b) if f(m)<q else (a,m)
        s=(a+b)/2; g=max((f(s+.1)-f(s-.1))/.2,1e-3); r+=[100*q,s,np.sqrt(q*(1-q)/n)/g]
    return 'ours %3.0f, Savant %3.0f, MLB %3.0f | way to the ball %+5.2f (%.2f), the rest %+5.2f, whole %+5.2f (%.2f) %5d'%(r[0],r[1],r[4],r[2],r[3],r[5]-r[2],r[5],r[6],n)
for t,D in (('under 14',load()),('14 to 28',load('ih','hh'))):
    D=D[D.b==0].merge(j,left_on='ab',right_index=True); print('\n'+t); 
    for n,l,h in BANDS: print('%-12s'%n,pair(D[(D.p>=l)&(D.p<h)]))
    for nm,k in (('lines',D.a>=38),('inside 32',D.a<32)):
        for u,w in ((0,60),(60,80),(80,100),(100,120),(120,181)): print('%-10s angle %3d-%3d'%(nm,u,w),pair(D[k&(D.q_ang>=u)&(D.q_ang<w)]))
