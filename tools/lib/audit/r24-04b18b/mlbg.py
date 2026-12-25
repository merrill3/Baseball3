# MLB's grounders with who fielded them (Savant's descriptions, plays-get.sh's files), as one table: SCR/m/mlbg.pkl (state.md 508).   SCR=.. python3 mlbg.py 'DES_DIR/bip-2025*.csv' ..
#   off: degrees from the nearest infielder's average spot for that batter's side and runners (r24arch/data/mlb-spots.csv, all three seasons). loc: who fielded it (1 to 9). r: feet from home where it was fielded. Home is where hc.py finds it; OLDHOME=1 reads it as the older tools did.
import sys,os,glob,numpy as np,pandas as pd; H=__file__.rsplit('/',2)[0]; S=os.environ['SCR']
W=['game_pk','game_date','at_bat_number','events','des','hit_location','bb_type','on_1b','on_2b','on_3b','outs_when_up','stand','batter','launch_speed','launch_angle','hc_x','hc_y','home_team']
d=pd.concat([pd.read_csv(f,usecols=W,encoding='utf-8-sig') for a in sys.argv[1:] for f in sorted(glob.glob(a)) if os.path.getsize(f)>2000],ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
G=d.game_pk.nunique(); d['des']=d.des.fillna(''); d['bunt']=d.des.str.contains('bunt'); d=d[d.launch_speed.notna()&d.launch_angle.notna()&d.hc_x.notna()].rename(columns={'launch_speed':'ev','launch_angle':'la','hit_location':'loc'})
OLD=os.environ.get("OLDHOME"); x=(2.495*(d.hc_x-125.42) if OLD else 2.366*(d.hc_x-125.99)); y=(2.495*(198.27-d.hc_y) if OLD else 2.366*(205.67-d.hc_y)); d['a']=np.degrees(np.arctan2(x,y)); d['r']=np.hypot(x,y); d['pull']=d.a*np.where(d.stand=='R',-1,1); d['k']=d.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0).astype(int); d['err']=d.events.eq('field_error')
d['run']=np.where(d.on_1b.notna()&d.on_2b.isna()&d.on_3b.isna(),1,np.where(d.on_1b.isna()&d.on_2b.isna()&d.on_3b.isna(),0,27)); s=pd.read_csv(H+'/r24arch/data/mlb-spots.csv'); s=s[s.pos.isin(['1B','2B','3B','SS'])]; s=s.assign(w=s.n*s.degrees,q=s.n*s.feet).groupby(['bat_side','runners','pos'])[['n','w','q']].sum(); s['deg']=s.w/s.n
d['off']=99.; d['near']=''
for (b,ru,p),q in s.iterrows():
    m=((d.stand==b)&(d.run==ru)).values; o=(d.a-q.deg)*(1 if b=='L' else -1); z=m&(o.abs()<d.off.abs()).values; d.loc[z,'off']=o[z]; d.loc[z,'near']=p   # off: + is toward the pull side of the fielder
d['games']=G; d.drop(columns=['des']).to_pickle(S+'/m/mlbg.pkl'); print(len(d),'balls',G,'games',d.la.lt(10).sum(),'grounders'); print(d.events.value_counts().head(12).to_dict())
