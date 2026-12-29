# 7b2f9 (651), part 2: the error of each record inside tight cells, from three readings of one ball: tracked T, written W, the bat Z. var t = var T - cov(T,W)cov(T,Z)/cov(W,Z): asks no scale of W or Z, only that their errors are apart.   python3 -I -W ignore three.py [CONTROL]
import sys,pandas as pd,numpy as np
j=pd.read_pickle('/root/w/jb.pkl'); j['thru']=(j.hit==1)&(j.pos_>=7); q=j[(j.pos<7)&(j.launch_angle<10)&(j.launch_angle>-20)&(j.mph>=75)&~j.bunt&j.wp.notna()&((j.wp-j.tp).abs()<=25)&((j.hit==0)|j.thru)&j.attack_direction.notna()&j.plate_x.notna()&j.release_speed.notna()].copy(); N={3:'1B',4:'2B',5:'3B',6:'SS'}
q['rad']=np.hypot(q.tx,q.ty); r=np.random.default_rng(7); dg=lambda x,y:np.degrees(np.arctan2(x,y)); GX=lambda v:np.floor(np.asarray(v)/15+.5)*15; GY=lambda v:np.floor((np.asarray(v)-.5)/15+.5)*15+.5
def cov(z): la,ev,px=z.launch_angle/10,(z.mph-90)/10,z.plate_x; return np.c_[np.ones(len(z)),la,la**2,ev,ev**2,la*ev,px,px**2,z.plate_z,z.release_speed/10,px*la]
def tri(S): vt=S[0,0]-S[0,1]*S[0,2]/S[1,2]; vw=S[1,1]-S[0,1]*S[1,2]/S[0,2]; return np.r_[vt,vw,S[0,0]-vt,S[0,0]+S[1,1]-2*S[0,1]]
def read(z,T='tp',W='wp',B=60):   # variances with errors by games drawn again; left over after what launch, speed and the pitch say
    X=cov(z); Y=z[[T,W,'attack_direction']].values.astype(float); E=Y-X@np.linalg.lstsq(X,Y,rcond=None)[0]; f=len(z)/(len(z)-X.shape[1]); g=pd.factorize(z.game_pk)[0]; n=np.bincount(g); M=np.stack([np.bincount(g,E[:,a]*E[:,b]) for a in range(3) for b in range(3)],1); v=tri(M.sum(0).reshape(3,3)/n.sum()*f); O=[]
    for _ in range(B): i=r.integers(0,len(n),len(n)); O.append(tri(M[i].sum(0).reshape(3,3)/n[i].sum()*f))
    return v,np.std(O,0)
rt=lambda v:np.sign(v)*abs(v)**.5
def pool(cells,**k):   # cells' variances weighed by balls
    V=[(len(z),*read(z,**k)) for z in cells if len(z)>=250]; n=np.array([v[0] for v in V],float)
    if not len(n): return None
    w=n/n.sum(); v=sum(a*x[1] for a,x in zip(w,V)); e=sum((a*x[2])**2 for a,x in zip(w,V))**.5; return n.sum(),v,e
def box(z): return dg(z.tx+r.uniform(-7.5,7.5,len(z)),z.ty+r.uniform(-7.5,7.5,len(z)))
def square(z): x=z.tx+r.uniform(-7.5,7.5,len(z)); y=z.ty+r.uniform(-7.5,7.5,len(z)); return (dg(x,y)-z.tp).std()   # the square's own part, on these very points
def cells(z): z=z.assign(b=pd.cut(z.mph,[75,85,95,130],right=False,labels=False)); return [g for _,g in z.groupby(['pos','stand','b'])]
def line(n,z,**k):
    o=pool(cells(z),**k)
    if o is None: print('  %-26s n %5d too few'%(n,len(z))); return
    m,v,e=o; s=square(z); print('  %-26s n %6d | written-tracked sd %.2f | tracked error %.2f (%.2f), the square alone %.2f, over it %.2f | written error %.2f (%.2f) | true spread in a cell %.2f | met at %.0f ft'%(n,m,rt(v[3]),rt(v[0]),e[0]/2/max(.3,abs(v[0])**.5),s,rt(v[0]-s*s),rt(v[1]),e[1]/2/abs(v[1])**.5,rt(v[2]),z.rad.mean()))
if 'CONTROL' in sys.argv:
    def world(z,plant,sw,bias=0.):   # truth: the square's point spread over it; tracked: that truth with a planted error, on its square again; written: scaled about the man's usual spot, own error; the bat: the same strength as the real one's
        z=z.copy(); x=z.tx+r.uniform(-7.5,7.5,len(z)); y=z.ty+r.uniform(-7.5,7.5,len(z)); th=dg(x,y); R=np.hypot(x,y); t=np.radians(th+r.normal(0,plant,len(z)) if plant else th); z['tp']=dg(GX(R*np.sin(t)),GY(R*np.cos(t))); z['tt']=th; z['wp']=th*(1-bias)+r.normal(0,sw,len(z))
        for _,i in z.groupby(['pos','stand']).groups.items(): g=z.loc[i]; X=np.c_[cov(g),th[g.index]]; m=np.linalg.lstsq(X,g.attack_direction,rcond=None)[0]; e=(g.attack_direction-X@m).values; z.loc[i,'attack_direction']=X@m+r.permutation(e)
        return z
    for n,z in (('outs',q[q.hit==0]),('hits through',q[q.thru])):
        for pl,bi in ((0,0),(2.5,0),(0,.3),(2.5,.3)):
            w=world(z,pl,4.,bi); o=pool(cells(w)); e=np.sqrt(np.mean([(g.tp-g.tt).var() for g in cells(w)])); print('  control %-12s planted %.1f, written drawn in by %.0f of 100: tracked read %.2f (%.2f), true %.2f | written read %.2f, true 4.00'%(n,pl,100*bi,rt(o[1][0]),o[2][0]/2/abs(o[1][0])**.5,e,rt(o[1][1])*1.))
    sys.exit()
for n,z in (('OUTS',q[q.hit==0]),('HITS THROUGH',q[q.thru])):
    print(n); line('all',z); [line(str(y),z[z.y==y]) for y in (2024,2025,2026)]
    for p in (5,6,4,3):
        for s in 'RL': line('%s v %s'%(N[p],s),z[(z.pos==p)&(z.stand==s)])
    for a,b in ((60,100),(100,120),(120,140),(140,160),(160,200)): line('met at %d to %d ft'%(a,b),z[(z.rad>=a)&(z.rad<b)])
    for a,b in ((75,85),(85,95),(95,130)): line('%d to %d mph'%(a,b),z[(z.mph>=a)&(z.mph<b)])
