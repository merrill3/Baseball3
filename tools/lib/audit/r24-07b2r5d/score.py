# 7b2r5d part 3: what MLB's runner asks by score, inning and speed, beside a price made from Savant's win expectancy (we.py first).   python3 -W ignore score.py > out/score.txt
from base import *
W=pd.read_pickle('/root/w9/we.pkl').to_dict()
def w(half,inn,df,b,out): return W.get((half,min(inn,10),int(np.clip(df,-8,8)),b,out),np.nan)
def after(half,inn,df,b,out):   # his side's chance of winning, the half-inning over at three out
    if half==1 and inn>=9 and df>0: return 1.
    if out<3: return w(half,inn,df,b,out)
    if half==0 and inn>=9 and df<0: return 0.
    if half==1 and inn>=9 and df<0: return 0.
    h,i=(1,inn) if half==0 else (0,inn+1); return 1-w(h,i,-df,2 if i>=10 else 0,0)
def price(r):
    h=1 if r.inning_topbot=='Bot' else 0; i,d,b,o=int(r.inning),int(r['diff']),int(r.occ),int(r.outs); H=after(h,i,d,b,o+1); S=after(h,i,d+1,b-4,o+1); X=after(h,i,d,b-4,o+2); return (H-X)/(S-X) if S>X else np.nan
def zz(p): return np.interp(np.clip(p,.01,.99),clock.PH,clock.XX)
def job(a): n,d,kw,seed=a; d=d if seed is None else redraw(d,0,seed); X=[d[k].values for k in kw.get('X',())]; Y=[d[k].values for k in kw.get('Y',())]; return fit(d,X=X,Y=Y,S=kw.get('S'),c=kw.get('c'))
if __name__=='__main__':
    q=pd.read_pickle('/root/w9/m.pkl')[['ab','inning_topbot']].drop_duplicates('ab'); M=mlb().merge(q,on='ab',how='left'); M['pw']=[price(r) for _,r in M.iterrows()]; ok=M.pw.notna(); print('flies with a price from the chance of winning: %d of %d'%(ok.sum(),len(M))); M=M[ok].reset_index(drop=True)
    M['aw']=np.hypot(.2,.12)*zz(M.pw); M['more']=M.aw-M.ask; M['fast']=M.v-27.5; A,B=M[M.year<2026].reset_index(drop=True),M[M.year==2026].reset_index(drop=True)
    print('How sure he must be, of 100, from the chance of winning: none out %.0f, one out %.0f (middle play); part A has 75 and 42'%tuple(100*M.pw[M.outs==o].median() for o in (0,1)))
    b,l=job((0,A,{},None)); print('all, 24-25: clock %+.2f asks %+.2f luck %.2f; held below: the clock and the luck, only the asking free in a group'%tuple(b)); b6,_=job((0,B,{},None))
    G=[('behind by 3 or more',lambda d:d['diff']<=-3),('behind by 2',lambda d:d['diff']==-2),('behind by 1',lambda d:d['diff']==-1),('tied',lambda d:d['diff']==0),('ahead by 1',lambda d:d['diff']==1),('ahead by 2',lambda d:d['diff']==2),('ahead by 3 or more',lambda d:d['diff']>=3)]
    T=[('innings 1 to 3',lambda d:d.inning<=3),('4 to 6',lambda d:d.inning.between(4,6)),('7 on',lambda d:d.inning>=7)]; V=[('under 26.5 ft/s',lambda d:d.v<26.5),('26.5 to 27.5',lambda d:d.v.between(26.5,27.5,inclusive='left')),('27.5 to 28.5',lambda d:d.v.between(27.5,28.5,inclusive='left')),('28.5 up',lambda d:d.v>=28.5)]
    C=[(n,f) for n,f in G]+T+[('%s, %s'%(x,y),lambda d,f=f,g=g:f(d)&g(d)) for x,f in (('behind by 3+',G[0][1]),('behind by 1 or 2',lambda d:d['diff'].between(-2,-1)),('tied or ahead by 1',lambda d:d['diff'].between(0,1)),('ahead by 2+',lambda d:d['diff']>=2)) for y,g in T]+[('%s, %s'%(x,y),lambda d,f=f,o=o:f(d)&(d.outs==o)) for x,f in (('behind by 3+',G[0][1]),('within 2',lambda d:d['diff'].abs()<=2),('ahead by 3+',G[6][1])) for y,o in (('none out',0),('one out',1))]
    print('\nTHE ASKING, s over part A\'s price (error): 24-25 | 2026 | all three || what the chance of winning adds to the price, s (and how sure, of 100) || flies 24-25, 2026; tries, outs of tries')
    J=[]
    for n,f in C:
        for d,p in ((A,b),(B,b6),(M,b)): k=d[f(d)].reset_index(drop=True); J+=[(n,k,dict(S=p[2],c=p[0]),s) for s in [None]+list(range(12))]
    with Pool(4) as p: R=p.map(job,J,8)
    i=0
    for n,f in C:
        o=[]
        for _ in range(3): x=R[i:i+13]; i+=13; o.append((x[0][0][1],np.std([y[0][1] for y in x[1:]])))
        k=M[f(M)]; print('  %-32s '%n+' | '.join('%+.2f (%.2f)'%v for v in o)+' || %+.2f (%.0f; part A %.0f) || %d %d; %.0f %.1f'%(k.more.mean(),100*k.pw.mean(),100*np.where(k.outs==0,.75,.42).mean(),f(A).sum(),f(B).sum(),100*k.went.mean(),100*k.o.sum()/max(1,k.went.sum())))
    print('\nDOES HE ASK WHAT THE CHANCE OF WINNING SAYS? asks = part A\'s price + a + k x (its price from winning less part A\'s); k 1: yes, 0: he goes by runs alone')
    M['b3']=(M['diff']<=-3)*1.; A['b3']=(A['diff']<=-3)*1.; B['b3']=(B['diff']<=-3)*1.
    for n,d in (('24-25',A),('2026',B),('all three',M)):
        l0=job((0,d,{},None))[1]
        for t,kw in (('k',dict(Y=('more',))),('behind by 3+ alone',dict(Y=('b3',))),('both',dict(Y=('more','b3')))): v,l=job((0,d,kw,None)); e=np.std([job((0,d,kw,s))[0] for s in range(10)],0); print('  %-10s %-20s %s | %+.1f points | clock %+.2f asks %+.2f luck %.2f'%(n,t,' '.join('%+.2f (%.2f)'%x for x in zip(v[3:],e[3:])),l-l0,*v[:3]))
    print('\nBY SPEED: his legs on our clock, or his choice? The same slope (each ft/s over 27.5) put on the clock, or on the asking')
    for n,d in (('24-25',A),('2026',B),('all three',M)):
        l0=job((0,d,{},None))[1]
        for t,kw in (('on the clock',dict(X=('fast',))),('on the asking',dict(Y=('fast',))),('both',dict(X=('fast',),Y=('fast',)))): v,l=job((0,d,kw,None)); e=np.std([job((0,d,kw,s))[0] for s in range(10)],0); print('  %-10s %-14s %s | %+.1f points'%(n,t,' '.join('%+.3f (%.3f)'%x for x in zip(v[3:],e[3:])),l-l0))
    for n,f in V:
        k=M[f(M)].reset_index(drop=True); v,_=job((0,k,dict(S=b[2]),None)); e=np.std([job((0,k,dict(S=b[2]),s))[0] for s in range(12)],0); print('  %-16s clock %+.2f (%.2f) asks %+.2f (%.2f) | %d flies, tries %.0f, outs of tries %.1f'%(n,v[0],e[0],v[1],e[1],len(k),100*k.went.mean(),100*k.o.sum()/k.went.sum()))
    print('  outs of 100 tries at the same seconds (part A\'s clock over the price), slow (under 27) and fast (28.3 up): '+' | '.join('%.1f to %.1f: %.0f of %d, %.0f of %d'%(a,z,*sum([[100*x.o.sum()/max(1,x.went.sum()),x.went.sum()] for x in (M[(M.v<27)&(M.s>=a)&(M.s<z)],M[(M.v>=28.3)&(M.s>=a)&(M.s<z)])],[])) for a,z in ((-.6,0),(0,.3),(.3,.6),(.6,1.))))
