# Savant's hit coordinates checked: where home plate and the scale really are, fitted on caught balls whose distance Statcast measured (state.md 508).   SCR=.. python3 hc.py 'DES_DIR/bip-*.csv'
import sys,glob,os,numpy as np,pandas as pd; from scipy.optimize import least_squares
W=['game_pk','at_bat_number','events','hit_location','launch_speed','launch_angle','hit_distance_sc','hc_x','hc_y','stand','bb_type','home_team','game_year']
d=pd.concat([pd.read_csv(f,usecols=W,encoding='utf-8-sig') for a in sys.argv[1:] for f in sorted(glob.glob(a)) if os.path.getsize(f)>2000],ignore_index=True).drop_duplicates(['game_pk','at_bat_number']); d=d[d.hc_x.notna()&d.hit_distance_sc.notna()&d.launch_angle.notna()]
out=d.events.isin(['field_out','sac_fly']); A={'outfield flies, 25 to 45 degrees':out&d.hit_location.between(7,9)&d.launch_angle.between(25,45),'outfield liners, 12 to 25':out&d.hit_location.between(7,9)&d.launch_angle.between(12,25),'infielders\' pop-ups and liners, 15 up':out&d.hit_location.between(3,6)&(d.launch_angle>=15)&(d.hit_distance_sc>60)}
for n,m in A.items():
    q=d[m]; X,Y,R=q.hc_x.values,q.hc_y.values,q.hit_distance_sc.values
    def f(p,s=None): return np.hypot(p[0]*(X-p[1]),p[0]*(p[2]-Y))+p[3]-R
    for t,lo,hi in(('free',[2,115,185,-1e-9],[3,135,225,1e-9]),('a constant too',[2,115,185,-40],[3,135,225,40])):
        s=least_squares(f,[2.5,125.4,200,0],bounds=(lo,hi),loss='soft_l1',f_scale=6); print('%-40s %-15s scale %.3f home at %.2f, %.2f constant %+.1f   half within %.1f ft  n %d'%(n,t,*s.x,np.median(abs(f(s.x))),len(q)))
    print('   as the tools read it (2.495; 125.42, 198.27): median error %+.1f ft, half within %.1f'%(np.median(f([2.495,125.42,198.27,0])),np.median(abs(f([2.495,125.42,198.27,0])))))
    a=np.degrees(np.arctan2(X-125.42,198.27-Y)); e=f([2.495,125.42,198.27,0]); print('   error by direction: '+' '.join('%d..%d %+.1f'%(x,x+10,np.median(e[(a>=x)&(a<x+10)])) for x in range(-45,45,10)))
print('\nby season and by park, outfield flies and liners together'); m=A['outfield flies, 25 to 45 degrees']|A['outfield liners, 12 to 25']
def one(q): X,Y,R=q.hc_x.values,q.hc_y.values,q.hit_distance_sc.values; return least_squares(lambda p:np.hypot(p[0]*(X-p[1]),p[0]*(p[2]-Y))-R,[2.4,125.4,200],loss='soft_l1',f_scale=3).x
for y,q in d[m].groupby('game_year'): print(y,'%.3f %.2f %.2f'%tuple(one(q)))
P=np.array([one(q) for _,q in d[m].groupby('home_team') if len(q)>300]); print('parks',len(P),'scale %.3f to %.3f, x %.1f to %.1f, y %.1f to %.1f'%tuple(v for i in range(3) for v in(P[:,i].min(),P[:,i].max())))
E0,N=(2.495,125.42,198.27),(2.366,125.99,205.67); g=d[(d.launch_angle<10)] if 0 else None
W2=['game_pk','at_bat_number','events','hit_location','launch_speed','launch_angle','hc_x','hc_y','stand','des']; b=pd.concat([pd.read_csv(f,usecols=W2,encoding='utf-8-sig') for a in sys.argv[1:] for f in sorted(glob.glob(a)) if os.path.getsize(f)>2000],ignore_index=True).drop_duplicates(['game_pk','at_bat_number']); b=b[b.hc_x.notna()&(b.launch_angle<10)&~b.des.fillna('').str.contains('bunt')]
B=[30,35,38,40,42,44,45,46,47,48,50,52,55,90]; print('\ngrounders by degrees from the middle (either side), per 1,000 per degree: a fair ball an infielder fields can hardly be past 45. Edges',B)
for l,n in((5,'third baseman, outs'),(3,'first baseman, outs'),(7,'left fielder, hits'),(9,'right fielder, hits')):
    q=b[(b.hit_location==l)&(b.events.isin(['single','double','triple'])==(l>6))]
    for t,(s,x,y) in(('as read',E0),('home moved',N)): a=np.degrees(np.arctan2(abs(q.hc_x-x),y-q.hc_y)); print('  %-22s %-11s'%(n,t)+' '.join('%5.1f'%(1000*((a>=u)&(a<v)).mean()/(v-u)) for u,v in zip(B,B[1:]))+'  past 45: %.1f %%'%(100*(a>45).mean()))
