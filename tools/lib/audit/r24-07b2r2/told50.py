# 7b2r2 (550), Part 1.3: told numbers for the rows A, G and H touch, from the base's own seasons, before any season is played with them: each decision's seconds to spare, moved by the new start (his last decision only; what the defense then does isn't replayed).   python3 -W ignore told50.py DIR "SEEDS" ARM
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from cases50 import *; from math import erf
Phi=np.vectorize(lambda z:.5*(1+erf(z/2**.5))); ACC=20.
def runT(d,v,v0): v0=np.minimum(v0,v); q=(v*v-v0*v0)/(2*ACC); return np.where(d<=q,(np.sqrt(v0*v0+2*ACC*np.maximum(d,0))-v0)/ACC,(v-v0)/ACC+(d-q)/v)
def runD(t,v): return np.where(t<v/ACC,ACC*t*t/2,v*t-v*v/(2*ACC))
D=sys.argv[1]; S=[int(s) for s in sys.argv[2].split()]; a=sys.argv[3]; d=ours(a,S,D).merge(lead(a,S,D)[['seed','play','frm','balls','strikes','extra']],on=['seed','play','frm'],how='left'); J=.14
f=d[(d.kind=='f3h')]; h=f.la>50
for n,add in (('as our throw is',0),("were our throw home .37 s slower (549's mend E, not ours)",.37)): p=Phi((f.est+add-f.dare)/J); s=1/(1+np.exp(-(f.true+add)/.07)); print('G, %s: over 50 degrees he goes on %.0f and scores on %.0f of 100; 50 and under goes %.0f; all scores %.0f'%(n,100*p[h].mean(),100*(p*s)[h].mean(),100*p[~h].mean(),100*(p*s).mean()))
h=d[d.kind.isin(['s13','s2h','d1h'])].copy(); n=np.where(h.frm==1,np.where(h.kind=='s13',2,3),2)*90.; own=h.sk.isin([1,2,5]); at={1:(13.5,.88,2.5),2:(17.2,.93,2.3)}
A=np.array([at[int(b)][0]+at[int(b)][1]*e+at[int(b)][2] for b,e in zip(h.frm,h.extra)]); s1=np.where(own,A,np.where(h.sk==4,A,h.s0)); old=runT(n-h.s0,h.speed,h.v0); new=runT(n-s1,h.speed,h.v0); h['est1']=h.est-(new-old)
lead0=12+3+h.extra; g=runD(np.full(len(h),1.05+.4-.12),h.speed); full=runT(n-np.minimum(80,lead0+g),h.speed,h.speed); h['est2']=h.est+(h.t0+old)-full
for k in ('s13','s2h','d1h'):
    q=h[h.kind==k]; w=lambda c,x:100*Phi((x[c]-x.dare)/J*1e3 if 0 else (x[c]-x.dare)/.02).mean(); print(k,'he goes, of 100: as it is %.0f, with A %.0f; two out: %.0f, %.0f; two out and off with the pitch %.0f'%(w('est',q),w('est1',q),w('est',q[q.outs==2]),w('est1',q[q.outs==2]),w('est2',q[(q.outs==2)&(q.occ.astype(int)&1==1)])))
