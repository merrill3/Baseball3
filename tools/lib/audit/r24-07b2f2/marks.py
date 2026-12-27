# 7b2f2: what a written hit marks. (1) hits an outfielder has, by direction in single degrees by the lines, MLB | ours, low and above 14 (bases empty, of 1,000 such hits): is foul ground ever written? (2) written feet less the feet of the first landing (hit_distance_sc), hits above 14 and low, singles and doubles.   python3 -W ignore marks.py LOW HIGH
from lib import *; s=lambda v,k='%5.1f':' '.join(k%x for x in v); E=[-70,-50,-48,-47,-46,-45,-44,-43,-42,-41,-40,-39,-38,-37,-36,-35,-34]
for k,n in (('low',sys.argv[1]),('high',sys.argv[2])):
    L=mlb(k); O=ours(n,L); O['w']=O.sp; L['w']=L.p; f=lambda d:d[(d.b==0)&d.h.between(1,3)&(d.pos>=7)]; m,o=f(L),f(O); print('\n%s | direction from   '%k+s(E[:-1],'%5d'))
    for sd,t in ((1,'left line'),(-1,'right line (turned)')):
        for nm,d in (('MLB',m),('ours',o)):
            w=pd.cut(sd*d.w,E,labels=False); c=w.value_counts().reindex(range(16)).fillna(0)/len(d)*1000; x=(100.*(d.h>1)).groupby(w).mean().reindex(range(16)); print('%-20s %-5s of 1,000 '%(t,nm)+s(c)); print(' '*26+' doubles '+s(x,'%5.0f'))
    a=L[(L.b==0)&L.h.between(1,2)&(L.pos>=7)&L.hit_distance_sc.notna()]
    for h in (1,2):
        for t,z in (('by the lines',a.p.abs()>=38),('inside',a.p.abs()<38)):
            q=a[(a.h==h)&z]; g=q.far-q.hit_distance_sc; print('%s, %s %s: written feet less landing feet 5 20 50 80 95: %s | within 6 ft: %.0f %% | written distance itself %s'%(k,('singles','doubles')[h-1],t,s(np.quantile(g,[.05,.2,.5,.8,.95]),'%5.0f'),100*(g.abs()<6).mean(),s(np.quantile(q.far,[.05,.2,.5,.8,.95]),'%5.0f')))
