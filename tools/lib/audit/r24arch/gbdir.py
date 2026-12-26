# Grounders' direction, MLB beside ours, for the outside question (state.md 520f): by side, speed, result and depth, and what the bat's direction says of it.   python3 -I gbdir.py DIR..
import pandas as pd,numpy as np,glob,sys
C='game_pk events stand batter launch_speed launch_angle hc_x hc_y inplay bunt spray attack_direction pitch_type plate_x type bat_speed'.split()
def load(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for p in ps])
    for c in ('launch_speed','launch_angle','hc_x','hc_y','inplay','bunt','attack_direction','plate_x','spray','bat_speed'):
        if c in d: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[(d.inplay==1)&(d.bunt!=1)&(d.launch_angle<10)&d.launch_speed.notna()]; hx,hy=d.hc_x-126,205-d.hc_y; a=d.spray if 'spray' in d else np.degrees(np.arctan2(hx,hy)); d['r']=2.375*np.hypot(hx,hy); d['f']=a; d['p']=np.where(d.stand=='R',-a,a); d['hit']=d.events.isin(['single','double','triple']); return d[d.p.abs()<=48]
M=load([p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]); O=load([p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')])
E=np.arange(-48,49,8); S=lambda v:np.histogram(v,E)[0]/len(v)*100; f=lambda v:' '.join('%5.1f'%x for x in v)
print('n',len(M),len(O),'mean, sd MLB %.1f %.1f ours %.1f %.1f'%(M.p.mean(),M.p.std(),O.p.mean(),O.p.std())); print('pull side + ; from',E.tolist())
def two(t,m,o): a,b=S(m.p),S(o.p); print('%-26s MLB '%t,f(a),' n %d hit %.3f'%(len(m),m.hit.mean())); print('%-26s ours'%'',f(b),' n %d hit %.3f | wrong %.1f'%(len(o),o.hit.mean(),abs(a-b).sum()/2))
two('all',M,O)
for s in 'RL': two('batter '+s,M[M.stand==s],O[O.stand==s])
for lo,hi in ((0,70),(70,85),(85,95),(95,105),(105,125)): k=lambda d:d[d.launch_speed.between(lo,hi,inclusive='left')]; two('%d-%d mph'%(lo,hi),k(M),k(O))
for lo,hi in ((-90,-30),(-30,-10),(-10,0),(0,10)): k=lambda d:d[d.launch_angle.between(lo,hi,inclusive='left')]; two('launch %d to %d'%(lo,hi),k(M),k(O))
two('outs',M[~M.hit],O[~O.hit]); two('hits',M[M.hit],O[O.hit])
F=np.arange(-46,47,4); print('field degrees (left -), every 4 from -46'); 
for s in 'RL':
    for n,d in (('MLB',M),('ours',O)): q=d[(d.stand==s)]; print(s,n,'all ',f(np.histogram(q.f,F)[0]/len(q)*100)); 
    for n,d in (('MLB',M),('ours',O)): q=d[(d.stand==s)&d.hit]; print(s,n,'hits',f(np.histogram(q.f,F)[0]/len(q)*100))
print('MLB grounders fielded past 200 ft (through the infield), pull side:',f(S(M[M.r>200].p)),'share',round((M.r>200).mean(),3))
for n,d in (('MLB',M),('ours',O)):
    if 'attack_direction' in d and d.attack_direction.notna().sum()>999:
        q=d[d.attack_direction.notna()].copy(); ad=q.attack_direction*np.where(q.stand=='R',-1,1); ad=ad if np.corrcoef(ad,q.p)[0,1]>0 else -ad; b=np.polyfit(ad,q.p,1); print(n,'bat direction: sd %.1f, slope %.2f, corr %.2f, left over %.1f, mean %.1f'%(ad.std(),b[0],np.corrcoef(ad,q.p)[0,1],(q.p-np.polyval(b,ad)).std(),ad.mean()))
    g=d.groupby('batter').p.agg(['mean','std','size']); g=g[g['size']>=100]; print(n,'batters',len(g),'their mean: sd %.1f, luck %.1f; inside sd %.1f'%(g['mean'].std(),np.sqrt((g['std']**2/g['size']).mean()),g['std'].mean()))
    for lo,hi in ((-2,-.4),(-.4,.4),(.4,2)): q=d[(d.plate_x*np.where(d.stand=='R',1,-1)).between(lo,hi)]; print('   away' if lo>0 else '   inside' if hi<0 else '   middle',f(S(q.p)),'n',len(q))
