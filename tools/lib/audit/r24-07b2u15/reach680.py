# 7b2u15, no season played: on e2's own chances (emulator), how far CPU.steal.habit moves the habit row, "never" and the curve, the total of tries kept; and how far a cost (s) off a left-hander inside the judged chance moves the start by hand, tries .78 kept.   python3 -W ignore reach680.py e2 SEED ..
from lib680 import *; L6=__import__('lib662'); arm=sys.argv[1]; S=[int(x) for x in sys.argv[2:]]; KAP=.602; l0=lev5(arm); c,t=load(DD,arm,S); c=c[c.base==1].reset_index(drop=True); H,A=prep(c); A.attrs['nc']=len(c); pw,nc,_=played_who(arm,S)
pk=pd.factorize(A.p.astype(str)+'/'+A.y.astype(str))[0]; one=(A.occ==1).values; N=len(c); n=np.bincount(c.rk,(c.occ==1)*1.); V=np.bincount(c.rk,c.v)/np.maximum(np.bincount(c.rk),1); q=n>=162; left=A.left.values.astype(int)
def row(w):
    lam=KAP*np.bincount(A.rk.values[one],w[one],len(n))[q]; rng=np.random.default_rng(680); return np.mean([L6.bn(rng.poisson(lam),n[q],L6.spd(V[q]))[1] for _ in range(6)])
def look(l,cost=0.):
    c0=c.xfer                   # the cost is the runner's own judgment: a sooner throw in the judged chance only
    c.attrs.pop('K10',None); e,w,o=both(c,H,A,l)
    if cost:
        k=1.05-l['hold']*c.hz.values; j=c.copy(); j['cov']=np.maximum(k+c.fl+c.xfer+c.thr,c['cov'])-cost*c.left; j['fl']=-9.; o2=E0.emu(j,l,1)['g0']*mult(l['when'],c,0); w=np.r_[o2,w[N:]]
    return e,w
def fix(e,w,LR,tot):            # ordinary goes scaled by hand: tries left over right as given, the total as given
    w=w.copy(); o=np.arange(len(w))<N; nh=np.bincount(c.left.astype(int)); a=lambda h:w[(left==h)&o].sum(); b=lambda h:w[(left==h)&~o].sum(); R=tot/(nh[0]+LR*nh[1]); f=[(R*nh[0]-b(0))/a(0),(LR*R*nh[1]-b(1))/a(1)]; w[o]*=np.array(f)[left[o]]; return w,f
e,w0=look(l0); T0=w0.sum(); g=who_goes(A,w0,KAP,nc); print('played %s: habit .82, never %.2f; emulated: habit %.3f'%(arm,pw['runner never'],row(w0)))
for h in (.62,.66,.70,.74,.78,l0['habit']):
    e,w=look(dict(l0,habit=h)); w*=T0/w.sum(); g=who_goes(A,w,KAP,nc); print('  habit %.2f: row %.3f | curve 10 to 90 and never %s | bands %s | caught %.2f'%(h,row(w),' '.join('%.2f'%g['runner '+z] for z in CUR),' '.join('%.1f'%g['band %d'%i] for i in range(5)),100*(w*e['pout']).sum()/w.sum()))
print('the hand: cost, s | at release left less right (MLB +.27) | feet to go (-.59) | gain left (10.89), right | caught left less right, all tries | left goes x')
for k in (0.,.02,.04,.06,.10,.15,.2):
    e,w=look(l0,k); w,f=fix(e,w,.78,T0); r=hrows(e['T2'],e['d'],A.left,pk,w); m=lambda x,h:(w*x)[left==h].sum()/w[left==h].sum(); print('  %.2f | %+.3f | %+.3f | %.2f %.2f | %+.2f | %.2f'%(k,r['relhand'],r['dhand'],m(e['gain'],1),m(e['gain'],0),100*(m(e['pout'],1)-m(e['pout'],0)),f[1]))
