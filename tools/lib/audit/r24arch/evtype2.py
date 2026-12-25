# MLB 2025: why slower pitches come off slower, at equal launch, bat speed, depth (state.md 509a).   python3 -I evtype2.py DIR   after bytype.py
import pandas as pd,numpy as np,sys
d=pd.read_pickle(sys.argv[1]+'/ctx.pkl'); T='FF SI FC SL ST CU CH FS'.split(); d=d[d.t.isin(T)].dropna(subset=['bat_speed','cy','cx','attack_angle']); d=d[d.bat_speed>50]; ff=d.t.isin(['FF'])
# exit speed by type at equal X: weighted by the four-seamers' own mix of cells
def adj(cols):
    g=d.groupby(cols+['t'],observed=True).launch_speed.agg(['mean','size']).unstack('t'); w=g['size']['FF'].fillna(0); out=[]
    for t in T:
        ok=(g['size'][t]>=8)&(w>=8); out.append(((g['mean'][t]-g['mean']['FF'])*w)[ok].sum()/w[ok].sum())
    return out
d['L']=pd.cut(d.launch_angle,[-90,-40,-25,-15,-8,0,5,10,15,20,25,30,35,40,45,50,60,90]); d['B']=pd.cut(d.bat_speed,[50,62,66,69,72,75,78,95]); d['Y']=pd.cut(d.cy,[-20,18,22,25,28,31,34,38,70]); d['X']=pd.qcut(d.cx,8); d['all']=0
print('exit speed less four-seamers\'     '+' '.join('%6s'%t for t in T))
for n,c in(('as it is',['all']),('same launch',['L']),('same launch, bat speed',['L','B']),('same launch, bat, depth',['L','B','Y']),('same launch, bat, across',['L','B','X'])): print('%-32s'%n+' '.join('%+6.2f'%v for v in adj(c)))
print('for pitch speed alone (.23 a mph at the plate, .92)  '+' '.join('%+.2f'%(.21*(d[d.t==t].release_speed.mean()-d[ff].release_speed.mean())) for t in T))
z=d[d.launch_angle.between(8,32)]; print('launch 8 to 32: exit 10/25/50/75/90, under 80 %'); [print(t,'/'.join('%.0f'%v for v in np.percentile(z[z.t==t].launch_speed,[10,25,50,75,90])),'%.1f'%(100*(z[z.t==t].launch_speed<80).mean()),len(z[z.t==t])) for t in T]
print('across the plate, inches from the body 10/25/50/75/90, spread'); [print(t,'/'.join('%.0f'%v for v in np.percentile(d[d.t==t].cx,[10,25,50,75,90])),'%.1f'%d[d.t==t].cx.std(),'depth spread %.1f'%d[d.t==t].cy.std()) for t in T]
print('exit by depth, FF and CH, launch 8-32:'); [print(t,{str(k):round(v,1) for k,v in z[z.t==t].groupby('Y',observed=True).launch_speed.mean().items()}) for t in('FF','CH','CU')]
