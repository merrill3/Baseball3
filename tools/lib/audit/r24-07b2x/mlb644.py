# 7b2x: MLB's balls caught in the air with a man on and under two out, a row a ball: the words' kind and who caught it, each runner's end, the codes beside, Savant's angle and speed. Writes /root/w/m644.pkl.
#   python3 -I -W ignore mlb644.py    (after ../r24-07b2f/fetch.sh bip, ../r24-07b2o/retro.py)
import pandas as pd,numpy as np,re,glob,os,importlib.util as iu
from concurrent.futures import ProcessPoolExecutor as Pool
H=os.path.dirname(os.path.abspath(__file__))
def mod(n,f):
    s=iu.spec_from_file_location(n,H+'/../'+f); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
L=mod('L','r24-07b2o/phrases_lib.py'); W=mod('W','r24-07b2w/mlb638.py')
C='game_pk game_date home_team at_bat_number inning inning_topbot on_1b on_2b on_3b outs_when_up balls strikes events des game_type batter player_name stand p_throws bb_type hc_x hc_y hit_distance_sc launch_speed launch_angle hit_location if_fielding_alignment fielder_3 fielder_4 fielder_5 fielder_6'.split()
def words(q):
    d,nm=q; o=[]
    for r in d.itertuples(index=False):
        t,who=L.code(r.des,{k:nm.get(int(v)) for k,v in (('B',r.batter),('1',r.on_1b),('2',r.on_2b),('3',r.on_3b)) if v==v}); o.append((t,)+L.ends(t,who))
    return pd.DataFrame(o,columns='t eB e1 e2 e3 aB a1 a2 a3'.split(),index=d.index)
if __name__=='__main__':
    b=pd.concat([pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig') for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))]).drop_duplicates(['game_pk','at_bat_number'])
    b=b[(b.game_type=='R')&(b.events!='catcher_interf')].sort_values(['game_pk','at_bat_number']).reset_index(drop=True)
    b['h']=(b.inning_topbot=='Bot')*1; b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b['k']=b.groupby(['game_pk','inning','h']).cumcount(); b['y']=b.game_date.str[:4].astype(int)
    b['des']=b.des.fillna('').map(L.bare).str.replace(r'\s+',' ',regex=True).str.strip()
    # the codes: the k-th ball in play of a half is the k-th in both, checked by bases and outs (bunts.py's way)
    R=pd.read_pickle('/root/w/retro.pkl'); R=R[R.type=='regular'].copy(); e=R.ev.str.replace(r'[!?#]','',regex=True)
    p=e.str.match(r'(?:\d|FC|E\d|S(?!B)|D(?!I)|T|H(?!P))')&~e.str.match(r'FLE|\d*E\d/TH$'); R=R[p].copy(); R['home']=R.home.map(lambda t:W.TEAM.get(t,t)); R['date']=R.gid.str[3:7]+'-'+R.gid.str[7:9]+'-'+R.gid.str[9:11]; R['k']=R.groupby(['gid','inn','half']).cumcount()
    S={g:x.set_index(['inning','h','k'])[['occ','outs_when_up']] for g,x in b.groupby('game_pk')}; D=b.drop_duplicates('game_pk').groupby(['game_date','home_team']).game_pk.apply(list).to_dict(); out=[]; lost=0
    for g,x in R.groupby('gid'):
        y=x.rename(columns={'inn':'inning','half':'h'}).set_index(['inning','h','k'])[['occ','outs','ev','ends','bend','pit']]; best=None
        for q in D.get((x.date.iloc[0],x.home.iloc[0]),[]):
            j=S[q].join(y,how='inner',rsuffix='_r'); a=(j.occ==j.occ_r)&(j.outs_when_up==j.outs)
            if best is None or a.mean()>best[0]: best=(a.mean(),q,j[a])
        if best is None or best[0]<.5: lost+=1; continue
        j=best[2].reset_index(); j['game_pk']=best[1]; out.append(j[['game_pk','inning','h','k','ev','ends','bend','pit']])
    n=len(b); b=b.merge(pd.concat(out),on=['game_pk','inning','h','k'],how='left'); print('balls in play',n,'with a code',b.ev.notna().sum(),'games lost',lost)
    nm=b.drop_duplicates('batter').set_index('batter').player_name.map(lambda s:L.bare(' '.join(reversed([x.strip() for x in s.split(',',1)])))).to_dict()
    a=b[(b.occ>0)&(b.outs_when_up<2)]; a=a[a.des.str.contains(r'lines|flies|pops|sacrifice|doubled off|out on a',regex=True)|a.ev.fillna('').str.contains(r'/[LFP]')].reset_index(drop=True)
    with Pool(4) as pool: a=a.join(pd.concat(pool.map(words,[(a.loc[i,['des','batter','on_1b','on_2b','on_3b']],nm) for i in np.array_split(a.index.values,16)])))
    a['x']=2.495671*(a.hc_x-125.42); a['yy']=2.495671*(198.27-a.hc_y); a.drop(columns=['des','player_name']).to_pickle('/root/w/m644.pkl'); print(len(a)); print(a.events.value_counts().to_dict())
