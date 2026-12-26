# A season's results beside MLB's: rates, runs, walks bases full, swings and misses by type and place, strikes by count, pitchers' walks.   python3 -I season10b.py NAME=DIR,.. ..     (MLB's DIR: the ruled cache, every season in it)
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
N='game_pk at_bat_number pitch_number pitcher balls strikes plate_x plate_z on_1b on_2b on_3b bat_score post_bat_score'.split(); C='events description pitch_type stand p_throws inning_topbot'.split(); T='FF SI FC SL ST CU CH FS'.split()
def one(a):
    k,p=a; d=pd.read_csv(p,sep='\t',usecols=lambda c:c in N+C,low_memory=False); y=p.split('pitches-')[1][:4]+k
    for c in N:
        if c in d: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['y']=y; d['ev']=d.events.fillna(''); d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'}); return d
def read(x):
    L=[(str(i),f) for i,p in enumerate(x.split(',')) for f in sorted(glob.glob(p+'/pitches-*.gz'))]
    with Pool(4) as P: return pd.concat(P.map(one,L),ignore_index=True)
def sw(d): return d.description.isin(['swinging_strike','swinging_strike_blocked','foul','foul_tip','hit_into_play'])
def line(n,d):
    pa=d[(d.ev!='')&(d.ev!='truncated_pa')]; g=d.drop_duplicates(['y','game_pk']).shape[0]*2; e=pa.ev; k=len(pa); s=e.isin(['strikeout','strikeout_double_play']).sum(); w=(e=='walk').sum(); h=(e=='hit_by_pitch').sum(); full=pa.on_1b.notna()&pa.on_2b.notna()&pa.on_3b.notna(); r=(d.post_bat_score-d.bat_score).clip(lower=0).sum()/g if 'post_bat_score' in d and 'bat_score' in d and d.post_bat_score.notna().any() else np.nan
    hr=(e=='home_run').sum(); ab=k-w-h-e.isin(['sac_fly','sac_bunt','catcher_interf','intent_walk','sac_fly_double_play']).sum(); H=e.isin(['single','double','triple','home_run']).sum()
    same=pa.stand==pa.p_throws; hs=(e=='hit_by_pitch'); print('%-7s team-games %d | runs %.2f HR %.3f | K %.2f BB %.2f HBP %.2f %% | AVG %.3f | pitches a batter %.2f | BB bases full %.1f | HBP same / other %.2f / %.2f = %.2f'%(n,g,r,hr/g,100*s/k,100*w/k,100*h/k,H/ab,len(d)/k,100*(e[full]=='walk').mean(),100*hs[same].mean(),100*hs[~same].mean(),hs[same].mean()/hs[~same].mean()))
    return pa
if __name__=='__main__':
    S=[(a.split('=')[0],read(a.split('=')[1])) for a in sys.argv[1:]]
    for n,d in S: line(n,d)
    for n,d in S: d['sw']=sw(d); d['wh']=d.description.isin(['swinging_strike','swinging_strike_blocked','foul_tip']); d['in']=(d.plate_x.abs()<=.83)&d.plate_z.between(1.6,3.4); d['e']=np.hypot((d.plate_x.abs()-.83).clip(lower=0),np.maximum(1.6-d.plate_z,d.plate_z-3.4).clip(lower=0)); d['st']=d.description.isin(['called_strike'])
    print('swing % in the zone, chase %, chase within .33 ft / .33-1 / past 1; whiff per swing in, out; called strike per take out within .33')
    for n,d in S:
        o=d[~d['in']]; b=[o.e<=.33,(o.e>.33)&(o.e<=1),o.e>1]; print('  %-7s %.1f %.1f | %s | whiff %.1f %.1f'%(n,100*d.sw[d['in']].mean(),100*o.sw.mean(),' '.join('%.1f (%.1f%% of pitches)'%(100*o.sw[x].mean(),100*x.sum()/len(d)) for x in b),100*d.wh[d['in']&d.sw].mean(),100*o.wh[o.sw].mean()))
    print('by type: chase % / whiff per swing in / out')
    for n,d in S: print('  %-7s'%n,' '.join('%s %.0f/%.0f/%.0f'%(t,100*q.sw[~q['in']].mean(),100*q.wh[q['in']&q.sw].mean(),100*q.wh[~q['in']&q.sw].mean()) for t in T for q in [d[d.t==t]]))
    print('by count: share of pitches that end as balls; batters who pass through, %')
    for n,d in S: d['B']=d.description.isin(['ball','blocked_ball','hit_by_pitch','pitchout']); k=d.drop_duplicates(['y','game_pk','at_bat_number']).shape[0]; g=d[(d.balls<4)&(d.strikes<3)].groupby(['balls','strikes']); print('  %-7s'%n,' '.join('%d-%d %.1f'%(*i,100*v) for i,v in g.B.mean().items())); print('         ',' '.join('%d-%d %.1f'%(*i,100*len(q.drop_duplicates(['y','game_pk','at_bat_number']))/k) for i,q in g))
    print('pitchers, 200+ batters: walk % true sd, 5th 50th 95th; strikeouts the same; zone share')
    for n,d in S:
        pa=d[d.ev!='']; g=pa.groupby(['y','pitcher']).ev.agg(n='size',w=lambda x:(x=='walk').mean(),k=lambda x:x.str.startswith('strikeout').mean()); m=200 if len(g[g.n>=200])>50 else 80; g=g[g.n>=m]; f=lambda c:'%.2f (%s)'%(100*np.sqrt(max(0,g[c].var()-(g[c]*(1-g[c])/g.n).mean())),' '.join('%.1f'%(100*v) for v in g[c].quantile([.05,.5,.95]))); print('  %-7s %d walks %s strikeouts %s'%(n,len(g),f('w'),f('k')))
