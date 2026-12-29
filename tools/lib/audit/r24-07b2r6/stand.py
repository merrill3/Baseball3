# 7b2r6b part 3: a stand-in for Savant's chance, its control on 2026, then ours by chance.   python3 -W ignore stand.py > out/stand.txt
from savant import *
def feat(d):
    a=np.radians(d.p); x,y=d.far*np.sin(a),d.far*np.cos(a); L=np.hypot(x-BS[3][0],y-BS[3][1]); b=np.column_stack([(L-215)/50,(d.far-255)/40,d.p/25,(d.v-27.5)/1.5,(d.arm_-88)/5,(d.la-12)/10,(d.ev-88)/12]).astype(float); b=np.clip(b,-3,3); n=b.shape[1]
    q=[np.ones(len(b))]+[b[:,i] for i in range(n)]+[b[:,i]*b[:,k] for i in range(n) for k in range(i,n)]+[b[:,i]**3 for i in range(n)]+[b[:,2]**2*b[:,1],b[:,2]*b[:,1]**2,b[:,5]**2*b[:,1],b[:,5]*b[:,1]**2]; q=np.column_stack(q); t=(d.outs==2).values*1.; g=((d.outs<2)&(d.la>=9.5)).values*1.; return np.hstack([q,q*t[:,None],q[:,:8]*g[:,None]])
def fit(d): 
    X=feat(d); y=np.clip(d.pp.values,.01,.99); w=np.zeros(X.shape[1]); m=np.log(y/(1-y)); w=np.linalg.lstsq(X.T@X+np.eye(X.shape[1])*2,X.T@m,rcond=None)[0]
    for _ in range(25): p=1/(1+np.exp(-np.clip(X@w,-30,30))); s=np.maximum(p*(1-p),1e-4); w=w+np.linalg.solve((X*s[:,None]).T@X+np.eye(X.shape[1])*2,X.T@(y-p)-2*w)
    return w
say=lambda d,w:1/(1+np.exp(-np.clip(feat(d)@w,-30,30)))
P=((7,'left'),(8,'center'),(9,'right')); ab=lambda d:(d.la>=9.5)&(d.outs<2); B=[(-1,.05),(.05,.15),(.15,.3),(.3,.5),(.5,2)]
def low(d,c): t=d[d.tried==1]; z=t[t[c]<.3]; return 100*len(z)/len(t),100*er(len(z)/len(t),len(t)),100*z.out.mean(),100*er(z.out.mean(),len(z)),len(t)
if __name__=='__main__':
    j,q,E=joined(); j=j[(j.kind=='s13')&j.v.notna()&j.armf.notna()].copy(); j['arm_']=j.armf; n0=len(j); j=j[np.isfinite(j[['far','p','v','arm_','la','ev','outs','pp']].astype(float)).all(axis=1)]; print('plays without every number, dropped: %d of %d'%(n0-len(j),n0)); w=fit(j[j.y<2026]); h=j[j.y==2026].copy(); h['s_']=say(h,w); ok=True
    r=np.corrcoef(h.s_,h.pp)[0,1]; print('CONTROL, fitted on 2024-25, read on 2026: correlation %.3f; typical miss %.3f'%(r,(h.s_-h.pp).std())); ok&=r>=.93
    for n,k in (('all',lambda d:d.outs>=0),('air, under two out',ab)):
        for p,l in P:
            x=h[k(h)&(h.pos==p)]; a,b=low(x,'s_'),low(x,'pp'); ok&=abs(x.s_.mean()-x.pp.mean())<=.02
            if p==7: ok&=abs(a[0]-b[0])<=2*b[1] and abs(a[2]-b[2])<=2*max(b[3],1)
            print('  %-20s %-7s mean %.3f, Savant %.3f | tries at under .3: %.0f of 100, Savant %.0f (%.0f); outs there %.1f, Savant %.1f (%.1f)'%(n,l,x.s_.mean(),x.pp.mean(),a[0],b[0],b[1],a[2],b[2],b[3]))
    print('CONTROL '+('PASSES' if ok else 'FAILS'))
    if not ok: sys.exit()
    w=fit(j); j['s_']=say(j,w); o=O[O.kind=='s13'].copy(); o['arm_']=o.arm; o['s_']=say(o,w)
    for n,k in (('air, under two out',ab),('all',lambda d:d.outs>=0)):
        print('== '+n+': by the stand-in chance (under .05, .15, .3, .5, over): share of plays, tries of 100, outs of 100 tries [outs]')
        for p,l in P:
            for nm,d in [(str(y),j[j.y==y]) for y in (2024,2025,2026)]+[('MLB',j),('ours',o)]:
                x=d[k(d)&(d.pos==p)]; a=low(x,'s_'); print('  %-7s %-5s '%(l,nm)+' | '.join('%4.0f %5.1f %5.1f [%d]'%(100*len(z)/len(x),100*z.tried.mean() if len(z) else 0,100*z.out.sum()/max(1,z.tried.sum()),z.out.sum()) for z in [x[(x.s_>=u)&(x.s_<v)] for u,v in B])+' || tries at under .3: %.0f (%.0f) of 100, outs there %.1f (%.1f); the rest %.1f'%(a[0],a[1],a[2],a[3],100*x[(x.tried==1)&(x.s_>=.3)].out.mean()))
