# MLB's like-hit flies: how much of their spread in carry belongs to the park, the game (its weather) and the ball itself (state.md 510b).   python3 -I carryspread.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
W='game_date stand inplay home_team launch_speed launch_angle hc_x hc_y hit_distance_sc'.split()
def load(p): d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); d[W[4:]]=d[W[4:]].apply(pd.to_numeric,errors='coerce').astype(float); d['inplay']=pd.to_numeric(d.inplay,errors='coerce'); return d[(d.inplay==1)&d.launch_speed.between(88,112)&d.launch_angle.between(20,40)&(d.home_team!='COL')].dropna()
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*')))).reset_index(drop=True)
g=np.degrees(np.arctan2(d.hc_x-126.,205.-d.hc_y)); d['p']=np.where(d.stand=='L',g,-g); v,l,s=d.launch_speed-100,(d.launch_angle-28)/10,d.p/30
X=np.column_stack([np.ones(len(d)),v,l,l*l,v*l,v*v,l**3,v*l*l]+[s**k for k in range(1,7)]+[v*s,v*s*s,l*s,l*s*s]); b,*_=np.linalg.lstsq(X,d.hit_distance_sc,rcond=None); d['e']=d.hit_distance_sc-X@b
def comp(e,k): # variance between groups and within, by one-way analysis
    q=e.groupby(k); n=q.size(); n=n[n>1]; m=q.mean()[n.index]; sw=q.var()[n.index]; w=(sw*(n-1)).sum()/(n-1).sum(); N=n.sum(); c=(N-(n**2).sum()/N)/(len(n)-1); g=(m*n).sum()/N; return max(0,((n*(m-g)**2).sum()/(len(n)-1)-w)/c),w
print('like balls apart %.1f ft, balls %d'%(d.e.std(),len(d)))
P,_=comp(d.e,d.home_team+d.game_date.str[:4]); d['r']=d.e-d.e.groupby(d.home_team+d.game_date.str[:4]).transform('mean'); A,w=comp(d.r,d.home_team+d.game_date); print('park %.1f ft, the game within a park %.1f, the ball itself %.1f'%(P**.5,A**.5,w**.5))
f=d.r-d.r.groupby(d.home_team+d.game_date).transform('mean')
for n,k in(('other past 25',d.p<-25),('other 10 to 25',d.p.between(-25,-10)),('center',d.p.between(-10,10)),('pull 10 to 25',d.p.between(10,25)),('pull past 25',d.p>25)): print('  %-15s ball itself %.1f ft (all %.1f)'%(n,f[k].std()*np.sqrt(w/f.var()),d.e[k].std()))
for a in(88,94,100,106): k=d.launch_speed.between(a,a+6); print('  %d mph up: %.1f'%(a,f[k].std()*np.sqrt(w/f.var())))
q=f/f.std(); print('tails: past 2 spreads %.1f %% (bell 4.6), skew %.2f'%(100*(q.abs()>2).mean(),(q**3).mean()))
