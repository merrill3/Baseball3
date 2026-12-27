# 7b2b: the rule told on the game's own balls (rec7.js's rows), before it is built.   from game import *
from paper import *; sys.path.insert(0,HERE+'/../r24-07b2a'); from lib7 import OC
def rows(*F,n=60000):
    d=pd.concat([pd.DataFrame(np.fromfile(f,'f4').reshape(-1,20).astype('f8'),columns=OC) for f in F],ignore_index=True); return d.sample(n,random_state=1).reset_index(drop=True) if n and n<len(d) else d
VT=dict(zip(range(8),VAA))
def geo(d,x=None,seed=0):   # the collision at each ball's own place off center; launch and speed as they'd be read
    x=d.x.values if x is None else x; t=d.t.values.astype(int); vb=.915*d.release_speed.values; va=d.bat_speed.values; dn=-(VAA[t]+(d.z.values-2.4)*.9)*R0; up=d.aa.values*R0; ln=np.arctan2(vb*np.sin(dn)+va*np.sin(up),vb*np.cos(dn)+va*np.cos(up)); la,ev=collide(ln+np.arcsin(np.clip(x/2.7,-.9995,.9995)),vb,va,dn,up,SP*VZ[t]); _,e0=collide(ln,vb,va,dn,up,SP*VZ[t])
    off=np.minimum(.95,OFF*np.maximum(0,1-ev/e0)**LOSE); lo=np.where(x<0,1-np.minimum(MOST,OV*np.abs(np.minimum(x,0))**POW),1.); e=TOP*(Q0*d.release_speed.values*.9+(1+Q0)*va)*(1-off)*lo*.93; back=np.abs(la)>=90; f=np.where(la>90,180-la,np.where(la<-90,-180-la,la)); lost=np.clip(1-e/(1.23*va+.2116*d.release_speed.values),0,.7)
    I=np.where(back,0.,inside(-.8+.885*d.ad.values,d.ins.values,np.clip(la-d.aa.values,-70,70),np.clip(la,-89,89),d.R.values==0,lost)); C=np.where(back,0.,I+(1-I)*CA(la)); r=np.random.default_rng(seed); tau=np.clip(33.2-7*(d.z.values-2.25),15,45)*R0; g=np.degrees(np.arcsin(np.clip(np.sin(la*R0)*np.cos(tau+15*R0*r.normal(size=len(d))),-1,1))); return dict(x=x,la=f,ev=ev,e=e,back=back,C=C,g=g,line=ln/R0/10)
def keep_(G,c=(1.4315,3.908,0.),ONEc=None):
    x=np.abs(G['x']+.0317); return np.where(G['back'],0.,1/(1+(x/(c[0]*np.exp(c[2]*G['line'])))**c[1]))
def told(d,c,x=None): G=geo(d,x); k=keep_(G,c); n=len(d)/100; H=lambda l,w:np.histogram(l,E,weights=w)[0]/n; F=k*G['C']; return H(G['la'],F),H(G['la'],k*(1-G['C']))+H(G['g'],1-k),k,G
def M26(y=(2024,2025)): d=pd.read_pickle("/root/w/m.pkl"); d=d[d.y.isin(y)&(~d.fair|d.la.notna())]; return ref(d)   # every ball touched, with the bat read or not
def line5(a,b): L=[(0,4),(4,7),(7,9),(9,10)]; g=lambda v:[v[:4].sum()+v[4]*.5,v[4]*.5+v[5:7].sum(),v[7:9].sum()+v[9]*.5,v[9]*.5+v[10:12].sum(),v[12:].sum()]; return 'fair below -25, -25..0, 0..25, 25..50, 50 up: %s | fouls %s (all %.1f)'%(' '.join('%.1f'%z for z in g(a)),' '.join('%.1f'%z for z in g(b)),b.sum())
