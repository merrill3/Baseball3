# 7b2u11, added after mlb673's rows were seen: the throws MLB's catchers hold (nobody caught on them), and what they do to the row. Counts only.   python3 -W ignore held673.py > out/held673.txt
from mlb673 import *
B=(40,50,52,54,56,58,60,62,64,80)
def rate(k,c): return ' | '.join('%d-%d %.1f'%(a,b,100*k[c][(k.d>=a)&(k.d<b)].mean()) for a,b in zip(B,B[1:]))
def bs(f,k,n=200):      # catcher-seasons drawn whole
    ix=k.groupby('g').indices; rng=np.random.default_rng(5); o=[]
    for _ in range(n): ids=rng.choice(list(ix),len(ix)); q=k.iloc[np.concatenate([ix[i] for i in ids])].copy(); q['g']=np.repeat(np.arange(len(ids)),[len(ix[i]) for i in ids]); o.append(f(q))
    return np.std(o,0,ddof=1)
if __name__=='__main__':
    k=used(mlbtries()); k['held']=k.is_throw_held*1.; k['delay']=k.is_sba_delayed*1.; k['thr']=1-k.held
    print('held of 100 by feet to go: '+rate(k,'held')); print('delayed of 100:            '+rate(k,'delay')); t=k[k.held==0]; print('caught of 100 throws:      '+rate(t,'out')+' (all %.1f)'%(100*t.out.mean())); print('held by year: '+' '.join('%.1f'%(100*q.held.mean()) for _,q in k.groupby('y'))+'; of delayed tries %.0f, of the rest %.1f'%(100*k.held[k.delay==1].mean(),100*k.held[k.delay==0].mean()))
    f=(k.start_distance_to_target-k.d); print('feet run between the pitch\'s release and the catch: mean %.2f, 10 50 90 %s; at .40 to .43 s that is %.1f to %.1f ft/s; primary lead mean %.2f'%(f.mean(),pcs(f,(10,50,90)),f.mean()/.43,f.mean()/.40,k.r_primary_lead.mean()))
    h=lambda q:(row(q,'held')[0],row(q,'held')[2],within(q,'held')[0]); a=h(k); e=bs(h,k); print('a foot farther: held of 100 between catchers %+.2f (%.2f), between tries %+.2f (%.2f); a tenth of pop: %+.2f (%.2f)'%(a[0],e[0],a[2],e[2],-a[1],e[1]))
    A=means(k,['held','thr']); s=A['held']; n=A['n']; print('held by catcher-season (15 tries or more), 10 25 50 75 90: %s; sd %.1f, luck alone %.1f'%(pcs(100*s,f='%.0f'),100*np.average((s-np.average(s,weights=n))**2,weights=n)**.5,100*np.sqrt((s.mean()*(1-s.mean())*len(n)/n.sum()))))
    m=onto(k[k.held==0]); r=row(m); z=[row(m,x,x=1.)[0] for x in ('s',)]; vc,sc=curve(m.d.values,m.sp.values); m['sc']=sc; print("throws made: the row %.2f (%.2f), tenth %.2f (%.2f); its tenth asks %.2f by Savant's seconds, %.2f by the curve; between tries %.2f (%.2f)"%(*r,r[2]*10*z[0],r[2]*10*row(m,'sc',x=1.)[0],*within(m)))
    # by year and by the catcher's own holding
    for y in (2024,2025,2026): q=onto(m[m.y==y]); print('  %d throws made: row %.2f (%.2f), tenth %.2f (%.2f)'%(y,*row(q)))
    # a right model with MLB's holds: a throw made is caught by a curve of seconds to spare; a held one never
    rng=np.random.default_rng(11); pc=means(k,['pop'],1)['pop']; pc=np.where(pc>0,pc,np.nan)[k.g]; pc=np.where(np.isnan(pc),np.nanmean(pc),pc); real=row(k); T=(k.held==0).values; o=k.out[T].mean(); _,sc=curve(k.d.values,k.sp.values)
    # his chance to hold, smooth: by feet to go (their square), speed and delayed or not
    x=(k.d.values-56)/3; X=np.column_stack([np.ones(len(k)),x,x*x,x**3,k.sp-27.5,k.delay]); b=np.zeros(6)
    for _ in range(12): q=1/(1+np.exp(-X@b)); b+=np.linalg.solve((X*(q*(1-q))[:,None]).T@X,X.T@(k.held-q))
    ph=1/(1+np.exp(-X@b))
    for nm,s in (("Savant's seconds",k.s.values),("the curve's seconds",sc)):
        def P(A): u=pc-s; L=brentq(lambda l:ndtr(-(u+l)/A)[T].mean()-o,-3,3); return ndtr(-(u+L)/A)
        for hn,H in (('the throws MLB held',1.*T),('held by feet, speed and delay',1-ph),('no holds, the same tenth and caught',None)):
            if H is None: continue
            F=lambda A:row(k.assign(q=P(A)*H),'q')[2]-real[2]; A=brentq(F,.09,.6); q=P(A)*H; r=row(k.assign(q=q),'q'); D=np.array([row(k.assign(q=(rng.random(len(q))<q)*1.),'q') for _ in range(300)])[:,0]; print('  right model with holds, %-20s %-32s width %.3f; a foot %.2f, tenth %.2f, between tries %.2f; drawn sd %.2f; MLB sits %+.1f of these errors off, %+.1f of .58'%(nm,hn,A,r[0],r[2],within(k.assign(q=q),'q')[0],D.std(),(real[0]-r[0])/D.std(),(real[0]-r[0])/.58))
    # ours with MLB's holds laid on it, on paper: our tries, his chance to hold by feet to go beyond the mean, level and width set to ours as played
    q=ourtries(); u=(q.d.values-q.d.mean()+k.d.mean()-56)/3; Xo=np.column_stack([np.ones(len(q)),u,u*u,u**3,q.v-27.5,np.zeros(len(q))]); po=1/(1+np.exp(-Xo@b)); g0=row(q,'pout')
    def Po(A,hh): L=brentq(lambda l:(ndtr(-(q.m+l)/A)*(1-hh)).mean()-.2138,-3,3); return ndtr(-(q.m+L)/A)*(1-hh)
    for nm,hh in (('no holds',0*po),('MLB\'s holds by feet',po),('holds the same at every distance',0*po+po.mean())): 
        A=brentq(lambda A:row(q.assign(z=Po(A,hh)),'z')[2]-10.19,.05,.6); r=row(q.assign(z=Po(A,hh)),'z'); print('  ours on paper, tenth 10.19 and caught 21.4 kept, %-34s: width %.3f, a foot %.2f, between tries %.2f; held %.1f of 100'%(nm,A,r[0],within(q.assign(z=Po(A,hh)),'z')[0],100*hh.mean()))
