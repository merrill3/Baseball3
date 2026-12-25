# The architect's tables for report 510, from arms already played.   SCR=.. python3 ask15d.py
#   1 fair balls at 20 to 35 degrees by direction; hard ones gone foul. 2 the shortage by launch: how often a ball is hit there, how often it is kept fair. Fouls with no launch in MLB counted in by 1.136.
from sim15d import *; from dir15d import con
RD=lambda a,e,w:np.fromfile(f'{S}/pit/{a}.{e}','<f4').reshape(-1,w)
def arm(n,seeds):   # every ball hit: launch folded, exit speed, kept fair, direction as fielded, bat's rise and direction
    O=[]
    for s in seeds:
        a=f'{n}-{s}'; b=RD(a,'bip',17); q=RD(a,'s16',8) if os.path.exists(f'{S}/pit/{a}.s16') else None; t=RD(a,'s15',20); s12=RD(a,'s12',24); j=np.zeros(len(b),int); k=0; e=np.round(np.maximum(20,t[:,12])*10)/10; l=np.round(np.clip(t[:,11],-80,89)*10)/10
        got=np.zeros(len(b),bool); gi=np.zeros(len(t),bool)
        for i in range(len(b)):   # the balls the lines kept, in the order hit; a ball not found within 80 is left out
            w=np.where((abs(e[k:k+80]-b[i,0])<.06)&(abs(l[k:k+80]-b[i,1])<.06))[0]
            if len(w): j[i]=k+w[0]; k=j[i]+1; got[i]=True
        b,j=b[got],j[got]
        print(a,'matched %.4f'%got.mean(),file=sys.stderr); fair=np.zeros(len(t),bool); hr=fair.copy(); pull=-t[:,19].astype(float); ok=abs(b[:,3])<45; fair[j]=ok; pull[j]=b[:,3]; hr[j]=b[:,5].astype(int)==11; rise=t[:,11]-t[:,10]; bat=np.full(len(t),np.nan)
        if n[0]=='e': sd=t[:,18]; dH=q[q[:,1]==0][:,6]; bat=1.15*(dH-(30 if n=='e0' else 28.8))+3.1*t[:,6]+.2-t[:,17]*1.278*36/sd**2
        d=pd.DataFrame(dict(la=t[:,11],ev=t[:,12],fair=fair,hr=hr,pull=pull,rise=rise,bat=bat))
        if q is not None: f=q[q[:,1]==1]; L=f[:,3]; L=np.where(abs(L)>90,np.sign(L)*(180-abs(L)),L); d=pd.concat([d,pd.DataFrame(dict(la=L,ev=s12[f[:,0].astype(int),16],fair=False,hr=False,pull=np.nan,rise=f[:,4],bat=np.nan))])
        O.append(d)
    return pd.concat(O),q is not None
d=con(); y=pd.read_pickle(S+'/fo/m/sw.pkl'); y=y[(y.whiff!=1)&y.launch_angle.notna()&y.launch_speed.notna()]; M=pd.DataFrame(dict(la=y.launch_angle,ev=y.launch_speed,fair=y.inplay==1)); F=pd.DataFrame(dict(la=d.launch_angle,ev=d.launch_speed,fair=d.fair,hr=d.events=='home_run',pull=d.pull,rise=d.attack_angle,bat=d.a)); A={}
for n,s in(('g7',(901,902)),('d0',(901,902)),('e2',(901,902)),('e3',(901,902,903,904))): A[n]=arm(n,s)
def one(n,x,z,foul):
    f=x[x.fair&(x.la>=20)&(x.la<35)]; r=[f[f.pull>=15],f[f.pull.abs()<15],f[f.pull<=-15]]; p=lambda g,k=1:' '.join(('%%.%df'%k)%g(v) for v in r); h=z[(z.ev>=98)&(z.la>=20)&(z.la<35)]; print('%-4s share %s | mph %s | 90th %s | homers for 100 %s | rise %s | bat %s | 98+ gone foul %s'%(n,p(lambda v:100*len(v)/len(f)),p(lambda v:v.ev.mean()),p(lambda v:v.ev.quantile(.9)),p(lambda v:100*v.hr.mean()),p(lambda v:v.rise.mean()),p(lambda v:v.bat.mean()),'%.1f %%'%(100*(1-h.fair.mean())) if foul else 'unknown'))
print('Fair balls at 20 to 35 degrees: pull past 15, centre, other side past 15'); one('MLB',F,M,True); [one(n,x,x,o) for n,(x,o) in A.items()]
E=[-91,-40,-20,-10,0,10,20,30,40,50,60,91]; P=lambda t,v,k=1:print('%-34s'%t,' '.join('%6.*f'%(k,q) for q in v)); print('\nlaunch from'+' '*23,' '.join('%6d'%q for q in E[:-1]))
def hk(la,fair,w): k=np.digitize(la,E)-1; n=np.bincount(k,w,11); f=np.bincount(k,w*fair,11); return n/n.sum(),f/n
m=hk(M.la.values,M.fair.values,np.where(M.fair,1,1.136)); q=lambda h,k:100*h*k/(h*k).sum(); P('MLB hit there, %',100*m[0]); P('MLB kept fair, %',100*m[1]); P('MLB fair balls, %',q(*m))
for n in('d0','e2','e3'):
    x=A[n][0]; o=hk(np.clip(x.la.values,-90,90),x.fair.values,np.ones(len(x))); P(n+' hit there',100*o[0]); P(n+' kept fair',100*o[1]); P(n+' fair balls less MLB, points',q(*o)-q(*m)); a,b=q(*o)-q(m[0],o[1]),q(m[0],o[1])-q(*m); c,e=q(o[0],m[1])-q(*m),q(*o)-q(o[0],m[1]); P('   from where it is hit',(a+c)/2); P('   from what is kept',(b+e)/2); print('   20 to 40: %.1f = hit %.1f, kept %.1f | all fouls %.1f (MLB %.1f)'%((q(*o)-q(*m))[6:8].sum(),((a+c)/2)[6:8].sum(),((b+e)/2)[6:8].sum(),100*(1-(o[0]*o[1]).sum()),100*(1-(m[0]*m[1]).sum())))
