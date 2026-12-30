# 7b2u13: 670's emulator with the handed start: every recorded chance also carries, at its small weight, the start he might be handed. No new play.
from lib676 import *; from scipy.special import ndtr; from scipy.stats import poisson
OM=json.load(open(H5+'/out/mlb676.json')); FT={'big':np.array(OM['big feet']),'early':np.array(OM['early feet'])}; FR=.1
def rates(kappa):               # the lever: MLB's listed tries per chance over the share of goes that become tries
    return {k:[round(OM[n][h][0]/1000/kappa,6) for h in (0,1)] for k,n in (('big','big jump'),('early','early break'))}
def prep(c):                    # a tenth of the chances, each with a start of each kind
    rng=np.random.default_rng(676); s=np.sort(rng.choice(len(c),int(FR*len(c)),replace=False)); H=c.iloc[np.r_[s,s]].reset_index(drop=True); H['early']=np.repeat([0,1],len(s)); u=rng.random(len(H)); g=np.linspace(0,1,11); H['TT']=np.where(H.early==1,np.interp(u,g,FT['early']),np.interp(u,g,FT['big']))
    k=[x for x in c.columns if x in ('y','c','p','v','rk','occ','left')]; A=pd.concat([c[k],H[k]],ignore_index=True); return H,A
def emuh(H,l):                  # as emu670.emu for a handed start of second
    f=l['feet']; v=H.v.values; h=-l['hold']*H.hz.values; ld=l['lead'][0]+f*H.ld.values; begin=1.05-l['run'][0]+f*(H.j.values-.12); Rv,Ra=crun(l['path']-ld,v),crun(l['path']-ld,27.5); ad=l['adapt']*(Ra-Rv); T=crun(H.TT.values-ld,v)
    early=T-(1.05+h-begin-l['at']*ad); fl=(H.fl+H.dfl).values; bt=np.maximum(1.05+h+fl+H.xfer+H.thrT,H['cov']).values; po=np.where(H.early==1,0.,ndtr(-(bt+TAG+l['level'][0]-(begin+Rv+ad)+early)/l['after'][0])); return dict(pout=po,gain=H.TT.values-ld,T2=H.TT.values,d=l['path']-ld-dist(T+fl,v),pop=(H.xfer+H.thrT).values,gainA=H.TT.values-ld)
def hw(H,hd):                   # weights of the handed rows (in goes)
    if not hd: return np.zeros(len(H))
    L=H.left.values.astype(int); return np.where(H.early==1,np.array(hd['early'])[L],np.array(hd['big'])[L])/FR
def both(c,H,A,l,total=None):   # ordinary and handed together: rows of A, their weights in goes. total: all goes, the ordinary ones scaled to the rest
    c.attrs.pop('K10',None); e=E0.emu(c,l,1); w=e['g0']*mult(l['when'],c,0); q=hw(H,l.get('handed')); o=emuh(H,l)
    if total: w=w*(total-q.sum())/w.sum()
    return {k:np.r_[e[k],o[k]] for k in ('pout','gain','T2','d','pop','gainA')},np.r_[w,q],w
def shape(d,w): m=(w*d).sum()/w.sum(); i=np.argsort(d); u=(np.cumsum(w[i])-.5*w[i])/w.sum(); a,b=np.interp([.1,.9],u,d[i]); return dict(width=b-a,far6=100*w[d-m>=6].sum()/w.sum())
def who_goes(A,w,kappa,nc,runners=True):     # tries of 1,000 chances by speed band and the curve by runner, first alone occupied; nc: chances (ours by the pitch log)
    o=(A.occ==1).values; b=band(A.v.values); t=np.bincount(b[o],w[o],5)*kappa; r={'band %d'%i:1000*t[i]/nc[i] for i in range(5)}
    k=A.attrs.get('cv')
    if k is None: n=np.bincount(A.rk.values[:NC(A)],(A.occ.values[:NC(A)]==1)*1.); q=n>=162; k=A.attrs['cv']=(n,q,np.random.default_rng(6760).random((24,q.sum())))
    n,q,u=k; lam=kappa*np.bincount(A.rk.values[o],w[o],len(n))[q]; x=100*poisson.ppf(u,lam)/n[q]; r.update(zip(['runner '+z for z in CUR],np.r_[np.percentile(x,[10,25,50,75,90]),100*np.exp(-lam).mean()])); return r
def NC(A): return A.attrs['nc']
def played_who(arm,S):          # the same from the seasons themselves
    Z=[season((DD,arm,s)) for s in S]; P=pd.concat([z['P'] for z in Z]); T=pd.concat([z['T'] for z in Z]); a=L6.runners(dict(P=P,T=T,Tall=T),.435); b=band(a.v); n=np.bincount(b,a.n_init,5); t=np.bincount(b,a.t,5); r={'band %d'%i:1000*t[i]/n[i] for i in range(5)}; q=a[a.n_init>=162]; r.update(zip(['runner '+z for z in CUR],curve(q.t,q.n_init))); return r,n,a
