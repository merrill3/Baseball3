# 7b2u8: 7b2u7's emulator (emu669.py) with STEAL.hold, adapt and lead; pitchers' rows; a played arm's tries with his Hold in them.
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u7']
import emu669 as E9; from emu669 import *; H=os.path.dirname(os.path.abspath(__file__)); load9=E9.load
def lev(n):
    f='%s/arms/l%s.json'%(H,n); f=f if os.path.exists(f) else '%s/../r24-07b2u7/arms/l%s.json'%(H,n); return dict(dict(dict(adapt=.8,hold=0.,lead=[12.,18.]),**json.load(open(f))),**(dict(hold=0.) if n=='c1' else {}))      # c1 was played with every Hold at 0 (670)
def lev0(n): return {} if n=='who' else lev(n)
def load(D,arm,S):      # hz: his Hold z; from file.hz, or (an arm without Hold) one drawn for each pitcher
    c,t=load9(D,arm,S); z={}
    for s in S:
        f='%s/%s-%d.hz'%(D,arm,s)
        if os.path.exists(f):
            for l in open(f): p,v=l.split('\t'); z[s,p]=float(v)
    if any(z.values())==0 and lev0(arm).get('hold') and arm!='c1': sys.exit('Hold is on in %s and 0 for every pitcher'%arm)
    if not any(z.values()): rng=np.random.default_rng(670); z={k:rng.normal() for k in sorted({(y,str(p)) for y,p in zip(c.y,c.p)})}
    for d in (c,t): d['hz']=[z.get((y,str(p)),0.) for y,p in zip(d.y,d.p)]
    return c,t
def emu(c,l,b):
    f=l['feet']; k=b-1; v=c.v.values; h=-l['hold']*c.hz.values; ld=l['lead'][k]+f*c.ld.values; dj=f*(c.j.values-.12); begin=1.05-l['run'][k]+dj; key=(l['path'],f,l['lead'][k]); K=c.attrs.setdefault('K10',{})
    if key not in K: K[key]=(crun(l['path']-ld,v),crun(l['path']-ld,27.5))
    Rv,Ra=K[key]; ad=l['adapt']*(Ra-Rv); tr=begin+Rv+ad; bs=np.maximum(1.05+h+c.fl+c.xfer+c.thr,c['cov']).values; fl=(c.fl+c.dfl).values; bt=np.maximum(1.05+h+fl+c.xfer+c.thrT,c['cov']).values; err=.8*c.judge.values*c.ze.values
    s1,s2=l['sd']*l['seen']**.5,l['sd']*(1-l['seen'])**.5; early=s1*c.z1.values+s2*c.z2.values; L=TAG+l['level'][k]-tr; p=ndtr((bs+L+s1*c.z1.values+err)/np.hypot(l['after'][k],s2)); pout=ndtr(-(bt+L+early)/l['after'][k])
    r,mn,fu=RATE[b]; g=np.where(p<mn,0,r*np.minimum(1,(p-mn)/(fu-mn)))*np.exp(l['green']*(v-27.5)+l['habit']*c.z.values)
    t0=1.05+h-begin+early; tq=t0-l['at']*ad; gain=dist(tq,v); return dict(g0=g,pout=pout,gain=gain,T2=ld+gain,d=l['path']-ld-dist(tq+fl,v),pop=(c.xfer+c.thrT).values,gainA=dist(t0,v))
def lasting(k,x,w,least=5):     # sd between pitchers (k: his number) of the mean of x, less each mean's own chance; seasons whose tries (w) come to `least`
    n=np.bincount(k,w); m=np.bincount(k,w*x)/np.maximum(n,1e-9); s=np.bincount(k,w*(x-m[k])**2); q=n>=least; W=s[q].sum()/(n[q]-1).sum(); return max(np.average((m[q]-np.average(m[q],weights=n[q]))**2,weights=n[q])-W*(q.sum()-1)/n[q].sum(),1e-6)**.5
def thirds(v,w): i=np.argsort(v,kind='stable'); th=np.empty(len(v),int); th[i]=np.minimum((np.cumsum(w[i])/w.sum()*3).astype(int),2); return th
def erows(c,e,w,b):
    r=E9.erows(c,e,w,b)
    if b==1:
        k=c.attrs.get('pk')
        if k is None: k=c.attrs['pk']=pd.factorize(c.p.astype(str)+'/'+c.y.astype(str))[0]
        n=np.bincount(k,w); m=np.bincount(k,w*e['gain'])/np.maximum(n,1e-9); q=n>=5; mu=np.average(m[q],weights=n[q]); s=np.bincount(k,w*w)/np.maximum(n,1e-9)**2; W=np.bincount(k,w*(e['gain']-m[k])**2)/np.maximum(n,1e-9)
        r['hold']=max(np.average((m[q]-mu)**2-W[q]*s[q],weights=n[q]),1e-6)**.5; th=thirds(c.v.values,w); o=[100*wm(e['pout'][th==i],w[th==i]) for i in (0,2)]; r['sf']=o[0]-o[1]
    return r
def tries(D,arm,S,l,t=None):
    t=load(D,arm,S)[1] if t is None else t
    if l is None: return E9.tries(D,arm,S,None,t)
    pa=l['path']; fr=pa-t.lead; o=1.05-l['hold']*t.hz-t.start-l['at']*l['adapt']*(crun(fr,27.5)-crun(fr,t.v)); t['pout']=ndtr(-(t.margin+t.base.map({1:l['level'][0],2:l['level'][1]}))/t.base.map({1:l['after'][0],2:l['after'][1]}))
    t['gain']=dist(o,t.v); t['T2']=t.lead+t.gain; t['d']=pa-t.lead-dist(o+t.fl,t.v); t['pop']=t.xfer+t.thr; return t
def pitnum(k): return pd.factorize(k.p.astype(str)+'/'+k.y.astype(str))[0]
