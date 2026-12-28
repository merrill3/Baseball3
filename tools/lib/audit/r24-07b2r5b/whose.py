# 7b2r5b: whose is the seen part? The batter going to second (nobody on) on the same clock and reader; then one size for the singles, the other numbers free play by play.   python3 -W ignore whose.py > out/whose.txt
from hits import *
import hits, pickle
from multiprocessing import Pool
Z3[2]=(.583,)*3; TO3.update(b2=2,b3=3)
if __name__=='__main__':
    q=pd.read_pickle('/root/w9/q-g4x.pkl'); B=q[q.kind.isin(['b2','b3'])&(q.full==0)].copy(); del q; B['m']=np.nan
    for kd in ('b2','b3'): i=B.kind==kd; P=dict(P0,one=True,ramp=(30.,120.,.45),tau=.74,eff=1.,turn=.33,rel=.33); B.loc[i,'m']=spare(B[i],P)
    B['sp']=B.p.abs(); S0=dict(d=0.,S=.5,U=.25,E=.23,a=0.); J=[];K=[]
    for w,y in (('24-25',B.y<2026),('2026',B.y==2026)):
        for n,c in (('second, all',B.kind=='b2'),('second, under 10 degrees',(B.kind=='b2')&(B.la<10)),('second, 10 to 20',(B.kind=='b2')&B.la.between(10,20)),('second, over 20',(B.kind=='b2')&(B.la>20)),('second, center (under 12)',(B.kind=='b2')&(B.sp<12)),('second, gaps (12 to 38)',(B.kind=='b2')&B.sp.between(12,38)),('second, lines',(B.kind=='b2')&(B.sp>38)),('third',B.kind=='b3')):
            x=D2(B[y&c]); K+=[(w,n,'h'),(w,n,'f'),(w,n,'o')]; J+=[(x,dict(E=.23),.2,None,S0),(x,{},.2,None,S0),(x,dict(S=.05,U=0.),.2,None,dict(S0,E=.4))]
    with Pool(4) as p: R=p.map(boot,J,1)
    print('THE BATTER (part B\'s clock; error .23, then everything free, then one error only)')
    for k,j,r in zip(K,J,R):
        v,l=r
        if k[2]=='h': l0=l; print('  %-6s %-27s %5d plays, tries %.0f, outs of tries %.1f: d %+.2f seen %.2f unseen %.2f asks %+.2f'%(k[0],k[1],j[0].n,100*j[0].t.mean(),100*j[0].o.sum()/j[0].t.sum(),v['d'],v['S'],v['U'],v['a']),end='')
        elif k[2]=='f': print(' | free: seen %.2f unseen %.2f error %.2f, %+.1f'%(v['S'],v['U'],v['E'],l-l0),end='')
        else: print(' | one error %.2f, %+.1f'%(v['E'],l-l0))
    from frames import *
    GR=[('s13 u2 ground',lambda d:(d.kind=='s13')&d.un2&(d.la<10)),('s13 two out',lambda d:(d.kind=='s13')&~d.un2),('s2h u2 ground',lambda d:(d.kind=='s2h')&d.un2&(d.la<10)),('s2h two out',lambda d:(d.kind=='s2h')&~d.un2)]
    SS=(.5,.6,.65,.7,.75,.8,.9); UU=(0.,.15,.25,.35,.5); print('\nONE SIZE FOR THE SINGLES (error .23; missing and asks free in each): points under the best')
    for w,D in (('24-25',M[M.y<2026]),('2026',M[M.y==2026])):
        J=[(D2(D[c(D)]),dict(E=.23,S=s,U=u),.2,None,S0) for _,c in GR for s in SS for u in UU]
        with Pool(4) as p: L=np.array([r[1] for r in p.map(boot,J,2)]).reshape(len(GR),len(SS),len(UU))
        T=L.sum(0); print('  %s, all four: seen across %s\n'%(w,' '.join('%5.2f'%s for s in SS))+'\n'.join('     unseen %.2f  '%u+' '.join('%5.1f'%(T.max()-T[i,j]) for i in range(len(SS))) for j,u in enumerate(UU)))
        for g,(n,_) in enumerate(GR): m=L[g].max(1); print('     %-14s best over unseen: '%n+' '.join('%5.1f'%(m.max()-v) for v in m))
