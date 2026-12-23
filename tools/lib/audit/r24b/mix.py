# MLB's pitch mix 2024-26 beside the head's six seasons (r24b/out/seasons): by role, batter side, count; and the share of a pitcher's 1st..6th pitch
import pandas as pd,glob,json,numpy as np
R='/home/user/Baseball3/tools/lib/audit/r24b/out/seasons/'
c=['game_pk','game_date','at_bat_number','inning','pitcher','pitch_type','stand','p_throws','count']
d=pd.concat([pd.read_csv(f,sep='\t',usecols=c) for f in sorted(glob.glob('/root/b3-audit/cache/pitches-20*.tsv.gz'))])
d=d[d.pitch_type.notna()&~d.pitch_type.isin(['PO','UN','FA','EP','KN','CS','SC'])]
d['t']=d.pitch_type.replace({'KC':'CU','SV':'CU','FO':'FS'}); d['y']=d.game_date.str[:4]
T=['FF','SI','FC','SL','ST','CU','CH','FS']
a=d[['game_pk','inning','pitcher']][d.inning==1].drop_duplicates(); fs=d[d.inning==1].groupby(['game_pk','p_throws','pitcher'],sort=False).at_bat_number.min()
# the starter: the first pitcher of each half-inning-1 side is the one with the lowest at-bat among those pitching to it; approx: first-inning pitchers
d['sp']=pd.MultiIndex.from_frame(d[['game_pk','pitcher']]).isin(pd.MultiIndex.from_frame(a[['game_pk','pitcher']]))
sh=lambda x:(x.t.value_counts(normalize=True)*100).reindex(T).fillna(0)
d['side']=np.where(d.stand==d.p_throws,'same','opp')
M={'all':sh(d),'SP':sh(d[d.sp]),'RP':sh(d[~d.sp]),'same':sh(d[d.side=='same']),'opp':sh(d[d.side=='opp'])}
for y in ('2024','2025','2026'): M[y]=sh(d[d.y==y])
J=[json.load(open(R+f'head-{s}.json'))['types'] for s in range(104,110)]
B=[json.load(open(R+f'build-{s}.json'))['types'] for s in range(104,110)]
def eng(J,k): return pd.Series({t:np.mean([(j.get(t if k=='all' else t+'|'+k) or {}).get('usage') or 0 for j in J]) for t in T})
for k in ('all','SP','RP','same','opp'):
  print(k); print(pd.DataFrame({'MLB':M[k],'head':eng(J,k),'build':eng(B,k)}).T.round(1).to_string())
print(pd.DataFrame({y:M[y] for y in ('2024','2025','2026')}).T.round(1).to_string())
g=d.groupby(['count','t']).size().unstack(fill_value=0); print((g.div(g.sum(axis=1),axis=0)*100)[T].round(1).to_string())
u=d.groupby(['y','pitcher','t']).size().unstack(fill_value=0); n=u.sum(axis=1); u=u[n>=300]; s=np.sort(u.div(u.sum(axis=1),axis=0).values*100,axis=1)[:,::-1]
print('a pitcher\'s pitches ranked, mean %',s.mean(axis=0).round(1))
