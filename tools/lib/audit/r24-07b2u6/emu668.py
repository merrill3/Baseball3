# 7b2u6: every chance recorded (rec668.js, file.ch) put through the race again with any set of levers: no new play. One draw of each random number a chance, always the same ones; a chance counts by how likely he is to go. Fits the levers on plan.md's rows.
#   python3 -W ignore emu668.py DIR ARM LEVERS.json|who OUT.json SEED ..      (DIR/ARM-SEED: the seasons whose chances are used; LEVERS: what they were played with; out/base.json: read668.py's rows of the played arm)
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u4']
from lib662 import *; from scipy.special import ndtr; from scipy.optimize import least_squares
CH='G inn half outs b s lead base occ r v j ld judge z p left c fl xfer thr cov spot'.split(); TR='base r p c left out n v lead start fl xfer thr cov margin outs occ'.split()
H=os.path.dirname(os.path.abspath(__file__)); TAU=.74; LEAD={1:12.,2:18.}; SEC={1:3.,2:7.}; TAG=.12; WHO=json.load(open(H+'/../r24-07b2u4/arms/lwho.json')); RATE={1:(.067,.68,.85),2:(.038,.78,.92)}
dist=lambda t,v:np.where(t<=0,0,v*t-TAU*v*(1-np.exp(-np.maximum(t,0)/TAU)))
def crun(d,v):
    t=d/v+.8*TAU
    for _ in range(8): t=t-(dist(t,v)-d)/np.maximum(v*(1-np.exp(-t/TAU)),1e-6)
    return t
def rtime(d,v): s=v*v/40; return np.where(d<=s,np.sqrt(np.maximum(d,0)/10),v/20+(d-s)/v)   # the steady push (lib662's run(), turned round)
def load(D,arm,S,rng=np.random.default_rng(668)):
    o=[]; t=[]
    for s in S: o.append(pd.read_csv('%s/%s-%d.ch'%(D,arm,s),sep='\t',header=None,names=CH).assign(y=s)); t.append(pd.read_csv('%s/%s-%d.tr'%(D,arm,s),sep='\t',header=None,names=TR).assign(y=s))
    c=pd.concat(o,ignore_index=True); t=pd.concat(t,ignore_index=True); n=len(c)
    tt=t[t.margin.notna()].groupby(['y','c','base']).thr.mean(); c['thrT']=pd.MultiIndex.from_frame(c[['y','c','base']]).map(tt); c['thrT']=c.thrT.fillna(c.thr).astype(float)
    pf=c.groupby(['y','p']).fl.first(); d=(t.fl-pd.MultiIndex.from_frame(t[['y','p']]).map(pf).astype(float)).dropna().values; c['dfl']=rng.choice(d,n)
    for k in ('z1','z2','ze','za'): c[k]=rng.normal(0,1,n)
    c['u']=rng.random(n); state(c); c['rk']=pd.factorize(c.r.astype(str)+'/'+c.y.astype(str))[0]; return c,t
from lib659 import state
def mult(w,c,k): return np.array(w['outs'][k])[c.outs]*(np.array(w['score3'])[c.sc] if k else np.array(w['score'])[c.late,c.sc])*np.array(w['hand'][k])[c.left]
def emu(c,l,b):     # c: chances of base b. l: 662's levers and run, sd, seen, after, level (lists by base). Adds w, out, gain, T2, d (from the base at the catch), pop
    f=l['feet']; k=b-1; v=c.v.values; ld=LEAD[b]+f*c.ld.values; dj=f*(c.j.values-.12); new='after' in l
    if new: ru=l['run'][k]; begin=1.05-ru+dj; R=crun; lead=ld
    else: begin=.12+dj; R=rtime; lead=ld+SEC[b]
    key=(new,f); K=c.attrs.setdefault('K',{}); K[key]=K.get(key) or (R(90-lead,v),R(90-lead,27.5)); Rv,Ra=K[key]; ad=.8*(Ra-Rv); tr=begin+Rv+ad; bs=np.maximum(1.05+c.fl+c.xfer+c.thr,c['cov']).values; fl=(c.fl+c.dfl).values; bt=np.maximum(1.05+fl+c.xfer+c.thrT,c['cov']).values; err=.8*c.judge.values*c.ze.values
    if new: s1,s2=l['sd']*l['seen']**.5,l['sd']*(1-l['seen'])**.5; m=bs+TAG-tr+l['level'][k]+s1*c.z1.values; p=ndtr((m+err)/np.hypot(l['after'][k],s2)); early=s1*c.z1.values+s2*c.z2.values; mt=bt+TAG-tr+l['level'][k]+early; pout=ndtr(-mt/l['after'][k])
    else: sd=(.07**2+(l['luck']/1.7)**2)**.5; p=1/(1+np.exp(-(bs+TAG-tr+err)/sd)); early=0*v; mt=bt+TAG-tr; pout=1/(1+np.exp(np.clip(mt/sd,-50,50)))
    r,mn,fu=RATE[b]; g=np.where(p<mn,0,r*np.minimum(1,(p-mn)/(fu-mn)))*np.exp(l['green']*(v-27.5)+l['habit']*c.z.values)
    D=dist if new else (lambda t,v:run(np.maximum(t,0),v)); t0=1.05-begin+early; tA=t0; t0=t0-(ad if new else 0); gain=D(t0,v)+(0 if new else SEC[b]); return dict(g0=g,pout=pout,gain=gain,T2=ld+gain,d=90-lead-D(t0+fl,v),pop=(c.xfer+c.thrT).values,gainA=D(tA,v)+(0 if new else SEC[b]))
def wlogit(X,p,w):
    b=np.zeros(X.shape[1])
    for _ in range(12): q=1/(1+np.exp(-X@b)); W=w*q*(1-q); b+=np.linalg.solve((X*W[:,None]).T@X,X.T@(w*(p-q)))
    return b
wm=lambda x,w:(x*w).sum()/w.sum()
def rows(c,e,w):
    v=c.v.values; o=wm(e['pout'],w); X=np.column_stack([np.ones(len(v)),v-27.5,e['T2']-wm(e['T2'],w)]); r=dict(out=100*o,foot=100*wlogit(X,e['pout'],w)[2]*o*(1-o)); i=np.argsort(v); cw=np.cumsum(w[i])/w.sum(); th=np.empty(len(v),int); th[i]=np.minimum((cw*3).astype(int),2); G=[wm(e['gain'][th==k],w[th==k]) for k in range(3)]; r.update(sdg=wm((e['gain']-wm(e['gain'],w))**2,w)**.5,slow=G[0]-G[2],gain=wm(e['gain'],w),d=wm(e['d'],w),v=wm(v,w)); h=[wm(e['gainA'][th==k],w[th==k]) for k in (0,2)]; r['slow, the old reading']=h[0]-h[1]; return r
def cells(b): return [('outs',(b-1,i),'outs %d'%i,lambda d,i=i:d.outs==i) for i in range(3)]+([('score',(l,i),('7th on, ' if l else 'score ')+SC[i],lambda d,i=i,l=l:(d.sc==i)&(d.late==l)) for l in (0,1) for i in range(7)] if b==1 else [('score3',(i,),'score '+SC[i],lambda d,i=i:d.sc==i) for i in range(7)])+[('hand',(b-1,i),('right-hander','left-hander')[i],lambda d,i=i:d.left==i) for i in (0,1)]
def tables(new,C,E,TG,b):     # each cell's tries to its target
    w=new['when']; c=C[b]; k=b-1; G=E['g0']; nf=~((c.b==3)&(c.s==2)&(c.outs<2)).values; key=(c.outs*1000+c.sc*100+c.late*10+c.left).values; U,iv=np.unique(key[nf],return_inverse=True); q=pd.DataFrame(dict(outs=U//1000,sc=U//100%10,late=U//10%10,left=U%10)); gs=np.bincount(iv,G[nf]); L=[(n,i,np.flatnonzero(f(q)),TG[b][nm]) for n,i,nm,f in cells(b)]   # summed by state first
    for _ in range(100):
        for n,i,ix,t in L:
            f=t/max((gs[ix]*mult(w,q.iloc[ix],k)).sum(),1e-9)
            if len(i)==1: w[n][i[0]]*=f
            else: w[n][i[0]][i[1]]*=f
    for n in ('outs','hand'):
        x=np.array(w[n][k])[c.outs if n=='outs' else c.left].mean(); w[n][k]=[q/x for q in w[n][k]]
        if k: w['score3']=[q*x for q in w['score3']]
        else: w['score']=[[q*x for q in s] for s in w['score']]
def gapof(c,w): a=pd.DataFrame(dict(rk=c.rk.values,v=c.v.values,w=w))[(c.occ==1).values].groupby('rk').agg(v=('v','mean'),w=('w','sum'),n=('w','size')); a=a[a.n>=162]; i=np.digitize(a.v,np.quantile(a.v,[1/3,2/3])); q=[a.w[i==k].sum()/a.n[i==k].sum() for k in range(3)]; return np.log(q[2]/q[0]),a.v[i==2].mean()-a.v[i==0].mean()
