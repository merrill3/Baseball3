# Three of Gemini's shared causes on MLB, 2025 (state.md 509e).   python3 -I latent.py [YEAR]
#  1 the drop a hitter doesn't see, by type, against where swings centre   2 the arc: out front the bat passes over the ball   3 late break toward the body as the one cause of jams
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitch_type stand batter balls strikes plate_x plate_z vx0 vy0 vz0 ax ay az vaa swing contact inplay foul bunt launch_speed launch_angle bat_speed attack_angle attack_direction release_speed intercept_ball_minus_batter_pos_y_inches'.split(); T='FF SI FC SL ST CU CH FS'.split()
def load(p): return pd.read_csv(p,sep='\t',usecols=W,low_memory=False)
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*'%(sys.argv[1:] or ['2025'])[0]))))
for c in W[2:]: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d['t']=d.pitch_type.replace({'KC':'CU'}); d=d[d.t.isin(T)&(d.bunt!=1)].dropna(subset=['plate_x','plate_z','vy0','ay','az']); d['vp']=np.sqrt(d.vy0**2-2*d.ay*(50-1.4)); d['y']=d[W[-1]]
print('1. drop over the last D ft (gravity and spin), less the four-seamer\'s, beside how much lower swings centre; feet'); e=np.arange(.4,4.8,.2); z=d[(d.plate_x.abs()<.9)]
mid=lambda x:(lambda g:((e[g.index.astype(int)]+.1)*g['mean']).sum()/g['mean'].sum())((lambda g:g[g['size']>=30])(x.swing.groupby(pd.cut(x.plate_z,e,labels=False)).agg(['mean','size'])))
low={s:np.array([mid(z[(z.t==t)&m]) for t in T]) for s,m in(('0 strikes',z.strikes==0),('1 strike',z.strikes==1),('2 strikes',z.strikes==2))}; a=np.array([d[d.t==t].az.mean() for t in T]); v=np.array([d[d.t==t].vp.mean() for t in T]); f=lambda D:.5*abs(a)*(D/v)**2; print('            ',' '.join('%6s'%t for t in T))
for s,q in low.items(): print('  swings lower, %-10s'%s,' '.join('%6.2f'%(q[0]-x) for x in q))
Y=np.mean([q[0]-q for q in low.values()],0); err=lambda D:np.abs(f(D)-f(D)[0]-Y).mean(); Ds=np.arange(10,45,.5); b=Ds[np.argmin([err(D) for D in Ds])]
for D in(24,b): print('  told, D = %4.1f ft        '%D,' '.join('%6.2f'%x for x in f(D)-f(D)[0]),'| average miss %.2f'%err(D))
print('2. the arc: launch less the bat\'s angle by depth, every tracked ball hit, by type; told: the bat\'s rise less the ball\'s, from the depth where they rise alike, 25 degrees an inch of miss'); h=d[(d.contact==1)].dropna(subset=['launch_angle','attack_angle','y','bat_speed']); h=h[h.bat_speed>50]; h['u']=h.launch_angle-h.attack_angle; E=[14,20,24,28,32,36,40,46]
for t in T:
    x=h[h.t==t]; g=np.polyfit(x.y,x.attack_angle,1); vs=-x.vaa.mean(); yy=np.linspace(0,60,601); r=np.tan(np.radians(np.polyval(g,yy)))-np.tan(np.radians(vs)); c=np.cumsum(r)*.1; q=pd.cut(x.y,E,labels=False); m=x.groupby(q).u.mean().values; ym=x.groupby(q).y.mean().values; told=-25*np.interp(ym,yy,c); told+=(m-told)[2:4].mean(); print('  ',t,'level at %.0f in'%np.interp(vs,np.polyval(g,yy),yy),'| MLB',' '.join('%4.0f'%k for k in m),'| told',' '.join('%4.0f'%k for k in told))
print('3. exit speed left over (launch, bat speed, depth, pitch speed out) by the last 24 ft\'s sideways break toward the body, inches; by where it crosses (feet inside)'); w=h[h.inplay==1].dropna(subset=['launch_speed']).copy(); w['ins']=np.where(w.stand=='R',-1,1)*w.plate_x; w['br']=np.where(w.stand=='R',-1,1)*w.ax*.5*(24/w.vp)**2*12
def X(k): la=np.clip(k.launch_angle.values,-60,70)/30; b=(k.bat_speed.values-71)/5; y=np.clip((k.y.values-28)/7,-3,3); return np.column_stack([np.ones(len(k))]+[la**i for i in range(1,7)]+[b,b*b,b*la,b*la*la,y,y*y,y**3,y*la,y*y*la,y*la*la])
w['r']=w.launch_speed-X(w)@np.linalg.lstsq(X(w),w.launch_speed.values,rcond=None)[0]-.21*(w.release_speed-90); w['r']-=w.r.mean(); B=[-9,-4,-2.5,-1,1,2.5,4,9]; P=[-1.2,-.7,-.4,-.1,.2,.5,1.2]; w['b']=pd.cut(w.br,B); w['p']=pd.cut(w.ins,P); print(w.pivot_table(index='b',columns='p',values='r',observed=True).round(1).to_string()); print(w.pivot_table(index='b',columns='p',values='r',aggfunc='size',observed=True).to_string())
cell=w.groupby(['b','p'],observed=True).r.transform('mean'); w['q']=w.r-cell; print('  what a type still has after that table:',{t:round(w[w.t==t].q.mean(),1) for t in T},'before it:',{t:round(w[w.t==t].r.mean(),1) for t in T})
g=np.array([[w[(w.t==t)&(w.ins.between(u,k))].agg({'r':'mean','q':'mean'}).values for u,k in((.28,9),(-.28,.28),(-9,-.28))] for t in T]); print('  average size over type and place: before %.2f, after %.2f'%(abs(g[...,0]).mean(),abs(g[...,1]).mean()))
# the same with place alone, break alone, and both, each read from the other half of the balls
hf=np.random.default_rng(2).random(len(w))<.5; o={}
for n,c in(('place',['p']),('break',['b']),('place and break',['p','b']),('place and type',['p','t'])):
    k=pd.Series(w.groupby(c,observed=True,dropna=False).ngroup().values,index=w.index); q=np.empty(len(w)); 
    for m in(hf,~hf): q[~m]=w.r.values[~m]-k[~m].map(w.r[m].groupby(k[m]).mean()).fillna(0).values
    w['z']=q; g=np.array([w[(w.t==t)&(w.ins.between(u,v))].z.mean() for t in T for u,v in((.28,9),(-.28,.28),(-9,-.28))]); print('  left over type and place, by %-16s average size %.2f, worst %.1f | by type'%(n,abs(g).mean(),g[np.argmax(abs(g))]),{t:round(w[w.t==t].z.mean(),1) for t in T})
