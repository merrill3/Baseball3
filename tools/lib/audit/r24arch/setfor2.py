# Is it the pitch's own speed, or how much slower it is than this pitcher's fastball? And does the count move it (what the hitter is set for)?
import pandas as pd,numpy as np
d=pd.read_pickle('/root/w/setfor.pkl').rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for c_ in ('y','attack_direction','attack_angle','release_speed','plate_x','plate_z','bat_speed'): d[c_]=pd.to_numeric(d[c_],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; d['k']=d.pitch_type.map(K)
fb=d[d.pitch_type.isin(['FF','SI'])].groupby(['pitcher','game_year']).release_speed.agg(['mean','size']); fb=fb[fb['size']>=50]['mean'].rename('fb')
d=d.join(fb,on=['pitcher','game_year']); d['slow']=d.fb-d.release_speed
s=d[d.y.notna()&d.k.notna()&d.fb.notna()&(d.bat_speed>=60)].copy()
s['con']=np.where(s.description.isin(['hit_into_play']),'fair',np.where(s.description.str.contains('foul'),'foul',np.where(s.description.str.contains('swinging'),'miss','other')))
C=s[s.con.isin(['fair','foul'])&(s.game_year<2026)]; T=s[s.con.isin(['fair','foul'])&(s.game_year==2026)]
sb=[-9,-1.5,1.5,4,6.5,9,11.5,14,17,40]; vb=[60,76,79,82,85,88,91,94,97,110]
def two(X,col,title):
    print('\n'+title); print('pitch mph  | '+' '.join('%9s'%('%g-%g'%(a,b)) for a,b in zip(sb[:-1],sb[1:])))
    g=X.groupby([pd.cut(X.release_speed,vb),pd.cut(X.slow,sb)],observed=False)[col].agg(['median','size'])
    for v in g.index.levels[0]:
        print('%-10s | '%str(v)+' '.join(('%5.1f%4s'%(g.loc[(v,q),'median'],'') if g.loc[(v,q),'size']>=400 else '    .    ') for q in g.index.levels[1]))
two(C,'y','Place in front (inches), middle: rows the pitch\'s own speed, columns mph slower than his fastball (2024-25, contact)')
two(T,'y','... 2026, never looked at before')
# straight read in steps: which takes more of the spread?
def r2(X,cols):
    M=np.column_stack([np.ones(len(X))]+cols); b=np.linalg.lstsq(M,X.y.values,rcond=None)[0]; return 1-((X.y.values-M@b)**2).sum()/((X.y.values-X.y.mean())**2).sum()
def steps(x,b): i=pd.cut(x,b,labels=False).fillna(0).astype(int).values; return [(i==j)*1. for j in range(1,len(b)-1)]
print('\nshare of the place\'s spread taken (contact, 2024-25): by his own speed in steps %.3f; by slower-than-his-fastball in steps %.3f; both %.3f; kind alone %.3f; kind and both %.3f'%(
  r2(C,steps(C.release_speed,vb)),r2(C,steps(C.slow,sb)),r2(C,steps(C.release_speed,vb)+steps(C.slow,sb)),r2(C,[(C.k==k)*1. for k in ['SI','FC','SL','CU','CH']]),r2(C,[(C.k==k)*1. for k in ['SI','FC','SL','CU','CH']]+steps(C.release_speed,vb)+steps(C.slow,sb))))
# the count: what he is set for
C=C.assign(cnt=np.where(C.strikes==2,'two strikes',np.where(C.balls>C.strikes,'ahead',np.where(C.balls==C.strikes,'even','behind'))))
print('\nPlace in front by count, middle (and 10th, 90th): fastballs within 1.5 mph of his own; pitches 6.5 to 11.5 slower; 11.5 up')
for c in ['ahead','even','behind','two strikes']:
    x=C[C.cnt==c]; o=[]
    for a,b in ((-1.5,1.5),(6.5,11.5),(11.5,40)):
        z=x[(x.slow>a)&(x.slow<=b)].y; o.append('%5.1f (%5.1f %5.1f) n %6d'%(z.median(),z.quantile(.1),z.quantile(.9),len(z)))
    print('%-12s'%c,' | '.join(o))
# what the pitcher has just thrown: after a fastball, after a slow one (same at bat)
d2=s.sort_values(['game_pk','at_bat_number','pitch_number']); pv=d2.groupby(['game_pk','at_bat_number']).slow.shift(1); d2=d2.assign(prev=pv); X=d2[d2.con.isin(['fair','foul'])&d2.prev.notna()&(d2.game_year<2026)]
print('\nPlace in front by the pitch before it in the at bat (among swings with a reading on both... the one before need only be a swing): after a fastball (within 1.5); after one 6.5 up slower')
for nm,a,b in (('fastball now',-1.5,1.5),('6.5 to 11.5 slower now',6.5,11.5),('11.5 up slower now',11.5,40)):
    z=X[(X.slow>a)&(X.slow<=b)]; f=z[z.prev.abs()<=1.5].y; o=z[z.prev>6.5].y; print('%-24s after a fastball %5.1f (n %6d) | after a slow one %5.1f (n %6d)'%(nm,f.median(),len(f),o.median(),len(o)))
# misses: where is the bat when it misses?
M=s[(s.con=='miss')&(s.game_year<2026)]; print('\nMisses, place in front, middle by slower-than-fastball steps: '+' '.join('%5.1f'%v for v in M.groupby(pd.cut(M.slow,sb),observed=False).y.median()))
A=s[s.con.isin(['fair','foul'])&(s.game_year<2026)]; print('Contact:                                                  '+' '.join('%5.1f'%v for v in A.groupby(pd.cut(A.slow,sb),observed=False).y.median()))
