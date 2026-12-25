# Does a glancing ball turn too far in our collision? The collision with less push or grip at a glance, by arithmetic: launch of every ball hit, soft fouls' speed over the pitch's, and Savant's miss given back by MLB's fair balls.   SCR=../fo RULE=.. python3 glance.py FIT.json
from simjb import *; z=lambda x,f='%.0f':' '.join(f%v for v in x)
v=prep(C.rows().iloc[:40000]); p=dict(E0); p.update(json.load(open(sys.argv[1]))); R=json.load(open(os.environ['RULE'])); t=v['t']; solve(v,p,R,n=3)
dn=DN[t]-1.1*(v['z']-2.4); dep=v['dep']-p['d0']-np.array(p['dz'])[t]*np.clip(v['z']-2.4,-1.2,1.2); at=p['at']+p['per']*(dep-30)+p['hz']*(v['z']-2.55)+p['own']*v['own']+p['asd']*v['za']; b=pz(v,p); f0=closing(v['vb'],v['va'],dn,at)
def hit2(th,vb,va,g,a,spin,mu,soft):   # soft: the bounce back q falls by this share at a glance (1 - push along the line of centers / closing speed)
    g,a=np.radians(g),np.radians(a); c,s=np.cos(th),np.sin(th); bx,bz,ax,az=-vb*np.cos(g),-vb*np.sin(g),va*np.cos(a),va*np.sin(a); bn,bt=bx*c+bz*s,-bx*s+bz*c; an,at_=ax*c+az*s,-ax*s+az*c; w=np.maximum(an-bn,0); W=np.hypot(ax-bx,az-bz); q=.2242+p['ES']*(160-w)
    q=(1+q)*(1-soft*(1-w/W))-1; Jn=(1+q)*w; J=np.clip(2/7*(at_-bt-spin),-mu*Jn,mu*Jn); vn,vt=bn+Jn,bt+J; x,z=vn*c-vt*s,vn*s+vt*c; return np.degrees(np.arctan2(z,x)),np.hypot(x,z)
y=pd.read_pickle(S+'/m/sw.pkl'); y=y[y.whiff!=1]; f=y[(y.inplay!=1)&y.launch_angle.notna()&y.launch_speed.notna()]; r=(f.launch_speed/f.release_speed).values; el=f.launch_angle.values; Q=[0,.6,.7,.78,.86,.94,1.05,2]
bM=np.array([np.histogram(el,LE)[0]/len(y)])[0]; a_,b_,m_=pd.read_pickle(S+'/m/bands15e.pkl')
print('%-26s'%'launch from',' '.join('%5d'%x for x in LE[:-1])); print('%-26s'%'MLB, all hit (no launch %.1f)'%(100*m_),' '.join('%5.1f'%(100*x) for x in a_))
k=(el>=10)&(el<50); print('%-26s'%'MLB soft fouls 10-50',(1000*np.histogram(r[k],Q)[0]/len(y)).round(0))
for mu,so in((.3,0),(.15,0),(0,0),(.6,0),(.3,.3),(.3,.6),(0,.3)):
    L,e=hit2(np.arcsin(b/2.7)+f0,v['vb'],v['va'],dn,at,1.25*RIDE[t],mu,so); L=np.where((b<0)&(L>90),L-360,L); L=np.where((b>0)&(L<-90),L+360,L); E_=np.where(abs(L)>90,np.sign(L)*(180-np.minimum(180,abs(L))),L); g=abs(L)>=90; rr=e/(v['vb']/.915)*.92; k=(E_>=10)&(E_<50)
    print('grip %.2f, softer %.1f       '%(mu,so),' '.join('%5.1f'%(100*x) for x in np.histogram(np.clip(E_,-90,90),LE)[0]/len(b)),'| gone back %.1f | launch less bat at 1 1.5 2 2.3 2.5 in: %s | speed of a square ball %s | back at 10-50 by speed'%(100*g.mean(),z([np.median((L-at)[abs(b-u)<.07]) for u in(1,1.5,2,2.3,2.5)]),z([np.median(e[abs(b-u)<.07])/np.median(e[abs(b)<.1]) for u in(1,1.5,2,2.3,2.5)],'%.2f')),(1000*np.histogram(rr[k&g],Q)[0]/len(b)).round(0))
