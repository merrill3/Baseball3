# MLB's pitch mix by season, 2021-26 (caches v3 and v2): the league's, by batter's side, and by count. python3 -I mix-years.py
import pandas as pd,glob,numpy as np
c=['game_date','pitch_type','stand','p_throws','balls','strikes']; T=['FF','SI','FC','SL','ST','CU','CH','FS']; o=[]
for f in sorted(glob.glob('/root/b3-audit/cache-v3/pitches-20*.tsv.gz')+glob.glob('/root/b3-audit/cache/pitches-20*.tsv.gz')):
  d=pd.read_csv(f,sep='\t',usecols=c); d['t']=d.pitch_type.replace({'KC':'CU','SV':'CU','FO':'FS'}); d=d[d.t.isin(T)]
  d['y']=d.game_date.str[:4]; d['side']=np.where(d.stand==d.p_throws,'same','opp'); o.append(d.groupby(['y','side','balls','strikes','t']).size())
n=pd.concat(o).groupby(level=[0,1,2,3,4]).sum()
def sh(k): x=n.groupby(level=k+['t']).sum().unstack(fill_value=0)[T]; return x.div(x.sum(axis=1),axis=0)*100
print(n.groupby(level='y').sum().to_string()); print(sh(['y']).round(1).to_string()); print(sh(['side','y']).round(1).to_string())
r=np.log(sh(['side','y']).loc['opp']/sh(['side','y']).loc['same']); print('log(opp/same) by year'); print(r.round(2).to_string())
a=sh(['balls','strikes','y'])
for k in ((0,0),(0,2),(2,0),(3,2)): print(k); print((a.loc[k]).round(1).to_string())
