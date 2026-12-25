# A ball met by a tilted round bat in three dimensions (Gemini's five steps, rebuilt from its words; standard impulses with a bat that recoils). Everything in the right-handed batter's frame: x away, y to the pitcher, z up. (state.md 509d)
import numpy as np
R=1.45; ALPHA=.4; BASE=dict(q0=.21,L=38.,kh=.0055,kt=.0080,qmin=-.05,et=.20,ra=.045,rc=.20,mu=.5,rs=2.75)
def hit(vp,wp,vss,aa,ad,tilt,hba,s,d,**k):   # vp mph (n,3), wp rad/s (n,3); degrees; inches. Returns exit speed, launch, pull (+ pull side), spin rpm (n,3), met
    P={**BASE,**k}; r=np.radians; dot=lambda a,b:(a*b).sum(-1,keepdims=True); col=lambda *v:np.stack(np.broadcast_arrays(*v),-1)
    aa,ad,tilt,hba=map(r,(np.asarray(aa,float),np.asarray(ad,float),np.asarray(tilt,float),np.asarray(hba,float))); s=np.asarray(s,float); d=np.asarray(d,float)
    a=col(np.cos(tilt)*np.cos(hba),np.cos(tilt)*np.sin(hba),-np.sin(tilt)); vb=(np.asarray(vss,float)*(1+s/P['L']))[...,None]*col(-np.sin(ad)*np.cos(aa),np.cos(ad)*np.cos(aa),np.sin(aa))
    q=np.maximum(P['qmin'],P['q0']-np.where(s<0,P['kh'],P['kt'])*s*s)[...,None]; v=vp-vb; n0=-(v-dot(v,a)*a); n0/=np.linalg.norm(n0,axis=-1,keepdims=True); e=np.cross(a,n0); e*=np.sign(e[...,2:3])
    x=np.clip(d/P['rs'],-.999,.999)[...,None]; n=np.sqrt(1-x*x)*n0+x*e; t=np.cross(a,n); vn=dot(v,n); jn=-(1+q)*vn
    u=v-vn*n+np.cross(wp*R/17.6,-n); G=2/7*(1+P['et']); j=-G/(1+P['ra'])*dot(u,a)*a-G/(1+P['rc'])*dot(u,t)*t; m=np.linalg.norm(j,axis=-1,keepdims=True); j*=np.minimum(1,P['mu']*np.abs(jn)/np.maximum(m,1e-9))
    f=vp+jn*n+j; w=wp+np.cross(-n,j)*17.6/(ALPHA*R); return np.linalg.norm(f,axis=-1),np.degrees(np.arctan2(f[...,2],np.hypot(f[...,0],f[...,1]))),np.degrees(np.arctan2(-f[...,0],f[...,1])),w*60/2/np.pi,vn[...,0]<0
if __name__=='__main__':
    vp=np.array([0,-85.67,-7.5]); wp=np.array([-240.9,0,0]); f=lambda *x,**k:'EV %.1f, launch %.1f, pull %.1f'%tuple(float(v) for v in hit(vp,wp,72,10,*x,**k)[:3])
    print('its checks (given 104.8 3.2 -4.6):',f(0,32,0,0,0)); print('  (104.9 8.0 10.5):',f(10,32,10,0,0)); [print('  along the bat %+d (%s):'%(s,g),f(0,32,0,s,0)) for s,g in((-2,'97.2'),(-4,'82.8'),(2,'104.6'),(4,'93'))]; print('  over / under .75 in:',f(10,32,10,0,-.75),'|',f(10,32,10,0,.75))
    print('the turn by tilt: pull a degree of launch, launch within 25 of the bat angle; MLB .42 at 22, .56 at 26, .68 at 30, .78 at 34, .95 at 38, 1.17 at 42'); D=np.linspace(-2.2,2.2,400)
    for T in(22,26,30,34,38,42):
        o=[]
        for lead in(0,10):
            ev,la,pu,w,_=hit(vp,wp,72,8,0,T,lead,0,D); k=abs(la-8)<25; o+=['%.2f, square %.1f'%(-np.polyfit(la[k],pu[k],1)[0],np.interp(8,la,pu))]
        B=[np.interp(8,*hit(vp,wp,72,8,x,T,x+10,0,D)[1:3]) for x in(-8,8)]; print('  tilt',T,'| barrel facing as it travels:',o[0],'| facing 10 further round:',o[1],'| a degree of bat direction %.2f'%((B[1]-B[0])/16))
    ev,la,pu,w,_=hit(vp,wp,72,8,0,32,10,0,D); k=abs(la-8)<25; print('backspin a degree of launch %.0f rpm, none at launch %.1f; exit speed best at launch %.1f'%(np.polyfit(la[k],w[k,0],1)[0],np.interp(0,w[k,0],la[k]),la[np.argmax(ev)]))
