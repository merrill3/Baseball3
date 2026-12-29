# 7b2x part 4, item 3: one thing can be read from outs alone: how much later the runner is back (or sooner the ball there) than ours. Control on ours first, then MLB.   python3 -I -W ignore reader.py > out/reader.txt
import pandas as pd,numpy as np
from math import erf
A=20.; PH=np.vectorize(lambda z:.5*(1+erf(z/2**.5)))
def rt(d,v): d=np.maximum(d,0); da=v*v/2/A; return np.where(d<=da,np.sqrt(2*A*d)/A,v/A+(d-da)/v)
o=pd.read_pickle('/root/w/o644.pkl'); a=pd.read_pickle('/root/w/d644.pkl'); BX={1:(63.64,63.64),2:(0,127.28),3:(-63.64,63.64)}
W=['P','1B','2B','SS','3B']; oi=o[(~o.of)&(o.la<25)&(o.going==0)&o.who.isin(W)].copy()
AT={1:.55,2:0.,3:.55}
AV=oi.groupby(['who','b']).agg(cv=('cv','mean'),xf=('xf','mean'),fv=('fv','mean'),arm=('arm','mean')); BK=oi.groupby('b').back0.mean()
# throw time as the game's, for a throw under 100 ft and past it
GR={k:x[['xf','arm','cv']].values for k,x in oi.groupby(['who','b'])}; tb=None
def thr(d,arm): u=np.clip((d-100)/(TF-100),0,1); return .05+d/(arm*1.46667*(TS+(TL-TS)*u))
import re; t=open('/home/user/Baseball3/js/core/tune.js').read(); TF,TS,TL=(float(re.search(r'\b%s: ([\d.]+)'%k,t).group(1)) for k in('throwFar','throwShort','throwLong'))
def frame(b,who,tc,fd,out):
    k=[(w,b) for w in who]; v=AV.reindex(k); own=tc+.1+rt(fd-2,v.fv.values); th=np.maximum(tc+v.xf.values+thr(fd,v.arm.values),v.cv.values); f=pd.DataFrame(dict(tc=tc,own=own+.12,th=th+.12,y=out,b=b)); rr=np.random.default_rng(11); f['j']=range(len(f)); q=[]
    for w in set(who):   # the repair: the cover man, hands and arm drawn from ours' own (41 draws a ball), not averaged
        g=GR[(w,b)]; i=np.flatnonzero(np.asarray(who)==w); d=rr.integers(0,len(g),(len(i),41)); q.append((i,np.maximum(np.asarray(tc)[i,None]+g[d,0]+thr(np.asarray(fd)[i,None],g[d,1]),g[d,2])+.12))
    M=np.zeros((len(f),41)); 
    for i,v in q: M[i]=v[:,rr.permutation(41)]
    f.attrs['th']=M; return f
# expected turn with a draw of sd s, never under .15, never after the catch: worked by 41 points
Z=np.linspace(-2.5,2.5,41); ZW=np.exp(-Z*Z/2); ZW/=ZW.sum()
def P(f,p,free):
    s1,s2,S=p[0],p[1],abs(p[2])+1e-3; k=p[3] if free else 0.; b=f.b.iloc[0]
    turn=np.clip(AT[b]+S*Z[None,:],.15,np.maximum(f.tc.values,.15)[:,None]); back=turn+BK[b]+k*(f.tc.values-1.2)[:,None]
    m=np.maximum(back+s1-f.attrs['th'],back+s2-f.own.values[:,None]); return np.clip((PH1(m/.127)*ZW).sum(1),1e-6,1-1e-6)
PH1=lambda x:1/(1+np.exp(-np.clip(1.7*x,-40,40)))
def nll(p,fs,free): return -sum((np.log(q)*f.y+np.log(1-q)*(1-f.y)).sum() for f in fs for q in [P(f,p,free)])
def nm(fun,x):
    n=len(x); S=[np.array(x)]+[np.array(x)+(.25*np.eye(n)[i]) for i in range(n)]; F=[fun(s) for s in S]
    for _ in range(220):
        i=np.argsort(F); S=[S[j] for j in i]; F=[F[j] for j in i]; c=np.mean(S[:-1],0)
        if F[-1]-F[0]<1e-4: break
        r=2*c-S[-1]; fr=fun(r)
        if fr<F[0]: e=3*c-2*S[-1]; fe=fun(e); S[-1],F[-1]=(e,fe) if fe<fr else (r,fr)
        elif fr<F[-2]: S[-1],F[-1]=r,fr
        else:
            q=(c+S[-1])/2; fq=fun(q)
            if fq<F[-1]: S[-1],F[-1]=q,fq
            else: S=[S[0]]+[(S[0]+s)/2 for s in S[1:]]; F=[F[0]]+[fun(s) for s in S[1:]]
    return S[0],F[0]
def fit(fs,free=False):
    g=lambda p:nll(p,fs,free); x,f=nm(g,[0.,0.,.3]+([0.] if free else [])); n=len(x); h=.03; H=np.zeros((n,n)); E=np.eye(n)*h
    for i in range(n):
        for j in range(n): H[i,j]=(g(x+E[i]+E[j])-g(x+E[i]-E[j])-g(x-E[i]+E[j])+g(x-E[i]-E[j]))/4/h/h
    try: s=np.sqrt(np.maximum(np.diag(np.linalg.inv(H)),0))
    except Exception: s=np.full(n,np.nan)
    return x,s,f
def show(n,fs,free=False):
    x,s,f=fit(fs,free); print('  %-46s n %5d out %3d | thrown %+.2f (%.2f) | own foot %+.2f (%.2f) | spread %.2f (%.2f)%s | -log %.1f'%(n,sum(map(len,fs)),sum(f.y.sum() for f in fs),x[0],s[0],x[1],s[1],abs(x[2]),s[2],' | follows the flight %+.2f (%.2f)'%(x[3],s[3]) if free else '',f)); return x,s
def ours(b,blur=0,r=None):
    q=oi[(oi.b==b)&(oi.froze==1)]; fd=q.fd.values; tc=q.tc.values
    if blur: fd=np.hypot(q.fd.values+r.normal(0,blur,len(q)),r.normal(0,blur,len(q))); tc=tc+r.normal(0,.08,len(q))
    return frame(b,q.who.values,tc,fd,q.out.values)
def mlb(b,z,conv=0):
    q=a[(~a.of)&a['on%d'%b]&~a.go&(a.launch_angle<25)&a.who.isin(W)&a.air.notna()]; q=q[q.z==z] if z else q; x,y=(q.x,q.yy) if not conv else (2.375*(q.hc_x-126),2.375*(205-q.hc_y))
    return frame(b,q.who.values,q.air.values,np.hypot(x-BX[b][0],y-BX[b][1]),q['d%d'%b].values*1)
if __name__=='__main__':
    print('control: ours, 10 to 25 degrees, not stealing. Truth: shifts 0, spread .30')
    r=np.random.default_rng(3); ok=True
    for b in (1,2,3): show('off %d, exact places'%b,[ours(b)])
    x,s=show('all three bases, exact',[ours(b) for b in (1,2,3)]); y,t=show('all three, places blurred 6 ft, times .08 s',[ours(b,6,r) for b in (1,2,3)]); show('all three, exact, may follow the flight',[ours(b) for b in (1,2,3)],True)
    for u,v in ((x,s),(y,t)): ok&=all(abs(u[i])<=.1 and abs(u[i])<=2*v[i] for i in (0,1))
    print('CONTROL', 'passes' if ok else 'FAILS','(shifts within .1 s and 2 errors, thrown and own foot)')
    import sys
    if ok:
        print('MLB, not marked as going')
        for b in (1,2,3):
            for z in ('<10','10-25',None): show('off %d %s'%(b,z or 'both'),[mlb(b,z)])
            show('off %d both, may follow the flight'%b,[mlb(b,None)],True); show('off %d both, the other way of placing the mark'%b,[mlb(b,None,1)])
        for y in (2024,2025,2026):
            K=a; a=K[K.y==y]; show('off 1, %d'%y,[mlb(1,None)]); show('off 2, %d'%y,[mlb(2,None)]); a=K
