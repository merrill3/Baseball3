import pandas as pd,glob
c=['game_pk','game_date','at_bat_number','pitcher','pitch_type','n_thruorder_pitcher','inning']
d=pd.concat([pd.read_csv(f,sep='\t',usecols=c) for f in sorted(glob.glob('/root/b3-audit/cache/pitches-20*.tsv.gz'))])
d['y']=d.game_date.str[:4]; d=d[~d.pitch_type.isin(['PO','UN','FA','EP','KN','CS'])&d.pitch_type.notna()]
d['t']=d.pitch_type.replace({'KC':'CU','SV':'CU','FO':'FS'})
first=d.sort_values(['game_pk','at_bat_number']).groupby(['game_pk','inning','pitcher']).size().reset_index()
f=d[d.inning==1].groupby(['game_pk','pitcher']).at_bat_number.min().reset_index()
# starter: a pitcher with first-inning batters in most of the games
g=d.groupby(['y','pitcher']).game_pk.nunique(); s=d[d.inning==1].groupby(['y','pitcher']).game_pk.nunique()
role=(s.reindex(g.index).fillna(0)/g).ge(.5).map({True:'SP',False:'RP'})
u=d.groupby(['y','pitcher','t']).size().unstack(fill_value=0); n=u.sum(axis=1); u=u[n>=300]; sh=u.div(u.sum(axis=1),axis=0)*100
r=role.reindex(sh.index)
for cut in (3,5,8,10):
  k=(sh>=cut).sum(axis=1)
  for R in ('SP','RP'):
    x=k[r==R]; print(cut,R,len(x),'mean %.2f'%x.mean(),(x.value_counts(normalize=True).sort_index()*100).round(0).to_dict())
print((d.groupby(['y','t']).size().unstack()/1).pipe(lambda x:x.div(x.sum(axis=1),axis=0)*100).round(1).to_string())
