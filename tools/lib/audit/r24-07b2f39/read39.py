# 7b2f39 (708): first base, first only, MLB with its years and t12b: the two counts, what he does, where he has it, a bar on paper. Words read, never kept or printed: counts only.   python3 -I -W ignore read39.py 1|2|3|4
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f37')); from lib37 import *
PT=sys.argv[1]; A='t12b'; proof([A]); PM=W+'m39.pkl'
def words():
    if os.path.exists(PM): return pd.read_pickle(PM)
    m=mlb36(); L=[]
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team game_pk at_bat_number'.split()); s=d.des.fillna('').str.lower(); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('').str.lower(); q=s.str.extract(r'(pitcher|catcher|first baseman|second baseman|shortstop|third baseman)')[0]
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev5=d.launch_speed,st=q.values,toP=s.str.contains('to pitcher').values,to2=s.str.contains('to second baseman').values,e3=s.str.contains('error by first baseman').values,t3=s.str.contains('throwing error by first baseman').values)))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev5==m.ev).all(); m=m.join(x); m.to_pickle(PM); return m
m=F1(words()); o=F1(ours37(mlb26(),A)); SH=B2[1]/2
m['X'],m['Z']=m.px,m.pz; o['X'],o['Z']=o.gx,o.gz
for d in (m,o): d['d1']=np.hypot(d.X-SH,d.Z-SH); d['line']=(d.Z-d.X)/np.sqrt(2)
def sh(d,q,w=None):
    w=np.ones(len(d)) if w is None else w; q=np.asarray(q)*1.; p=(q*w).sum()/w.sum(); n=w.sum()**2/(w**2).sum(); ys=sorted(d.y.unique()); v=[(q*w)[d.y.values==y].sum()/max(1e-9,w[d.y.values==y].sum()) for y in ys]
    return 100*p,100*max(np.sqrt(p*(1-p)/n),np.std(v,ddof=1)/np.sqrt(len(v))),[100*x for x in v]
def line(n,a,qa,b,qb,w=None):
    x,y=sh(a,qa),sh(b,qb); s='%-26s MLB %5.1f (%s) %.1f | ours %5.1f (%s) %.1f: %+.1f%s'%(n,x[0],' '.join('%.0f'%v for v in x[2]),x[1],y[0],' '.join('%.0f'%v for v in y[2]),y[1],y[0]-x[0],'*' if abs(y[0]-x[0])>2*np.hypot(x[1],y[1]) else '')
    if w is not None: z=sh(b,qb,w); s+=' | matched %5.1f %.1f: %+.1f%s'%(z[0],z[1],z[0]-x[0],'*' if abs(z[0]-x[0])>2*np.hypot(x[1],z[1]) else '')
    print(s)
M,O=m[m.end==3],o[o.end==3]
if PT=='1':
    print('balls: MLB %d, caught in the air %d; ours %d, %d'%(len(M),M.air.sum(),len(O),O.air.sum()))
    line('two, catches in',M,M.turn,O,O.turn); line('two, catches out',M[~M.air],M.turn[~M.air],O[~O.air],O.turn[~O.air]); line('caught in the air',M,M.air,O,O.air); line('two, of catches',M[M.air],M.turn[M.air],O[O.air],O.turn[O.air])
    D=m[m.turn&~m.air]; print('MLB double plays, catches out: he has it first %d; named first %d; both %d'%((D.end==3).sum(),(D.st=='first baseman').sum(),((D.end==3)&(D.st=='first baseman')).sum()))
    sys.exit()
M,O=M[~M.air].copy(),O[~O.air].copy()
K=['himself, one out','feed at first','second first, one out','second first, two','himself then second','error','nobody else out']
ge=(M.e=='field_error'); f1=M.e.isin(['field_out'])
M['k']=np.select([M.turn&(M.men==2),M.turn&(M.men!=2),ge,M.out2,f1&(M.men==1),f1],[4,3,5,2,0,1],6)
er=(O.code==7)|((O.flat!=0)&~O.out2); O['d1t']=np.hypot(O.x-SH,O.z-SH)
O['k']=np.select([O.turn,er,O.out2,O.out1&(O.d1t<22),O.out1],[3,5,2,0,1],6)
d1=[0,15,30,45,300]; evs=[0,75,90,200]
M=M[M.d1.notna()]if PT!='0' else M
c=lambda d:np.digitize(d.ev,evs[1:3])*4+np.digitize(d.d1,d1[1:4]); cm,co=np.bincount(c(M),minlength=12)/len(M),np.bincount(c(O),minlength=12)/len(O); w=(cm/np.maximum(co,1e-9))[c(O)]
G2=lambda d:d.k.isin([2,3])
if PT=='2':
    print('MLB %d balls, ours %d; MLB double plays with 1, 2, 3+ men named: %s; feeds to pitcher %d, second baseman %d; errors his %d (thrown %d) of %d; rest by event %s'%(len(M),len(O),[int((M.turn&q).sum()) for q in (M.men<2,M.men==2,M.men>2)],((M.k==1)&M.toP).sum(),((M.k==1)&M.to2).sum(),((M.k==5)&M.e3).sum(),((M.k==5)&M.t3).sum(),(M.k==5).sum(),M.e[M.k==6].value_counts().head(4).to_dict()))
    for i,n in enumerate(K): line(n,M,M.k==i,O,O.k==i,w)
    line('SECOND FIRST',M,G2(M),O,G2(O),w); line('two, of second first',M[G2(M)],M.k[G2(M)]==3,O[G2(O)],O.k[G2(O)]==3); line('two, all',M,M.turn,O,O.turn,w); h=lambda d:d.k.isin([0,4]); line('second too, of himself',M[h(M)],M.k[h(M)]==4,O[h(O)],O.k[h(O)]==4)
    print('of 100 in each row: '+'; '.join(K)+'  (MLB / ours, * past two errors)')
    def tab(n,a,b): print('%-14s n %4d %4d |'%(n,len(a),len(b)),' | '.join('%.0f/%.0f%s'%(x[0],y[0],'*' if abs(x[0]-y[0])>2*np.hypot(x[1],y[1]) else '') for x,y in ((sh(a,a.k==i),sh(b,b.k==i)) for i in range(7))))
    for col,cu in (('ev',evs),('d1',d1),('line',[-99,15,30,300])):
        for a,b in zip(cu,cu[1:]): tab('%s %d-%d'%(col,a,b),M[(M[col]>=a)&(M[col]<b)],O[(O[col]>=a)&(O[col]<b)])
    for a,b in zip(evs,evs[1:]):
        for e,f in ((0,30),(30,300)): g=lambda d:d[(d.ev>=a)&(d.ev<b)&(d.d1>=e)&(d.d1<f)]; tab('%d-%d, %d-%d ft'%(a,b,e,f),g(M),g(O))
if PT=='3':
    for n,c_ in (('feet from the bag','d1'),('feet from the line','line')):
        for s,d in (('MLB',M),('ours',O)): q=lambda z:np.percentile(z[c_],[10,25,50,75,90]); print(n,s,' '.join('%.0f'%v for v in q(d)),'| middle by year',' '.join('%.0f'%np.median(d[c_][d.y==y]) for y in sorted(d.y.unique())))
    print('his balls of 100 low balls, first only'); line('first has it',m[~m.air],m.end[~m.air]==3,o[~o.air],o.end[~o.air]==3)
if PT=='4':
    V=(O.inf==1)&O.mar.notna()&(O.tb2>0); P=lambda at:np.where(V,norm.cdf((O.mar-at)/.3),0); p0=P(.45); print('paper at today\'s bar: goes %.1f, played %.1f; balls with a race %.1f of 100'%(100*p0.mean(),100*(O.chose).mean(),100*V.mean()))
    tg=100*G2(M).mean(); r=(O.chose&V).values; T=O.turn.values*1.; z2=O.k.isin([2,3]).values*1.
    for at in (.45,.55,.65,.75,.85,.95,1.05):
        q=np.where(r,np.minimum(1,P(at)/np.maximum(p0,1e-9)),0); print('bar %.2f: second first %.1f (MLB %.1f), two %.1f (MLB %.1f, %.1f without himself-then-second)'%(at,100*(z2*q).mean(),tg,100*(T*q).mean(),100*M.turn.mean(),100*(M.k==3).mean()),'| by speed',' '.join('%.0f/%.0f'%(100*(z2*q)[((O.ev>=a)&(O.ev<b)).values].mean(),100*G2(M)[(M.ev>=a)&(M.ev<b)].mean()) for a,b in zip(evs,evs[1:])),'| by feet',' '.join('%.0f/%.0f'%(100*(z2*q)[((O.d1>=a)&(O.d1<b)).values].mean(),100*G2(M)[(M.d1>=a)&(M.d1<b)].mean()) for a,b in zip(d1,d1[1:])))
