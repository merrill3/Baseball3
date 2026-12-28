# 7b2r4 (561): one clock for every kind of running play on MLB's own balls. Everything a throw or a runner costs is a number in P, so a candidate is one change and moves every play it touches.   from clock import *
#   K: prep61.py's rows (what MLB's runner did). plays(): K beside our outfield's pick-up on that ball, a row a toss (w: the tosses of a play sum to 1). spare(q,P): seconds to spare, + the runner is there first.
import pandas as pd,numpy as np,os
KIND=('b2','b3','s13','s2h','d1h','f3h','f2t','f12'); NAME=dict(b2='the batter, second',b3='the batter, third',s13='first to third, a single',s2h='second to home, a single',d1h='first to home, a double',f3h='third to home, a fly',f2t='second to third, a fly',f12='first to second, a fly')
FR=dict(b2=0,b3=0,s13=1,s2h=2,d1h=1,f3h=3,f2t=2,f12=1); TO=dict(b2=2,b3=3,s13=3,s2h=4,d1h=4,f3h=4,f2t=3,f12=2); BS={2:(0,127.28),3:(-63.64,63.64),4:(0,0)}; XF={7:.95,8:.90,9:.95}
CC='i draw who t x yy sx sy wall landt landr airm pc pass c2 c3 c4 stop hr charged vball ddir air z'.split()
SPOT={0:{'L':{8:(322.7,-1.67),7:(291.5,-28.39),9:(300.9,26.27)},'R':{8:(323,1.51),7:(302.5,-26.2),9:(291.3,27.93)}},1:{'L':{8:(323,-1.57),7:(292.2,-28.36),9:(300.6,26.4)},'R':{8:(323.2,1.47),7:(302.6,-26.25),9:(291.4,28.05)}},2:{'L':{8:(320.4,-1.62),7:(289.9,-28.18),9:(298.9,26.28)},'R':{8:(320.6,1.43),7:(300.1,-26.19),9:(289.8,27.89)}}}
def toss(n): h=pd.read_pickle('/root/w9/hits.pkl'); o=pd.DataFrame(np.fromfile('/root/w9/t/%s.f32'%n,'f4').reshape(-1,24).astype('f8'),columns=CC); o=o[o.who>=0].copy(); o['ab']=h.ab.values[o.i.astype(int).values]; return o.drop(columns=['i','z','hr'])
def plays(n='fin0',kinds=KIND):
    K=pd.read_pickle('/root/w9/k.pkl'); K=K[K.kind.isin(kinds)].reset_index(drop=True); K['id']=np.arange(len(K)); hit=K.kind.isin(['b2','b3','s13','s2h','d1h']); H=K[hit].merge(toss(n),on='ab'); H=H[H.pc<.98].copy(); H['w']=1-H.pc; H['w']/=H.groupby('id').w.transform('sum')
    F=K[~hit].copy(); a=np.radians(F.p); F['x']=F.far*np.sin(a); F['yy']=F.far*np.cos(a); F['t']=0.; F['who']=F.pos; F['w']=1.; F['draw']=0; F['charged']=0.; g=np.where(F.occ==0,0,np.where(F.occ==1,1,2)); s=[SPOT[i]['L' if l else 'R'][int(p)] for i,l,p in zip(g,F.L,F.pos)]; r=np.array([z[0] for z in s]); b=np.radians([z[1] for z in s]); F['sx']=r*np.sin(b); F['sy']=r*np.cos(b)
    q=pd.concat([H,F],ignore_index=True); q['two']=(q.outs==2)*1; q['to']=q.kind.map(TO); q['frm']=q.kind.map(FR); bx=q.to.map(lambda b:BS[b][0]).values; by=q.to.map(lambda b:BS[b][1]).values; hx,hy=bx-q.x,by-q.yy; q['D']=np.hypot(hx,hy); gx,gy=q.x-q.sx,q.yy-q.sy; q['ang']=np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*q.D),-1,1))); q['ranft']=np.hypot(gx,gy); q['dirr']=np.degrees(np.arctan2(q.x,q.yy)); q['fly']=q.kind.str[0].eq('f')*1
    return q
# ours as it stands in fin0 with the game's own numbers
P0=dict(rel=0.,rel3=0.,relh=0.,one=False,  # seconds more on every outfielder's throw; more to third; one: third and home on a double on the turn's clock too (else gather .5, less .3 for coming in)
  ramp=(30.,120.,.5), turnto=(2,3,4), eff=.55, tag={2:.12,3:.12,4:.12}, turn=.12, accel=20., tau=0., read=.2, lead=(0.,16.,19.5), v0=5., tagoff=.1, dropread=.2, half=40.5, halfv=.4, airread=.4, box=.525, flyarm=1.)
def ours(d,V,v0,a): q=(V*V-v0*v0)/(2*a); return np.where(d<=q,(np.sqrt(v0*v0+2*a*np.maximum(d,0))-v0)/a,(V-v0)/a+(d-q)/V)
def expo(d,V,v0,tau):
    t=d/V+tau*.8
    for _ in range(12): e=np.exp(-t/tau); t=t-(V*t-tau*(V-v0)*(1-e)-d)/np.maximum(1e-6,V-(V-v0)*e)
    return t
def runT(d,V,v0,P): v0=np.minimum(v0,V); return expo(d,V,v0,P['tau']) if P['tau'] else ours(d,V,v0,P['accel'])
def thrown(D,arm,eff=1.): u=np.clip((D-100)/200,0,1); return .05+D/(arm*1.46667*(.9-.22*u)*(1-(1-eff)*np.maximum(0,1-D/300)))
def ball(q,P,arm=None):   # seconds from the bat (from the catch on a fly) till the runner is tagged
    k=q.kind.values; xf=q.who.map(XF).values; lo,hi,mx=P['ramp']; tn=mx*np.clip((q.ang.values-lo)/(hi-lo),0,1); fly=q.fly.values==1; old=np.isin(k,['b3','d1h'])&(not P['one']); noturn=np.isin(k,['f2t','f12'])&(not P['one'])&(not P.get('turn3'))
    rel=np.where(old,.5-.3*q.charged.values,np.where(noturn,0,tn))+P['rel']+np.where(q.to.values==3,P['rel3'],0)+np.where(q.to.values==4,P['relh'],0)
    a=q.arm.values if arm is None else arm; tag=np.array([P['tag'][b] for b in q.to.values]); return q.t.values+xf+rel+thrown(q.D.values,a*(P['flyarm'] if P['flyarm']!=1 else 1),np.where(fly,1.,P['eff']))+tag
def start(q,P):   # when he goes, where from, how fast then (the game's own rule; airm: the best outfielder's seconds to spare on a catch, without the runner's error)
    k=q.kind.values; n=len(q); t=np.full(n,P['read']); s=np.array([P['lead'][f] if f<3 else 0. for f in q.frm.values]); v=np.full(n,P['v0']); two=q.two.values==1; air=(q.air.fillna(0).values==1)&~two; am=np.minimum(q.airm.fillna(-9).values,0.)
    clear=air&(am< -.4); half=air&~clear; hold=(q.frm.values==2)&(q.kind.values=='s2h')&~two&~air&((q.occ.values&1)==0)&(q.dirr.values<5)
    t=np.where(clear,P['airread'],t); v=np.where(clear,0,v); t=np.where(half,q.landt.fillna(0).values+P['dropread'],t); s=np.where(half,np.maximum(s,P['half']),s); v=np.where(half,q.v.values*P['halfv'],v); t=np.where(hold,np.maximum(P['read'],q['pass'].fillna(0).values+P['read']),t); v=np.where(hold,0,v)
    full=(q.full.values==1)&np.isin(k,['s13','d1h','s2h'])&((q.frm.values==1)|((q.occ.values&1)==1)); t=np.where(full,0,t); s=np.where(full,45.,s); v=np.where(full,q.v.values,v)
    fly=q.fly.values==1; t=np.where(fly,P['tagoff'],t); s=np.where(fly,0,s); v=np.where(fly,0,v); bat=q.frm.values==0; t=np.where(bat,P['box']-.0345*(q.v.values-27.5)-.12*q.L.values,t); s=np.where(bat,0,s); v=np.where(bat,0,v); return t,s,v,np.where(bat,0,np.where(two&~fly,1,np.where(clear,2,np.where(half,3,np.where(hold,4,np.where(fly,6,5))))))
def run(q,P):
    t,s,v,_=start(q,P); n=(q.to-q.frm).values; tn=np.maximum(0,n-1)*P['turn'] ; r=runT(90.*n-s,q.v.values,v,P)
    if P['tau'] and P.get('boxfix',True): r=np.where(q.frm.values==0,r-(P['tau']-q.v.values/40.),r)   # the batter's time to first is Savant's already: the new shape costs him nothing
    return t+r+tn
def spare(q,P=P0,arm=None): return ball(q,P,arm)-run(q,P)
def pc(x,w=None,p=(10,25,50,75,90),f='%.2f'):
    x=np.asarray(x,float); w=np.ones(len(x)) if w is None else np.asarray(w,float); o=np.argsort(x); c=(np.cumsum(w[o])-w[o]/2)/w.sum(); return ' '.join(f%z for z in np.interp(np.array(p)/100,c,x[o]))
from math import erf
XX=np.linspace(-8,8,4001); PH=np.array([.5*(1+erf(x/2**.5)) for x in XX]); F=lambda x:np.interp(x,XX,PH)
def nm(f,x0,n=900,step=.3,tol=1e-4):   # Nelder and Mead
    k=len(x0); S=[np.array(x0,float)]+[np.array(x0,float)+np.eye(k)[i]*step for i in range(k)]; V=[f(x) for x in S]
    for _ in range(n):
        o=np.argsort(V); S=[S[i] for i in o]; V=[V[i] for i in o]
        if V[-1]-V[0]<tol: break
        c=np.mean(S[:-1],0); r=c+(c-S[-1]); fr=f(r)
        if fr<V[0]: e=c+2*(c-S[-1]); fe=f(e); S[-1],V[-1]=(e,fe) if fe<fr else (r,fr)
        elif fr<V[-2]: S[-1],V[-1]=r,fr
        else:
            q=c+.5*(S[-1]-c); fq=f(q)
            if fq<V[-1]: S[-1],V[-1]=q,fq
            else: S=[S[0]]+[S[0]+.5*(s-S[0]) for s in S[1:]]; V=[V[0]]+[f(s) for s in S[1:]]
    i=int(np.argmin(V)); return S[i],V[i]
def same_event(q,P=P0,say=False):
    # The hit was a single, double or triple in MLB: of our tosses of that ball, those where the batter would have got as far count for more (else ours has a double's ball back as soon as a single's). His own goes-or-not is read off the plays with nobody on, at the same clock.
    h=q.fly==0; b=q[h].copy(); b['v']=b.vb; b['frm']=0; k=b.kind.copy(); m={}
    for t,n in ((2,'b2'),(3,'b3')):
        c=b.copy(); c['to']=t; c['kind']=n; hx,hy=BS[t][0]-c.x,BS[t][1]-c.yy; c['D']=np.hypot(hx,hy); gx,gy=c.x-c.sx,c.yy-c.sy; c['ang']=np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*c.D),-1,1))); m[t]=spare(c,P)
    b['m2'],b['m3']=m[2],m[3]; r={}
    for n,c in (('b2','m2'),('b3','m3')):
        x=b[k==n]; g=x.id.values; w=x.w.values
        if n=='b3': w=w*F((x.m2.values-r['b2'][0])/r['b2'][1])   # he had second already
        u,inv=np.unique(g,return_inverse=True); W=np.bincount(inv,w); y=x.groupby('id').took.first().reindex(u).values; mm=x[c].values
        def nll(p):
            if not .02<p[1]<3: return 1e9
            z=np.bincount(inv,w*F((mm-p[0])/p[1]))/np.maximum(W,1e-9); z=np.clip(z,1e-5,1-1e-5); return -(y*np.log(z)+(1-y)*np.log(1-z)).sum()
        r[n],l=nm(nll,[0.,.4])
    if say: print('the batter goes half the time at %+.2f s to second (width %.2f), %+.2f to third (%.2f) on our clock'%(*r['b2'],*r['b3']))
    a,c=F((b.m2-r['b2'][0])/r['b2'][1]),F((b.m3-r['b3'][0])/r['b3'][1]); f=np.where(k.isin(['s13','s2h']),1-a,np.where(k=='d1h',a*(1-c),np.where(k=='b3',a,1.))); q=q.copy(); w=q.w.values.copy(); w[h.values]*=f+1e-6; q['w']=w/pd.Series(w).groupby(q.id.values).transform('sum').values; q['m2']=np.nan; q.loc[h,'m2']=b.m2.values; return q,r
