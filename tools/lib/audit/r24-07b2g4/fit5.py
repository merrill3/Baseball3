# 7b2g4 part 3 again: SWING.steer's ground side on MLB's low balls, fair and foul together (a ball lost over a line is made up by one that comes back); the chance a ball stays in front of him is fitted beside it (by launch less climb and speed lost), and used nowhere else.   ERR=3.8 python3 -W ignore fit5.py NAME WORDS   (map,left,sd,lost,turned,topped,inside,at,A,bat)
from lawd2 import *; E=float(os.environ.get('ERR','3.8')); NM,WD=AR4[1],[w for w in AR4[2].split(',') if w!='-']; m=lowMLB(); tr=((m.yr<2026)&(m.game_pk%2==0)).values; od=((m.yr<2026)&(m.game_pk%2==1)).values; y26=(m.yr==2026).values; UK=np.array([-90,-60,-45,-30,-20,-10,0,10,25.]); REP=2
def drawn(i,s): d=m.copy(); d['ad']=true(m,'ad',E,s); d['aa']=true(m,'aa',E*.95,s+50); d['la']=d.la+np.random.default_rng(s+9).uniform(-.5,.5,len(d)); return d[i]
T0=m[tr]; I=[inp(drawn(tr,s)) for s in range(REP)]; I={k:np.concatenate([i[k] for i in I]) for k in I[0]}; Zz=draws(len(I['ad']),7)
def cells(d):
    R=d.R.values.astype(int); e=np.digitize(d.ev,[85,95]); l=np.digitize(d.la,[-15,-3]); a=np.digitize(d.ad,[-15,-8,-2,4,10,16]); s=np.digitize(d.ins,[-.4,.3]); hard=(d.ev>=85).values
    return [(R*3+e,6,3.),(R*9+e*3+l,18,1.),(np.where(hard,R*7+a,-1),14,1.),(np.where(hard,R*3+s,-1),6,.5)]
def shares(cs,p,w,fair):   # by cell: 18 bins of 5 degrees and the fouls, of every ball in it
    b=np.where(fair,np.clip(((np.clip(p,-44.99,44.99)+45)//5),0,17),18).astype(int); return [(np.bincount(c[c>=0]*19+b[c>=0],weights=w[c>=0],minlength=n*19).reshape(n,19),W) for c,n,W in cs]
C0=cells(T0); C3=[(np.tile(c,REP),n,w) for c,n,w in C0]; F0=(T0.F==1).values; OB=shares(C0,np.nan_to_num(T0.land.values),np.ones(len(T0)),F0); NT=[np.bincount(np.tile(c,REP)[np.tile(c,REP)>=0],minlength=n)*1. for c,n,_ in C0]
def resid(p,k):
    fr=abs(p)<=45; r=[]
    for (h,w),(o,_),n3 in zip(shares(C3,p,np.where(fr,k,0.),fr),OB,NT): n=o.sum(1,keepdims=True); f=o/n; g=h/n3[:,None]; g[:,18]=1-g[:,:18].sum(1); r.append((np.sqrt(w)*(g-f)*np.sqrt(n/n.sum())/np.sqrt(f+.005)).ravel()*1000)
    return np.concatenate(r)
def front(v): return 1/(1+np.exp(-(np.interp(np.clip(I['la']-I['aa'],-90,25),UK,v[:9])-v[9]*(I['lost']-.2)*5)))
def make(v):
    C=json.loads(json.dumps(ST0)); lo={}; k=0
    for w in WD:
        if w=='map': C['ground']=np.r_[v[k],v[k]+np.cumsum(np.exp(v[k+1:k+11]))].tolist(); k+=11
        elif w=='left': C['left'][0]=float(v[k]); k+=1
        elif w=='at': C['stray']['at']=float(v[k]); k+=1
        else: lo[w]=float(v[k]); k+=1
    if lo: C['low']=lo
    return C
v0=[]; h0=[]
for w in WD:
    if w=='map': g=np.array(ST0['ground']); v0+=[g[0]]+list(np.log(np.diff(g))); h0+=[.5]+[.06]*10
    elif w=='left': v0+=[ST0['left'][0]]; h0+=[.5]
    elif w=='at': v0+=[ST0['stray']['at']]; h0+=[.3]
    else: v0+=[ST0[w]]; h0+=[dict(sd=.06,lost=.2,turned=.2,topped=.03,inside=.6,bat=.05,A=.5)[w]]
nS=len(v0); v0+=[1.5]*9+[0.]; h0+=[.25]*9+[.15]
if __name__=='__main__':
    v=np.array(v0,float); h0=np.array(h0); F=lambda v:resid(lawL(make(v[:nS]),I,Zz),front(v[nS:])); f=F(v); mu=.05
    for it in range(14):
        J_=np.column_stack([(F(v+np.eye(len(v))[i]*h0[i])-F(v-np.eye(len(v))[i]*h0[i]))/2 for i in range(len(v))]); A=J_.T@J_; ok=0
        for _ in range(6):
            s=np.clip(-np.linalg.solve(A+mu*np.diag(np.diag(A)+1e-6),J_.T@f),-4,4); n=v+s*h0; fn=F(n)
            if fn@fn<f@f: ok=1; break
            mu=mu*5+.01
        if not ok: break
        d=f@f-fn@fn; v,f=n,fn; mu/=4
        if d<.002*(f@f): break
    C=make(v[:nS]); json.dump(C,open(ME4+'/out/steer-%s.json'%NM,'w')); print(NM,'left over %.0f'%(f@f),T(C['ground'],'%.1f'),'left %.2f'%C['left'][0],{k:round(q,3) for k,q in (C.get('low') or {}).items()},'at %.2f'%C['stray']['at'],'| front by turn',T(1/(1+np.exp(-v[nS:nS+9])),'%.2f'),'lost %.2f'%v[-1])
    fv=v[nS:]
    for nm,i in (('even',tr),('odd',od),('2026',y26)):
        d=m[i]; x=inp(drawn(i,21)); z=draws(len(d),22); kp=1/(1+np.exp(-(np.interp(np.clip(x['la']-x['aa'],-90,25),UK,fv[:9])-fv[9]*(x['lost']-.2)*5))); k=np.random.default_rng(5).random(len(d))<kp; p=lawL(C,x,z); fr=k&(abs(p)<=45); hd=(d.ev>=85).values; o=[]
        for h_ in (True,False):
            for R in (True,False): j=(hd==h_)&(d.R==R).values; o.append(off(p[fr&j],d.land.values[(d.F==1).values&j]))
        print('  %-5s wrong place, hard right left, soft right left: %s; fair of the low hard ones touched %.3f, MLB %.3f'%(nm,T(o,'%.0f'),fr[hd].mean(),(d.F==1).values[hd].mean()),flush=True)
