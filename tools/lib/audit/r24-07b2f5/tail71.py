# 571, part 3f: the shift and spread fitted on the batter's second at the lines (spread71.py, 24-25), handed to the other runners on the same balls, none of whom was fitted. MLB > g4 as it is > with the same average seconds as a flat shift (.69, .44) > with the shift and spread.   python3 -W ignore tail71.py
from cand71 import *
S={('left',0):(1.3,.9),('right',0):(.6,1.1),('left',1):(.6,1.1),('right',1):(.6,1.1)}; AE={'b2':(.121,.17),'b3':(.73,.33),'s13':(.45,.33),'d1h2':(-.05,.17),'d1h1':(.16,.5),'d1h0':(.6,.5),'s2h':(-.05,.17)}
def r(z,ask,er,D,s):
    x=np.arange(-1500,1501)*.01; u=(x-0); g=1/(1+0*u); h,sf,ou=curves(0,.001,er,ask,0,.01); G=np.arange(1201)*.01-6; U=np.arange(-3,3.01,.1); W=np.exp(-U*U/2); W/=W.sum(); m=z.m.values; return 100*(z.w.values*sum(w*np.interp(m+D+s*v,G,sf+ou) for v,w in zip(U,W))).sum()/z.id.nunique()
q=pd.read_pickle('/root/w9/q71-base.pkl'); q=all61.same_event(q); q=q[0] if isinstance(q,tuple) else q; q=q[(q.full==0)&(q.la<20)&(q.p.abs()>=38)].copy(); q['m']=new(q)
for y,ys in Y:
    for l in (0,1):
        for k,o,n in (('b2',None,'batter to second'),('b3',None,'batter on to third'),('s13',2,'1st to 3rd, 2 out'),('d1h',2,'1st home, 2 out'),('d1h',1,'1 out'),('d1h',0,'0 out')):
            z=q[(q.kind==k)&q.y.isin(ys)&((q.la>=10)==bool(l))]; z=z[z.outs==o] if o is not None else z
            if z.id.nunique()<30: continue
            a,e=AE[k+(str(o) if k=='d1h' else '')]; f=(.69,.44)[l]; t=100*z.groupby('id').tried.first().mean(); N=z.id.nunique(); sp=0
            for s in ('left','right'): v=z[(z.p<0)==(s=='left')]; sp+=r(v,a,e,*S[s,l])*v.id.nunique()/N
            print('%-6s %-9s %-20s %5d: %.1f (%.1f) > %.1f > %.1f > %.1f'%(y,('under 10','10 to 20')[l],n,N,t,np.sqrt(t*(100-t)/N),r(z,a,e,0,.001),r(z,a,e,f,.001),sp))
