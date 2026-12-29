# 7b2h9 part 3: who has a ball two can reach: MLB's shares by the ball (speed, launch, direction) and by the place it is picked up, and the bench's rules beside them.   python3 -I -W ignore who9.py [LA=-30] ARM ..   -> out/who*.txt
#   MLB's places are the written mark for every man here (Savant tracks no pitcher or catcher), so all four are read alike. LA: only balls launched under it.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *
A=sys.argv[1:]; LA=10.
if A and A[0][:3]=='LA=': LA=float(A[0][3:]); A=A[1:]
m=real(); m['x'],m['yy']=m.wx,m.wy; S={'MLB':m}
for a in A: S[a]=toss(a)
for n in S: d=S[n]; d=d[(d.la<LA)&(d.ev>=30)].copy(); d['r']=np.hypot(d.x,d.yy); d['g']=np.degrees(np.arctan2(d.x,d.yy)); d['w']=d.pos.clip(upper=7).replace({4:46,6:46}); S[n]=d
EV=((30,50),(50,60),(60,70),(70,80),(80,95),(95,125)); G=((1,'P'),(2,'C'),(5,'3B'),(3,'1B'),(46,'2B SS'),(7,'OF'))
print('## Launch under %g. Share of 100 of each, then hits of 100 of his'%LA)
for e in EV:
    for n,d in S.items():
        z=d[(d.ev>=e[0])&(d.ev<e[1])]; f=lambda z:' | '.join('%s %4.1f,%3.0f'%(k,100*(z.w==p).mean(),100*z[z.w==p].hit.mean() if (z.w==p).any() else 0) for p,k in G); print('%3d-%-3d %-7s'%(*e,n),f(z),'| all hits %.1f, by year'%(100*z.hit.mean()),*['%.1f'%(100*z[z.y==y].hit.mean()) for y in YS])
        if n=='MLB' or n==A[0]:
            for y in YS: print('        %d   '%y,f(z[z.y==y]))
print('\n## Balls that go to another man than MLB\'s, of 100: by kind of ball (speed 6, launch 5, direction 9), all fielders; MLB\'s own years against each other below')
def cells(d,by='ball'):
    if by=='ball': k=[pd.cut(d.ev,[30,50,60,70,80,95,125],right=False,labels=False),pd.cut(d.la,[-91,-45,-30,-15,-3,10],right=False,labels=False),pd.cut(d.q,[-46,-35,-25,-15,-5,5,15,25,35,46],labels=False)]
    else: k=[pd.cut(d.ev,[30,60,70,80,125],right=False,labels=False),pd.cut(d.r,[0,20,30,40,50,60,70,85,110],right=False,labels=False),pd.cut(d.g,[-46,-35,-25,-15,-5,5,15,25,35,46],labels=False)]
    return d.assign(k0=k[0],k1=k[1],k2=k[2])
def miss(a,b,by='ball',men=None):
    a,b=cells(a,by),cells(b,by); K=['k0','k1','k2']
    if men: a,b=a[a.pos.isin(men)],b[b.pos.isin(men)]
    p=a.groupby(K+['w']).size().unstack(fill_value=0); q=b.groupby(K+['w']).size().unstack(fill_value=0); q=q.reindex(p.index).reindex(columns=p.columns,fill_value=0).fillna(0); n=p.sum(1); s=q.sum(1); ok=(s>=5)&(n>=5); return (n[ok]*((p.div(n,axis=0)-q.div(s.clip(lower=1),axis=0))[ok].abs().sum(1)/2)).sum()/n[ok].sum()*100
Y={y:m[(m.la<LA)&(m.ev>=30)].assign(w=lambda d:d.pos.clip(upper=7).replace({4:46,6:46})) for y in YS}; M=S['MLB']
for n in A: print('%-7s all %.1f'%(n,miss(M,S[n])),'by year',*['%.1f'%miss(M[M.y==y],S[n][S[n].y==y]) for y in YS],'| under 70 mph %.1f'%miss(M[M.ev<70],S[n][S[n].ev<70]),'| by place, pitcher catcher third first only: %.1f, under 70 mph %.1f'%(miss(M,S[n],'place',(1,2,3,5)),miss(M[M.ev<70],S[n][S[n].ev<70],'place',(1,2,3,5))))
print('MLB     2024-2025 %.1f, 2025-2026 %.1f; under 70 mph %.1f %.1f; by place %.1f %.1f, under 70 %.1f'%(miss(M[M.y==2024],M[M.y==2025]),miss(M[M.y==2025],M[M.y==2026]),*[miss(M[(M.y==a)&(M.ev<70)],M[(M.y==a+1)&(M.ev<70)]) for a in (2024,2025)],*[miss(M[M.y==a],M[M.y==a+1],'place',(1,2,3,5)) for a in (2024,2025)],miss(M[(M.y==2024)&(M.ev<70)],M[(M.y==2025)&(M.ev<70)],'place',(1,2,3,5))))
print('\n## Where two men\'s shares cross half: the direction (degrees from the middle) at each distance; the balls one of the two had. P and 3B; P and 1B; and the feet at which catcher and pitcher cross')
def cross(z,a,b,c):   # logistic on c: P(b)
    z=z[z.pos.isin((a,b))]; t=(z.pos==b).values*1.
    if len(z)<60 or t.mean()<.04 or t.mean()>.96: return '  .  (%d of %d)'%(t.sum(),len(t))
    x=z[c].values; mu,sd=x.mean(),x.std(); X=np.c_[np.ones(len(x)),(x-mu)/sd]; w=np.zeros(2)
    for _ in range(30): p=1/(1+np.exp(-X@w)); H=(X*(p*(1-p))[:,None]).T@X+1e-6*np.eye(2); w=w+np.linalg.solve(H,X.T@(t-p))
    return '%5.1f (%d)'%(mu-w[0]/w[1]*sd,len(z))
D=((25,40),(40,50),(50,60),(60,70),(70,85),(85,110))
for v0,v1 in ((30,60),(60,80),(80,125)):
    for (a,b,nm,sg) in ((1,5,'P-3B',-1),(1,3,'P-1B',1)):
        for n,d in S.items():
            z=d[(d.ev>=v0)&(d.ev<v1)&(d.g*sg>-5)]; print('%d-%d mph %s %-7s'%(v0,v1,nm,n),' '.join('%d-%dft %s'%(*r,cross(z[(z.r>=r[0])&(z.r<r[1])],a,b,'g')) for r in D))
            if n=='MLB' and v0<80: 
                for y in YS: q=z[z.y==y]; print('            %d'%y,' '.join('%d-%dft %s'%(*r,cross(q[(q.r>=r[0])&(q.r<r[1])],a,b,'g')) for r in D[1:5]))
for n,d in S.items(): print('C-P feet %-7s'%n,' '.join('%d-%d mph %s'%(*v,cross(d[(d.ev>=v[0])&(d.ev<v[1])&(d.r<90)],2,1,'r')) for v in ((30,50),(50,60),(60,70),(70,95))),'by year 30-60',*[cross(d[(d.y==y)&(d.ev<60)&(d.r<90)],2,1,'r') for y in YS])
print('\n## At the same place (feet, direction toward third), under 70 mph: third\'s share of the balls pitcher or third had, and hits of 100 of each (pitcher, third)')
for r in ((40,55),(55,70),(70,85),(85,105)):
    for g in ((-45,-32),(-32,-24),(-24,-16),(-16,-8)):
        o=[]
        for n,d in S.items(): z=d[(d.ev<70)&(d.r>=r[0])&(d.r<r[1])&(d.g>=g[0])&(d.g<g[1])&d.pos.isin((1,5))]; h=lambda p:'%.0f'%(100*z[z.pos==p].hit.mean()) if (z.pos==p).sum()>9 else '.'; o.append('%s n%d %.0f; %s %s'%(n,len(z),100*(z.pos==5).mean() if len(z) else -1,h(1),h(5)))
        print('%d-%d ft, %d to %d:'%(*r,*g),' | '.join(o))
print('\n## Pick-up feet 10 25 50 75 90'); 
for v in ((30,50),(50,60),(60,70)):
    for n,d in S.items(): print('%d-%d %-7s'%(*v,n),' | '.join('%s %s'%(PN[p],pc(d[(d.pos==p)&(d.ev>=v[0])&(d.ev<v[1])].r)) for p in (2,1,5,3)))
