import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v34/selection/code")
from lib import *
import lib
d=load(); B=d.hi&d.ev88
print('CHECK 4. balls with no tilt recorded (launch 30-45, 88 up, within 45 deg, no Colorado, carry known)')
x=d[B]; na=x.swing_path_tilt.isna()|x.attack_angle.isna()
print('  balls %d, no tilt or climb %d (%.1f%%); by year: %s'%(len(x),na.sum(),100*na.mean(),{int(y):'%d of %d'%(na[x.y==y].sum(),(x.y==y).sum()) for y in (2024,2025,2026)}))
x=x.assign(na=na.values, mo=pd.to_datetime(x.game_date).dt.month)
print('  2024 share missing by month:',{int(m):round(float(g.na.mean()),3) for m,g in x[x.y==2024].groupby('mo')}, '| 2025-26:',{int(m):round(float(g.na.mean()),3) for m,g in x[x.y>2024].groupby('mo')})
print('  share missing by side:',' '.join('%d/%d: %.3f'%(a,b_,x[(x.p>=a)&(x.p<b_)].na.mean()) for a,b_ in SIDE))
print('  carry residual (ft; after speed, launch, direction, year) of balls with no tilt less balls with tilt, by side (se), n missing; then 2025-26 only')
for lab,xx in (('all years',x),('2025-26',x[x.y>2024])):
    o=[]
    for a,b_ in SIDE:
        z=xx[(xx.p>=a)&(xx.p<b_)]; X=design(z); X.append(z.na.values*1.); b,se,sec,e=ols(X,z.hit_distance_sc.values.astype(float),z.batter.values); o.append('%+.1f (%.1f) %d'%(b[-1],sec[-1],z.na.sum()))
    print('   ',lab,' | '.join(o))
print('  mean speed / launch of missing vs present: %.1f/%.1f vs %.1f/%.1f ; hr share %.3f vs %.3f'%(x[x.na].launch_speed.mean(),x[x.na].launch_angle.mean(),x[~x.na].launch_speed.mean(),x[~x.na].launch_angle.mean(),(x[x.na].out3=='hr').mean(),(x[~x.na].out3=='hr').mean()))
print('  worst case: if every missing ball sat at tilt +/-1 sd with its own residual, how far could the opposite-line slope move? share missing there x |resid gap| is the scale; see numbers above')

print('\nCHECK 5. the field, not the bat')
row(d,'5a. home_team fixed effects',B,fe='home_team')
d['ty']=d.home_team.astype(str)+d.y.astype(str)
row(d,'5b. home_team x year fixed effects',B,fe='ty',byyear=False)
roof=d.home_team.isin(['AZ','HOU','MIA','MIL','SEA','TEX','TOR'])|((d.home_team=='TB')&(d.y!=2025))
row(d,'5c. parks with a roof (AZ HOU MIA MIL SEA TEX TOR, TB but 2025)',B&roof,minn=300)
row(d,'5d. open parks',B&~roof)
print('5e. by field side and hand: left field = R pull / L opposite')
for s in 'RL': row(d,'  bats '+s,B&(d.stand==s))
print('5f. leave one park out: range of the tilt coef at the opposite line and at the pull line')
for a,b_ in (SIDE[0],SIDE[5]):
    xx=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=['attack_angle','swing_path_tilt']); r=[]
    for t in sorted(xx.home_team.unique()): r.append(fit(xx[xx.home_team!=t],['attack_angle','swing_path_tilt'])[1][1])
    print('  %d/%d: min %+.1f max %+.1f over %d parks left out'%(a,b_,min(r),max(r),len(r)))
print('5g. per park, the opposite-line coef (29 parks): how many negative, median, weighted mean; pull line likewise')
for a,b_ in (SIDE[0],SIDE[5]):
    xx=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=['attack_angle','swing_path_tilt']); r=[];w=[]
    for t in sorted(xx.home_team.unique()):
        z=xx[xx.home_team==t]
        if len(z)<60: continue
        n,b,se,sec,e=fit(z,['attack_angle','swing_path_tilt'],cluster=None); r.append(b[1]); w.append(1/se[1]**2)
    r=np.array(r); print('  %d/%d: parks %d, negative %d, median %+.1f, precision-weighted mean %+.1f (%.1f), sd across parks %.1f'%(a,b_,len(r),(r<0).sum(),np.median(r),np.average(r,weights=w),1/np.sqrt(sum(w)),r.std(ddof=1)))
print('5h. home half against visiting half (inning_topbot): batter at home = Bot')
row(d,'  visitors batting',B&(d.inning_topbot=='Top')); row(d,'  home batting',B&(d.inning_topbot=='Bot'))
