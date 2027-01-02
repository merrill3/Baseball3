import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from steps import *
m=mlb(); o=ours(); SI,HT=thirds(m)
def fe(q,y,cell,isM,lim=6):
    i=(q.d.abs()<=lim).values; q=q[i]; y=np.asarray(y,float)[i]; c=pd.factorize(cell[i])[0]
    def one(d,y,c,who=None):
        n=np.bincount(c); dm=d-(np.bincount(c,d)/n)[c]; ym=y-(np.bincount(c,y)/n)[c]; sxx=(dm*dm).sum(); b=(dm*ym).sum()/sxx
        if who is None: return b,None
        e=ym-b*dm; s=np.bincount(pd.factorize(who)[0],dm*e); return b,np.sqrt((s*s).sum())/sxx
    if isM: return one(q.d.values,y,c,q.who.values)
    b=one(q.d.values,y,c)[0]; Y=[one(q.d.values[(q.y==s).values],y[(q.y==s).values],pd.factorize(c[(q.y==s).values])[0])[0] for s in sorted(q.y.unique())]; return b,np.std(Y,ddof=1)/np.sqrt(len(Y))
def cells(q,depth=False):
    c=q.kind.values*1e7+q.v.values*1e6+q.sd.values*1e5+q.ht.values*1e4+q.balls.values*1e3+q.st.values*1e2
    if depth: c=c+np.clip(np.floor((q.dep.values-0)/3),0,20)
    return c
def rep(nm,M,U):
    print('==',nm,'kept',len(M),len(U))
    for a,q,isM in (('MLB',M,True),('ours',U,False)):
        q=cuts(q.copy(),SI,HT); one=np.zeros(len(q)); L=[]
        for j,r in enumerate(('miss','foul','fair')):
            y=100.*(q.res==j).values; b0=fe(q,y,one,isM); b1=fe(q,y,cells(q),isM); L.append('%s raw %+.2f(%.2f) held %+.2f(%.2f)'%(r,*b0,*b1))
        t=q[(q.res>0)&q.dep.notna()].reset_index(drop=True); y=100.*(t.res==2).values; b0=fe(t,y,np.zeros(len(t)),isM); b1=fe(t,y,cells(t),isM); b2=fe(t,y,cells(t,True),isM)
        print('  %-5s slope per mph, |d|<=6: '%a,' | '.join(L)); print('        fair of 100 TOUCHED: raw %+.2f(%.2f) held pitch+count %+.2f(%.2f) held +depth %+.2f(%.2f)'%(*b0,*b1,*b2))
        for k,kn in enumerate(('fast','break','off')):
            x=q[q.kind==k].reset_index(drop=True); print('        %-5s'%kn,' | '.join('%s raw %+.2f(%.2f) held %+.2f(%.2f)'%(r,*fe(x,100.*(x.res==j).values,np.zeros(len(x)),isM),*fe(x,100.*(x.res==j).values,cells(x),isM)) for j,r in enumerate(('miss','foul','fair'))))
M,U=prep(m),prep(o); rep('own mean all tracked >=50 (the report\'s)',M,U)
rep('own mean over touched only',prep(m,base='touched'),prep(o,base='touched'))
# competitive: fastest 90% of unit's tracked swings
def comp(q):
    q=q[q.bs.notna()]; r=q.groupby('unit').bs.rank(pct=True); return q[r>0.10]
rep('competitive swings only (fastest 90 of 100 of each unit), own mean over them, no floor',prep(comp(m),floor=0),prep(comp(o),floor=0))
# within pitch kind
def kindmean(q):
    q=q[q[['bs','ins','mph','z']].notna().all(axis=1)&(q.bs>=50)]; g=q.groupby(['unit','kind']).bs; q=q.assign(d=q.bs-g.transform('mean'),nu=g.transform('size')); q=q[(q.nu>=30)&(q.d.abs()<=10)].reset_index(drop=True); q['k']=np.round(q.d).astype(int); return q
Mk,Uk=kindmean(m),kindmean(o); rep('own mean within pitch kind (30+ swings of the kind)',Mk,Uk)
# single cell: fastballs in the heart, under two strikes
H=lambda q:(q.kind==0)&(q.ins.abs()<=.558)&q.z.between(1.83,3.17)&(q.st<2)
for nm,a,b in (('own mean all',M,U),('own mean within kind',Mk,Uk)):
    print('== fastballs in the heart (|x|<=.558 ft, z 1.83-3.17), under two strikes;',nm); x=a[H(a)].reset_index(drop=True); yq=b[H(b)].reset_index(drop=True); show('MLB',x,True); show('ours',yq,False)
    for lo,hi,n in ((0,93,'<93'),(93,96,'93-96'),(96,120,'96+')): show('MLB '+n,x[(x.mph>=lo)&(x.mph<hi)],True,False); show('ours '+n,yq[(yq.mph>=lo)&(yq.mph<hi)],False,False)
    x=cuts(x,SI,HT); yq=cuts(yq,SI,HT)
    for a_,q,isM in (('MLB',x,True),('ours',yq,False)):
        t=q[(q.res>0)&q.dep.notna()].reset_index(drop=True); y=100.*(t.res==2).values; print('   %s heart: fair of touched slope raw %+.2f(%.2f), held count+speed class+depth %+.2f(%.2f)'%(a_,*fe(t,y,np.zeros(len(t)),isM),*fe(t,y,cells(t,True),isM)))
# does a hitter swing faster at easier pitches? mean d by cell type
print('== mean bat speed over own mean (d), MLB | ours')
M=cuts(M,SI,HT); U=cuts(U,SI,HT)
for n,f in (('fastballs heart <2 strikes',H),('fast',lambda q:q.kind==0),('break',lambda q:q.kind==1),('off',lambda q:q.kind==2),('0 strikes',lambda q:q.st==0),('1 strike',lambda q:q.st==1),('2 strikes',lambda q:q.st==2),('low',lambda q:q.ht==0),('mid ht',lambda q:q.ht==1),('high',lambda q:q.ht==2),('outside',lambda q:q.sd==0),('middle',lambda q:q.sd==1),('inside',lambda q:q.sd==2),('3-0/3-1/2-0',lambda q:(q.balls-q.st)>=2),('0-2/1-2',lambda q:(q.st==2)&(q.balls<=1))):
    print('   %-26s %+.2f (sd %.2f) | %+.2f (sd %.2f)'%(n,M.d[f(M)].mean(),M.d[f(M)].std(),U.d[f(U)].mean(),U.d[f(U)].std()))
