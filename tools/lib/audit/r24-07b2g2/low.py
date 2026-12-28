# 7b2g2 part 3: hard low balls' direction (launch under 10, 85 mph up; right field +): the bat's, or the ball's off the bat? By kind and place.   python3 -W ignore low.py [2026]
from g2 import *; M=real(); E=pd.read_pickle('/root/w/g2-bench%s.pkl'%YY[0]); A={'MLB':M,'bench':E,'m9':played('m9'),'r1':played('r1')}; L={}
for n,D in A.items(): x=D[(D.c==2)&(D.la<10)&(D.ev>=85)&D.land.notna()&(D.land.abs()<=45)&(D.ad.notna())&((D.bat>=50))].copy(); x['u']=x.la-x.aa; L[n]=x
rg=np.random.default_rng(3)
for R,l in ((True,'right-handed'),(False,'left-handed')):
    m=L['MLB'][L['MLB'].R==R]; print('\n## %s bats: pull + here (toward the middle is minus). Middle, 10 25 50 75 90'%l); [print('  %-6s lands %s | bat points %s | launch %s'%(n,T(x[x.R==R].land.quantile(Q5),'%+.1f'),T(x[x.R==R].ad.quantile(Q5),'%+.1f'),T(x[x.R==R].la.quantile(Q5),'%.1f'))) for n,x in L.items()]
    # ours weighed so the bat (direction, 3-degree bins) and launch are MLB's: what is left is the ball's own turn off the bat
    for n in ('bench','m9','r1'):
        x=L[n][L[n].R==R]; out=[]
        def wq(v,w,q=.5): o=np.argsort(v); c=np.cumsum(w[o]); return v[o][np.searchsorted(c,q*c[-1])]
        for lab,key in (('bat\'s direction',lambda D:np.clip(np.round(D.ad/3),-9,12).astype(int)),('launch',lambda D:np.clip(np.floor(D.la/5),-8,1).astype(int)),('turn (launch less climb)',lambda D:np.clip(np.floor((D.la-D.aa)/6),-9,2).astype(int)),('direction and turn',lambda D:np.clip(np.round(D.ad/4),-7,9).astype(int)*100+np.clip(np.floor((D.la-D.aa)/8),-7,2).astype(int)),('kind',lambda D:D.t),('place (side, height)',lambda D:np.clip(np.floor(D.ins/.4),-4,3).astype(int)*100+np.clip(np.floor(D.z/.4),1,9).astype(int))):
            a,b=key(m[m.aa.notna()]),key(x[x.aa.notna()]); w=(a.value_counts(normalize=True)/b.value_counts(normalize=True)).reindex(b).fillna(0).values; out.append('%s %+.1f'%(lab,wq(x[x.aa.notna()].land.values,w)-m.land.median()))
        print('  %-6s middle less MLB %+.1f; with MLB\'s: %s'%(n,x.land.median()-m.land.median(),'; '.join(out)))
    print('  lands less MLB (middle) | bat points less MLB, by type: '); 
    for n in ('bench','m9','r1'): x=L[n][L[n].R==R]; print('   %-6s %s | %s'%(n,T([x[x.t==t].land.median()-m[m.t==t].land.median() for t in range(8)],'%+5.1f'),T([x[x.t==t].ad.median()-m[m.t==t].ad.median() for t in range(8)],'%+5.1f')))
    print('  by side (ft inside -2 -.6 -.2 .2 .6 2), then height (0 1.7 2.1 2.5 2.9 4.5), then launch (-90 -20 -10 0 5 10), then speed (85 90 95 100 105 120)')
    for n in ('bench','m9','r1'):
        x=L[n][L[n].R==R]; print('   %-6s '%n+' | '.join('%s; bat %s'%(T([x[x[c].between(a,b)].land.median()-m[m[c].between(a,b)].land.median() for a,b in zip(ed,ed[1:])],'%+5.1f'),T([x[x[c].between(a,b)].ad.median()-m[m[c].between(a,b)].ad.median() for a,b in zip(ed,ed[1:])],'%+5.1f')) for c,ed in (('ins',[-2,-.6,-.2,.2,.6,2]),('z',[0,1.7,2.1,2.5,2.9,4.5]),('la',[-90,-20,-10,0,5,10]),('ev',[85,90,95,100,105,125]))))
    f=lambda x:np.linalg.lstsq(np.c_[np.ones(len(x)),x.ad,np.minimum(x.u,0),np.maximum(x.u,0),x.ins],x.land,rcond=None)[0]; print('  the ball on the bat (land = a + bat\'s direction, launch less climb below 0, above 0, ft inside): '+' | '.join('%s %s'%(n,T(f(x[(x.R==R)&x.aa.notna()]),'%+.2f')) for n,x in L.items()))
    if R: print('  share of balls in play that are low and hard: '+' '.join('%s %.1f'%(n,100*len(L[n])/((D.c==2)&(D.land.abs()<=45)).sum()) for n,D in A.items()))
