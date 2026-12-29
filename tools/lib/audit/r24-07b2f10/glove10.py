# 7b2f10 (654), parts 4 and 5. Every low ball by who ended with it and whether anyone was out, nobody charged: (a) by feet from the nearest man's usual spot to the ball's line; (b) the charge-free level (dir7.py) for all three ends at once: an outfielder ended with it; infield, nobody out; an out. MLB's "through" is DEFL=1's.   python3 -I -W ignore glove10.py BANDS ARM .. | ENDS ARM .. | PAST ARM ..
import sys; W=sys.argv[1]; ARMS=[a for a in sys.argv[2:] if '=' not in a]; sys.path.insert(0,'../r24-07b2f9b'); sys.argv=['dir7.py','DEFL=1']; exec(open('../r24-07b2f9b/dir7.py').read().split('MS=[mine')[0])
FTB=[0,3,6,10,15,99]; SPD=((0,80),(80,90),(90,98),(98,140)); SEEDS=(631,632,633,634)
b['noout']=(~b.thru&((b.hit>0)|(b.err>0)|b.events.eq('fielders_choice'))); b['E']=(b.err>0)&~b.thru; b['out']=~b.thru&~b.noout; b['H']=(b.hit>0)&~b.thru
def ends(o): o['noout']=~o.thru&(o.code>=7); o['E']=~o.thru&(o.code==7); o['H']=~o.thru&(o.code>=8); o['out']=~o.thru&~o.noout; return o
def oursat(a,s): o=us4(a,s); return ends(o)
def us4(a,s):   # dir7's us() on this step's four seasons for every arm
    g=globals(); keep=g['TOUCH']; g['TOUCH']=False; o0=g['ours']; g['ours']=lambda arm,seeds:o0(arm,SEEDS); o=us(a,s); g['ours']=o0; g['TOUCH']=keep; return o
def usual(z,mlbside):   # each man's usual spot by batter's side and first held or not: degrees, feet
    U=np.zeros((2,2,4,2)); 
    if mlbside: j=mlb(False); j['s']=state(j.bases)
    for l in (0,1):
        for t in (0,1):
            for i,p in enumerate((3,4,5,6)):
                if mlbside: k=(j.pos==p)&((j.stand=='L')==bool(l))&(j.s==t); x,y=j.stx[k].mean(),j.sty[k].mean()
                else: k=(z.L==l)&(state(z.bases)==t); x,y=z['x%d'%p][k].mean(),z['y%d'%p][k].mean()
                U[l,t,i]=dg(x,y),np.hypot(x,y)
    return U
def aside_(z,U): V=U[z.L.values.astype(int),state(z.bases)]; d=V[...,1]*np.sin(np.radians(np.clip(z.g.values[:,None]-V[...,0],-85,85))); i=np.abs(d).argmin(1); return np.abs(d).min(1),i
MIX=lambda z:(z.L.astype(int)*2+state(z.bases))*100+pd.cut(z.ev,[0,70,80,85,90,94,98,102,140],labels=False,right=False).values*10+pd.cut(z.la,[-91,-5,1.5,6.5,99],labels=False).values
def share(m,o,c):   # MLB's share, ours on MLB's mix of side, held, speed and launch
    km,ko=MIX(m).values,MIX(o).values; w=pd.Series(km).value_counts(normalize=True); v=pd.Series(ko).value_counts(normalize=True); wt=pd.Series(ko).map(w/v).fillna(0).values; return 100*m[c].mean(),100*np.average(o[c].values,weights=wt)
def gerr(m,c): g=pd.factorize(m.game_pk)[0]; x=m[c].values*1.-m[c].mean(); return 100*np.sqrt((np.bincount(g,x)**2).sum())/len(x)
if W=='BANDS':
    M=[mine(s) for s in (1,2)]; UM=usual(None,True); 
    for m in M: m['f'],m['near']=aside_(m,UM)
    for a in ARMS:
        O=[oursat(a,s+9) for s in (1,2)]; UO=usual(O[0],False)
        for o in O: o['f'],o['near']=aside_(o,UO)
        print('== %s | feet from the nearest man\'s usual spot to the ball\'s line; of 100 such balls: an out | infield ended with it, nobody out (of it errors) | an outfielder ended with it: MLB, ours, ours less MLB (error); by year'%a)
        for lo,hi in ((0,140),)+SPD:
            for l,h in zip(FTB,FTB[1:]):
                R=[]
                for m,o in zip(M,O): f=lambda z:z[(z.ev>=lo)&(z.ev<hi)&(z.f>=l)&(z.f<h)]; x,y=f(m),f(o); R.append([share(x,y,c) for c in ('out','noout','E','thru')]+[[share(x[x.y==q],y,c) for q in (2024,2025,2026)] for c in ('out','noout','thru')])
                r=np.array([q[:4] for q in R]).mean(0); yr=np.array([[[v[1]-v[0] for v in c] for c in q[4:]] for q in R]).mean(0); e=[np.hypot(gerr(x,c),100*np.sqrt(y[c].mean()*(1-y[c].mean())/len(y))) for c in ('out','noout','thru')]
                print('  %3d to %3d mph, %2d to %2d ft, %4.1f of 100 low balls (ours %4.1f): out %4.1f %4.1f %+5.1f (%.1f) | infield %4.1f (%.1f) %4.1f (%.1f) %+5.1f (%.1f) | outfield %4.1f %4.1f %+5.1f (%.1f) || %s'%(lo,hi,l,h,100*len(x)/len(m),100*len(y)/len(o),*r[0],r[0,1]-r[0,0],e[0],r[1,0],r[2,0],r[1,1],r[2,1],r[1,1]-r[1,0],e[1],*r[3],r[3,1]-r[3,0],e[2],'; '.join(' '.join('%+.1f'%v for v in c) for c in yr)))
if W=='ENDS':
    M=[mine(s) for s in (1,2,3)]; as_=lambda z,c:z.assign(thru=z[c])
    print('by direction, side, first held, speed, launch (dir7.py\'s cells), of 1,000 low balls: MLB; ours less MLB (error over balls; over seasons); by year')
    for a in ARMS:
        O=[oursat(a,s+9) for s in (1,2,3)]; print('==',a)
        for n,f in (('every low ball',lambda z:z),)+tuple(('%d to %d mph'%(l,h),lambda z,l=l,h=h:z[(z.ev>=l)&(z.ev<h)]) for l,h in SPD):
            for c,t in (('thru','an outfielder ended with it'),('noout','infield, nobody out'),('H','  of it hits'),('E','  of it errors'),('out','an out')):
                x=[(as_(f(m),c),as_(f(o),c)) for m,o in zip(M,O)]; r=level(*x[0],B=20); A=lambda y:np.mean([level(m if y is None else m[m.y==y],o)[0] for m,o in x[:1 if y else 3]]); v=[A(y) for y in (2024,2025,2026)]; print('  %-16s %-28s %6.1f; %+6.1f (%.1f; %.1f) | %s'%(n,t,1000*x[0][0].thru.mean(),A(None),r[1],np.std(v,ddof=1)/3**.5,' '.join('%+.1f'%q for q in v)))
if W=='PAST':
    dw=b.defl.astype(bool); m=b; print('MLB, of 1,000 low balls: "deflected" in the words %.1f; then an outfielder had it %.1f; another of the infield %.1f (of 100 of these an out: %.0f); errors in all %.1f (the most that could have run through and be counted as the infield\'s)'%(1000*dw.mean(),1000*(dw&m.thru).mean(),1000*(dw&~m.thru).mean(),100*m.out[dw&~m.thru].mean(),1000*(m.err>0).mean()))
    PN=['P','C','1B','2B','3B','SS']; print('  first touched, then an outfielder had it, by P C 1B 2B 3B SS:',' '.join('%s %.1f'%(PN[p-1],1000*(dw&m.thru&(m.pos_==p)).mean()) for p in range(1,7)))
    for a in ARMS:
        L=[]
        for q in SEEDS: x=np.fromfile('/root/w/s651/%s-%d.f32'%(a,q),'f4').reshape(-1,102); p=np.fromfile('/root/w/s651/%s-%d.f32.past'%(a,q),'u1'); assert len(x)==len(p); k=(x[:,1].astype(float)<9.5)&(x[:,5]!=-1)&(x[:,5]!=-3)&(x[:,23]==0); L.append((x[k],p[k]))
        f=lambda g:[1000*g(x,p).mean() for x,p in L]; s=lambda v:'%.1f (%s)'%(np.mean(v),' '.join('%.1f'%q for q in v)); th=lambda x:x[:,4]>=6
        print('%s, of 1,000 low balls, four seasons: got by a man who had reached it %s; then an outfielder had it %s; another of the infield %s; of those an out %.0f of 100'%(a,s(f(lambda x,p:p>0)),s(f(lambda x,p:(p>0)&th(x))),s(f(lambda x,p:(p>0)&~th(x))),100*np.mean([(x[(p>0)&~th(x)][:,3]<7).mean() for x,p in L])))
        print('  by the first man it got by, then an outfielder\'s: P C 1B 2B 3B SS',' '.join('%s %.1f'%(PN[i-1],np.mean(f(lambda x,p,i=i:(p==i)&th(x)))) for i in range(1,7)))
        for l,h in SPD: k=(m.ev>=l)&(m.ev<h); print('  %d to %d mph: MLB off a glove to an outfielder %.1f, ours past one %.1f of 1,000 such'%(l,h,1000*(dw&m.thru)[k].mean(),np.mean([1000*((p>0)&th(x))[(x[:,0]>=l)&(x[:,0]<h)].mean() for x,p in L])))
if W=='SUM':   # written after BANDS was seen: what the near balls (0 to 10 ft of a man's usual spot) and the wide ones (10 up) are worth, of 1,000 low balls: MLB's share of the balls x (ours less MLB's); error by games and by our balls
    M=[mine(s) for s in (1,2,3)]; UM=usual(None,True)
    for m in M: m['f'],m['near']=aside_(m,UM)
    print('of 1,000 low balls, ours less MLB (error); by year: near 0 to 10 ft | wide 10 up')
    for a in ARMS:
        O=[oursat(a,s+9) for s in (1,2,3)]; UO=usual(O[0],False)
        for o in O: o['f'],o['near']=aside_(o,UO)
        for c,t in (('thru','an outfielder ended with it'),('noout','infield, nobody out'),('out','an out')):
            T=[]
            for bands in (((0,3),(3,6),(6,10)),((10,15),(15,99))):
                def one(y):
                    v=[]; e=0
                    for m,o in zip(M,O):
                        m_=m if y is None else m[m.y==y]; s=0
                        for l,h in bands: x,z=m_[(m_.f>=l)&(m_.f<h)],o[(o.f>=l)&(o.f<h)]; q=share(x,z,c); w=len(x)/len(m_); s+=10*w*(q[1]-q[0]); e+=(10*w)**2*(gerr(x,c)**2+1e4*z[c].mean()*(1-z[c].mean())/len(z))/3
                        v.append(s)
                    return np.mean(v),e**.5
                r=one(None); T.append('%+6.1f (%.1f); %s'%(*r,' '.join('%+.1f'%one(y)[0] for y in (2024,2025,2026))))
            print('  %-5s %-28s %s'%(a,t,' | '.join(T)))
