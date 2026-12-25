# Gemini's tests of the direction rule (state.md 509c): the uncorrected slice, the turn by bat tilt, high curves by count.   python3 -I dirtests.py DIR   after bytype.py
import pandas as pd,numpy as np,sys; from scipy.optimize import minimize; from scipy.stats import norm
d=pd.read_pickle(sys.argv[1]+'/ctx.pkl').dropna(subset=['bat_speed','cy','attack_direction','attack_angle','swing_path_tilt']); d=d[d.bat_speed>50]; d['a']=-d.attack_direction; d['u']=d.launch_angle-d.attack_angle; d['ins']=np.where(d.stand=='R',-1,1)*d.plate_x; T='FF SI FC SL ST CU CH FS'.split()
f=d[d.pull.abs()<45]; q=lambda x:'%.1f (%s) n %d'%(x.mean(),'/'.join('%.0f'%v for v in np.percentile(x,[10,25,50,75,90])),len(x))
z=f[f.a.abs().le(2)&f.u.abs().le(3)]; print('1. uncorrected, bat straight and square:',q(z.pull)); [print('   ',n,q(z[m].pull)) for n,m in(('inside',z.ins>.28),('middle',z.ins.abs()<=.28),('away',z.ins<-.28),('90+ mph off the bat',z.launch_speed>=90))]
def fit(x):
    p,k=x.pull.values,x.a.values
    def cost(v): m=v[0]+v[1]*k; s=np.exp(v[2]); return -np.sum(norm.logpdf(p,m,s)-np.log(norm.cdf((45-m)/s)-norm.cdf((-45-m)/s)+1e-12))
    r=minimize(cost,[10,1.5,2.6],method='Nelder-Mead').x; return r[0],r[1],np.exp(r[2])
W=[(-25,-15),(-15,-5),(-5,5),(5,15),(15,25)]; g=f[f.a.abs()<30]
print('2. A (B, spread) by tilt; launch less bat angle',W)
for lo,hi in((0,26),(26,30),(30,34),(34,38),(38,60)):
    x=g[(g.swing_path_tilt>=lo)&(g.swing_path_tilt<hi)]; o=[fit(x[(x.u>=u)&(x.u<v)]) for u,v in W]; print('   tilt %d-%d (%.0f)'%(lo,hi,x.swing_path_tilt.mean()),' '.join('%.0f (%.1f, %.0f)'%v for v in o),'| degrees of A a degree: %.2f; tan(tilt) %.2f'%(-np.polyfit([-20,-10,0,10,20],[v[0] for v in o],1)[0],np.tan(np.radians(x.swing_path_tilt.mean()))),len(x))
print('3. square (-5 to 5) by type, A, B, spread:',{t:tuple(round(v,1) for v in fit(g[(g.t==t)&g.u.abs().lt(5)])) for t in T})
h=d[(d.t=='CU')&d.plate_z.between(3.1,3.8)&(d.plate_x.abs()<.9)]; print('4. curves 3.1 to 3.8 ft'); [print('   ',n,'launch',q(x.launch_angle),'| attack',q(x.attack_angle),'| depth %.0f'%x.cy.mean()) for n,x in(('0-1 strikes',h[h.strikes<2]),('2 strikes',h[h.strikes==2]))]
h=d[(d.t=='FF')&d.plate_z.between(3.1,3.8)&(d.plate_x.abs()<.9)]; [print('  FF',n,'launch',q(x.launch_angle)) for n,x in(('0-1 strikes',h[h.strikes<2]),('2 strikes',h[h.strikes==2]))]
