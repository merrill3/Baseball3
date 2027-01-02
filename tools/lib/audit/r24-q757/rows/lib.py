# checker's own cells and rows for 757. Counts and fitted numbers only.
import os,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); YS=(2024,2025,2026); ST=np.arange(-8,9,2); NC=1512
HC=((25,32),(32,40),(40,50),(50,999))
def load(): return pd.read_pickle(H+'/m.pkl')
def own_d(m,season=True):
    bs=m.bs.values; ok=np.isfinite(bs)&np.isfinite(m.ins.values)&np.isfinite(m.mph.values)&np.isfinite(m.z.values)&(bs>=50)
    key=m.unit.values.astype(np.int64)*10+((m.y.values-2024) if season else 0); u=np.unique(key,return_inverse=True)[1]
    n=np.bincount(u,ok); mu=np.bincount(u,np.where(ok,bs,0.))/np.maximum(n,1); return np.where(ok&(n[u]>=50),bs-mu[u],np.nan),u
def wquant(v,w,ps):   # v, w already sorted by v
    c=np.cumsum(w); return [v[min(np.searchsorted(c,p/100*c[-1]),len(v)-1)] for p in ps]
class Rows:
    def __init__(s,m,season=True,cut=None):
        d,hu=own_d(m,season); m=m.assign(d=d,hu=hu); s.m=m
        t9=((m.res>0)&np.isfinite(m.dep)&np.isfinite(m.ad)&(np.abs(m.d)<=9)).values; tF=((m.res>0)&np.isfinite(m.dep)&np.isfinite(m.ad)&np.isfinite(m.d)).values
        if cut is None: cut=(np.percentile(m.z.values[t9],[100/6*i for i in range(1,6)]),np.percentile(m.ins.values[t9],[100/3,200/3]))
        s.cut=cut; zz=np.digitize(m.z.values,cut[0]); xx=np.digitize(m.ins.values,cut[1]); dp=np.digitize(m.dep.values,np.arange(12,49,3))
        cell=((m.kind.values.astype(int)*14+dp)*2+(m.st.values>=2))*18+zz*3+xx
        s.ng=int(m.gm.max())+1; gy=np.zeros(s.ng,int); gy[m.gm.values]=m.y.values; go=np.zeros(s.ng,int); go[m.gm.values]=m.odd.values; s.gy,s.go=gy,go
        f=lambda i:dict(gm=m.gm.values[i],y=m.y.values[i],cell=cell[i],st=(np.clip(np.round(m.d.values[i]/2),-4,4)+4).astype(int),kind=m.kind.values[i].astype(int),res=m.res.values[i],la=m.la.values[i],ev=m.ev.values[i],
                        u=(m.la.values-m.aa.values)[i],d=m.d.values[i],z=m.z.values[i],ins=m.ins.values[i],dep=m.dep.values[i],two=(m.st.values[i]>=2).astype(float),hu=m.hu.values[i],mph=m.mph.values[i],unit=m.unit.values[i])
        s.t=f(t9); s.a=f(tF); s.mix=np.bincount(s.t['cell'],minlength=NC)/t9.sum(); s.mixF=np.bincount(s.a['cell'],minlength=NC)/tF.sum()
        s.oev=np.argsort(s.t['ev'],kind='stable'); b=(m.res==2).values; s.b=dict(gm=m.gm.values[b],la=m.la.values[b],ev=m.ev.values[b])
    def weights(s,mm,minn=1,common=False,sub=None,mix=None,extra=None):
        t=s.t; mix=s.mix if mix is None else mix; mu=mm if sub is None else mm*sub; key=t['cell']*9+t['st']; n=np.bincount(key,mu,NC*9).reshape(NC,9); keep=n>=minn
        if common: keep=keep&keep.all(1)[:,None]
        w=np.where(keep.ravel()[key],mu*mix[t['cell']]/np.maximum(n.ravel()[key],1e-12),0.); tot=np.bincount(t['st'],w,9); cov=np.array([mix[keep[:,j]].sum() for j in range(9)])
        return w/np.maximum(tot,1e-300)[t['st']],cov
    def rows(s,mg,minn=1,common=False,own_base=False,w=None,detail=False):
        t=s.t; mm=mg[t['gm']].astype(float); st=t['st']; R={}
        if w is None: w,cov=s.weights(mm,minn,common)
        else: cov=np.full(9,np.nan)
        rd=np.isfinite(t['la'])&np.isfinite(t['ev'])
        R['fair']=100*np.bincount(st,w*(t['res']==2),9); R['foul25']=100*np.bincount(st,w*((t['res']==1)&rd&(t['la']>=25)),9)
        # B: the turn inside cell x step, widened by n/(n-1)
        i=np.isfinite(t['u'])&(mm>0); wb=w if not own_base else s.weights(mm,minn,common,sub=np.isfinite(t['u']).astype(float))[0]
        key=(t['cell']*9+st)[i]; u=t['u'][i]; mi=mm[i]; n=np.bincount(key,mi,NC*9); mu=np.bincount(key,mi*u,NC*9)/np.maximum(n,1e-9); e=(u-mu[key])*np.sqrt(n/np.maximum(n-1,1))[key]; x=np.where(n[key]>1.5,wb[i],0.)
        R['turnSD']=np.sqrt(np.bincount(st[i],x*e*e,9)/np.maximum(np.bincount(st[i],x,9),1e-300))
        wd=w if not own_base else s.weights(mm,minn,common,sub=rd.astype(float))[0]; D=[]
        for j in range(9): k=s.oev[(rd&(st==j)&(wd>0))[s.oev]]; D.append(wquant(t['ev'][k],wd[k],(50,90)) if len(k) else [np.nan,np.nan])
        D=np.array(D); R['ev50']=D[:,0]; R['ev90']=D[:,1]
        if detail:
            for c in ('z','ins','dep','two'): R['held_'+c]=np.bincount(st,w*t[c],9)
            for k in range(3): R['held_kind%d'%k]=np.bincount(st,w*(t['kind']==k),9)
            for c in ('z','ins','dep','two'): R['played_'+c]=np.bincount(st,mm*t[c],9)/np.maximum(np.bincount(st,mm,9),1e-9)
            R['cover']=100*cov; R['balls']=np.bincount(st,mm,9); R['effn']=np.bincount(st,w,9)**2/np.maximum(np.bincount(st,w*w/np.maximum(mm,1e-12),9),1e-300)
        return R
    def rowsE(s,mg):
        b=s.b; mb=mg[b['gm']].astype(float); return np.array([(mb*(b['ev']>=95)*(b['la']>=lo)*(b['la']<hi)).sum()/mg.sum() for lo,hi in HC])
    def rowsF(s,mg):
        a=s.a; ma=mg[a['gm']].astype(float); i=ma>0; c=a['cell'][i]; d=a['d'][i]; mi=ma[i]; n=np.bincount(c,mi,NC); mu=np.bincount(c,mi*d,NC)/np.maximum(n,1e-9)
        e=(d-mu[c])*np.sqrt(n/np.maximum(n-1,1))[c]; x=np.where(n[c]>1.5,mi*s.mixF[c]/np.maximum(n[c],1e-9),0.); sd=np.sqrt((x*e*e).sum()/x.sum()); sdplain=np.sqrt((np.where(n[c]>1.5,mi,0)*e*e).sum()/np.where(n[c]>1.5,mi,0).sum())
        nod=a['cell']%36+36*a['kind']; out=[sd,sdplain]
        for k in (np.ones(len(ma),bool),a['cell']%3==2,(a['kind']==0)&(a['mph']>=93)):
            k=k&(a['dep']>=12)&(a['dep']<=48)&(ma>0); g=nod[k]; w_=ma[k]; x_=a['dep'][k]; y_=a['d'][k]; nn=np.bincount(g,w_,108); ax=x_-(np.bincount(g,w_*x_,108)/np.maximum(nn,1e-9))[g]; ay=y_-(np.bincount(g,w_*y_,108)/np.maximum(nn,1e-9))[g]; out.append((w_*ax*ay).sum()/(w_*ax*ax).sum())
        return np.array(out)
def packet():   # the packet's own rows (read from its output file): name -> dict of columns
    P={}
    for ln in open('/home/user/Baseball3/tools/lib/audit/r24-07b2g13/out/rows.txt').read().split('\n')[1:]:
        if not ln.strip(): continue
        c=[x.strip() for x in ln.split('|')]; y=c[3].split(); eo=c[4].split(); j=c[6].split()
        P[(c[0],c[1])]=dict(all=float(c[2]),y=[float(v) for v in y],even=float(eo[0]),odd=float(eo[1]),input=float(c[5]),judged=float(j[0]),err=float(j[1]),flag=j[2],yr=float(c[8]))
    return P
