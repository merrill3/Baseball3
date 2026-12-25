# The direction rule on g7's own contact, by arithmetic: g7's balls after its fair chance (.s15, 901 and 902), its own directions and the rule's, through the same bend, lines and field.   SCR=.. RULE=.. python3 ong7.py r0.json
from sim15d import *; import math
R=json.load(open(os.environ['RULE'])); c=C.rows(); p=d0p(dict(P0)); p.update(json.load(open(sys.argv[1]))); v=prep(c); o=play(v,p,R)
k=np.clip((o['rel']+90)//5,0,35).astype(int); ec=o['ev']/np.maximum(o['kept'],.05)/v['top']; E=np.array([np.median(ec[k==i]) if (k==i).sum()>20 else np.nan for i in range(36)]); E=pd.Series(E).interpolate(limit_direction='both').values
t=np.concatenate([np.fromfile(f'{S}/pit/g7-{s}.s15','<f4').reshape(-1,20) for s in(901,902)]); ty=t[:,1].astype(int); la,ev,u,z,ins=t[:,11],t[:,12],t[:,10],t[:,7],t[:,6]; dep=np.where(np.isfinite(t[:,14]),t[:,14],30)-p['d0']-np.array(p['dz'])[ty]*np.clip(z-2.4,-1.2,1.2)
w=np.clip(u,-70,70); lost=np.clip(1-ev/(t[:,13]*E[np.clip((u+90)//5,0,35).astype(int)]),0,.7); g=np.random.default_rng(4); bd=p['bper']*(dep-28.8)+p['binn']*ins+.2; s=(R['s0']+R['sl']*w*w/1000)*(1+R['kk']*lost**2); A=R['A']+R['inn']*ins+R['B0']*bd+1.94*t[:,16]; n=g.normal(0,1,len(u))
tl=np.radians(np.clip(33.2-7*(z-2.25),15,45)); s2=np.hypot(s,math.radians(5.5)/np.cos(tl)**2*w)
D=mdir(); i=np.digitize(la,LA)
for nm,out in(("g7's own",-t[:,19]),('the rule',A+R['gl']*w-R['gq']*w*abs(w)/1000+np.hypot(R['B0']*p['bsd'],s)*n),('the rule, turn from tilt',A-np.tan(tl)*w+np.hypot(R['B0']*p['bsd'],s2)*n)):
    lf=np.zeros(len(u)); end=out.astype(float).copy()
    for j,b in enumerate(BM): m=i==j; lf[m]=np.interp(out[m],b['mid'],b['g'],left=0,right=0); end[m]=out[m]+np.polyval(b['B'],np.clip(out[m],-60,60))*(j<len(BM)-1)
    q=dict(la=la,ev=ev,pull=end,fair=lf); G=dgap(q); L=lines(q); N,r=table(); kk=ix(ev,la,end); d2=lf*np.where(N[kk]>0,r[1][kk]/np.maximum(N[kk],1),0); W=lf.sum(); print('%-26s balls kept by the lines %.3f | direction gap %.2f | hard flies pulled %.1f, other %.1f | for 100 fair balls homers %.2f, doubles %.2f; hits on grounders %.4f | doubles in 1,000: pull %.1f, middle %.1f, other %.1f'%(nm,lf.mean(),G[1],G[2],G[3],*L,*(1000*d2[m].sum()/W for m in(end>=30,abs(end)<30,end<=-30))))
