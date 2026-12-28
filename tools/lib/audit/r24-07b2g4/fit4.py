# 7b2g4 part 3: SWING.steer's ground side fitted on MLB's swings, even games of 2024-25, the camera's error drawn off first; matched on shares by 5 degrees in cells of hand, speed, launch, and where the bat pointed. Read on odd games and 2026.   ERR=3.8 python3 -W ignore fit4.py NAME WORDS   (WORDS: map,left,sd,lost,turned,topped,inside,at,A)
from lawd import *; E=float(os.environ.get('ERR','3.8')); NM,WD=AR4[1],AR4[2].split(','); m=swung(); m['laR']=m.la
KEEP=(m.la<=9).values; m=m[KEEP].reset_index(drop=True); tr=((m.yr<2026)&(m.game_pk%2==0)).values; od=((m.yr<2026)&(m.game_pk%2==1)).values; y26=(m.yr==2026).values
def drawn(d,s): d=d.copy(); a=true(m,'ad',E,s); b=true(m,'aa',E*.95,s+50); i=d.index.values; d['ad']=a[i]; d['aa']=b[i]; d['la']=d.la+np.random.default_rng(s+9).uniform(-.5,.5,len(d)); return d
REP=3; T0=m[tr]; I=[inp(drawn(T0,s)) for s in range(REP)]; I={k:np.concatenate([i[k] for i in I]) for k in I[0]}; Zz=draws(len(I['ad']),7)
def cells(d):
    R=d.R.values.astype(int); e=np.digitize(d.ev,[85,95]); l=np.digitize(d.la,[-15,-3]); a=np.digitize(d.ad,[-15,-8,-2,4,10]); s=np.digitize(d.ins,[-.4,.3]); hard=(d.ev>=85).values
    return [(R*3+e,6,3.),(R*9+e*3+l,18,1.),(np.where(hard,R*6+a,-1),12,1.),(np.where(hard,R*3+s,-1),6,.5)]
def shares(cs,p): 
    b=np.clip(((np.clip(p,-44.99,44.99)+45)//5).astype(int),0,17); o=[]; ok=abs(p)<=47
    for c,n,w in cs: h=np.bincount(c[ok&(c>=0)]*18+b[ok&(c>=0)],minlength=n*18).reshape(n,18).astype(float); o.append((h,w))
    return o
C0=cells(T0); C3=[(np.tile(c,REP),n,w) for c,n,w in C0]; OB=shares(C0,T0.land.values)
def resid(p):
    r=[]
    for (h,w),(o,_) in zip(shares(C3,p),OB): n=o.sum(1,keepdims=True); f=o/n; g=h/h.sum(1,keepdims=True); r.append((np.sqrt(w)*(g-f)*np.sqrt(n/n.sum())/np.sqrt((f+.01))).ravel()*1000)
    return np.concatenate(r)
def make(v):
    C=json.loads(json.dumps(ST0)); lo={}; k=0
    for w in WD:
        if w=='map': G=np.r_[v[k],v[k]+np.cumsum(np.exp(v[k+1:k+11]))]; C['ground']=G.tolist(); k+=11
        elif w=='left': C['left'][0]=v[k]; k+=1
        elif w=='at': C['stray']['at']=v[k]; k+=1
        else: lo[w]=v[k]; k+=1
    if lo: C['low']=lo
    return C
v0=[]; h0=[]
for w in WD:
    if w=='map': g=np.array(ST0['ground']); v0+=[g[0]]+list(np.log(np.diff(g))); h0+=[.5]+[.06]*10
    elif w=='left': v0+=[ST0['left'][0]]; h0+=[.5]
    elif w=='at': v0+=[ST0['stray']['at']]; h0+=[.3]
    else: v0+=[ST0[w]]; h0+=[dict(sd=.06,lost=.2,turned=.2,topped=.03,inside=.6,bat=.05,A=.5)[w]]
import lawd
def lawL(C,x,z):   # `lost` and `turned` may have a ground side too
    lo=C.get('low') or {}; 
    if 'lost' in lo or 'turned' in lo: air=1/(1+np.exp((10-x['la'])/2)); C=dict(C); C['lost']=C['lost']*air+lo.get('lost',C['lost'])*(1-air); C['turned']=C['turned']*air+lo.get('turned',C['turned'])*(1-air); C['low']={k:v for k,v in lo.items() if k not in ('lost','turned')}
    return law(C,x,z)
if __name__=='__main__':
    if os.environ.get('READ'): v0_=None
    v=np.array(v0,float); h0=np.array(h0); F=lambda v:resid(lawL(make(v),I,Zz)); f=F(v); print('start %.0f'%(f@f),flush=True); mu=.05
    for it in range(12):
        Jc=np.column_stack([(F(v+np.eye(len(v))[i]*h0[i])-F(v-np.eye(len(v))[i]*h0[i]))/2 for i in range(len(v))]); A=Jc.T@Jc; ok=0
        for _ in range(6):
            s=np.clip(-np.linalg.solve(A+mu*np.diag(np.diag(A)+1e-6),Jc.T@f),-4,4); n=v+s*h0; fn=F(n)
            if fn@fn<f@f: ok=1; break
            mu=mu*5+.01
        if not ok: break
        d=f@f-fn@fn; v,f=n,fn; mu/=4
        if d<.002*(f@f): break
    C=make(v); json.dump(C,open(ME4+'/out/steer-%s.json'%NM,'w')); print(NM,'%.0f'%(f@f),{k:(np.round(C[k],2).tolist()) for k in ('ground','left')},C.get('low'),'at %.2f'%C['stray']['at'])
    for nm,i in (('even',tr),('odd',od),('2026',y26)):
        d=m[i]; x=inp(drawn(d,21)); z=draws(len(d),22); o=[]
        for D in (ST0,C): p=lawL(D,x,z); hd=(d.ev>=85).values; fr=abs(p)<=47; o.append([off(p[fr&hd&(d.R==R).values],d.land.values[hd&(d.R==R).values]) for R in (True,False)]+[off(p[fr&~hd&(d.R==R).values],d.land.values[~hd&(d.R==R).values]) for R in (True,False)])
        print('  %-5s wrong place, hard right left, soft right left: was %s | now %s'%(nm,T(o[0],'%.0f'),T(o[1],'%.0f')),flush=True)
