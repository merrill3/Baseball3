# 7b2c, part 1.4: the pick, fitted on one seed's fair balls and told on the other's. Each ball that was fair in the game counts by how much likelier or less likely the new speed makes that.   python3 final.py NAME ..
from ladder import *; ladder_=1
VALS=np.array([0,.88,1.25,1.58,2.03]); VB=np.array([0,60,70,75,80,85,90,95,98,101,104,107,125.]); KB=np.array([-91,-40,-20,-10,-5,0,5,10,15,20,25,30,35,40,50,91.])
class Seed:
    def __init__(s,f):
        a=ours(f); s.n=len(a); s.d=a[(a.r==2)].reset_index(drop=True); s.w0=np.maximum(play(s.d,noise=0).w.values,.02); i,j=np.digitize(s.d.la,KB)-1,np.clip(np.digitize(s.d.ev,VB)-1,0,11); s.V=np.zeros((15,12)); c=np.zeros((15,12)); np.add.at(s.V,(i,j),VALS[s.d.hit.astype(int)]); np.add.at(c,(i,j),1); s.V/=np.maximum(c,1); s.tab=table(s.d)
    def tell(s,**k):
        p=play(s.d,**k); p['w']=np.minimum(p.w.values/s.w0,4); g=get(p); g['fair']=p.w.sum()/s.n; w=p.w.values; g['hr']=homers(s.tab,p.la.values,p.ev.values,w); g['v']=1000*(w*s.V[np.digitize(p.la,KB)-1,np.clip(np.digitize(p.ev,VB)-1,0,11)]).sum()/w.sum(); g['played']=None; g['mph']=(w*p.ev).sum()/w.sum(); g['pu']=100*w[p.la>=50].sum()/w.sum(); return g
    def real(s): f=s.d; w=np.ones(len(f)); p=pd.DataFrame(dict(la=f.la,ev=f.ev,aa=f.aa,w=w,bat_speed=f.bat_speed,release_speed=f.release_speed)); g=get(p); g['fair']=len(f)/s.n; g['hr']=100*(f.hit==4).mean(); g['v']=1000*VALS[f.hit.astype(int)].mean(); g['mph']=f.ev.mean(); return g
def two(a,b):   # both seeds as one
    g={}; w=(a['fair'],b['fair']); m=lambda x,y:(np.asarray(x)*w[0]+np.asarray(y)*w[1])/sum(w)
    for k in a:
        if k=='R': g[k]=[(m(x[0],y[0]),m(x[1],y[1])) for x,y in zip(a[k],b[k])]
        elif k in('fair',): g[k]=(a[k]+b[k])/2
        elif a[k] is None: g[k]=None
        else: g[k]=m(a[k],b[k])
    return g
def line(n,g,M,N): say(n,g,M,N); print('          mean %.1f mph, value a fair ball %.0f'%(g['mph'],g['v']),flush=True)
if __name__=='__main__':
    A,B2=Seed('/root/w/rec/e-201.f32'),Seed('/root/w/rec/e-202.f32'); M,N,W3=ref((2024,2025)),ref((2026,)),ref((2024,2025,2026)); print('told on 202, fitted on 201; "2026" is all three years here'); line('played e',B2.real(),M,W3); line('replayed e',B2.tell(),M,W3); F0=A.tell()['fair']; out={}
    BOTH=os.environ.get('BOTH'); EW=1.2; mm=mlb(); MPH=mm.ev[mm.fair&mm.la.notna()].mean(); tellit=(lambda **k:two(A.tell(**k),B2.tell(**k))) if BOTH else A.tell; F0=tellit()['fair']
    if BOTH: line('played e, both',two(A.real(),B2.real()),M,W3)
    for v in sys.argv[1:]:
        fx,fr=V[v]; fr=fr.split(); mk=lambda q:{**fx,**{k:X0[k][0]+X0[k][1]*z for k,z in zip(fr,q)}}
        def f(q):
            try: g=tellit(**mk(q)); r=resid(g,M,F0); r=np.r_[r,(g['E']-M['E'])*100*EW,(g['mph']-MPH)/.15]; return np.where(np.isfinite(r),r,50)
            except Exception: return np.full(101,50.)
        r=least_squares(f,np.zeros(len(fr)),jac=lambda q:np.array([(f(q+.25*e)-f(q-.25*e))/.5 for e in np.eye(len(fr))]).T,max_nfev=8); p={k:round(float(z),4) for k,z in mk(r.x).items()}; print(v,p,'loss %.1f'%(2*r.cost)); line(v+(' both' if BOTH else ''),tellit(**p) if BOTH else B2.tell(**p),M,W3); out[v]=p
    json.dump(out,open('/root/w/final-%s.json'%'_'.join(sys.argv[1:]),'w'))
