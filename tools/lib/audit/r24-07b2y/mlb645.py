# 7b2y: every ball in play of MLB's 2024 to 2026, a row a ball: the words coded (names out), each runner's end, Retrosheet's code for the same ball, Savant's speed, angle and place, who played where, the batter's time to first. Writes /root/w/m645.pkl and the run table /root/w/re645.pkl.
#   python3 -I -W ignore mlb645.py    (after ../r24-07b2f/fetch.sh bip, ../r24-07b2o/retro.py, the sprint files)      the join is 644's (r24-07b2x/mlb644.py)
import pandas as pd,numpy as np,glob,os,importlib.util as iu
from concurrent.futures import ProcessPoolExecutor as Pool
H=os.path.dirname(os.path.abspath(__file__))
def mod(n,f):
    s=iu.spec_from_file_location(n,H+'/../'+f); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
L=mod('L','r24-07b2o/phrases_lib.py'); W=mod('W','r24-07b2w/mlb638.py')
C='game_pk game_date home_team at_bat_number inning inning_topbot on_1b on_2b on_3b outs_when_up balls strikes events des game_type batter pitcher player_name stand p_throws bb_type hc_x hc_y hit_distance_sc launch_speed launch_angle hit_location if_fielding_alignment post_bat_score bat_score'.split()+['fielder_%d'%i for i in range(2,10)]
def rd(f): return pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig')
def words(q):
    d,nm=q; o=[]
    for r in d.itertuples(index=False):
        t,who=L.code(r.des,{k:nm.get(int(v)) for k,v in (('B',r.batter),('1',r.on_1b),('2',r.on_2b),('3',r.on_3b)) if v==v}); o.append((t,)+L.ends(t,who))
    return pd.DataFrame(o,columns='t eB e1 e2 e3 aB a1 a2 a3'.split(),index=d.index)
def table(R):   # the runs to the end of the half from each state, innings to the ninth, the home side's last half out
    R=R[(R.type=='regular')&(R.inn<=9)].copy(); g=R.groupby('gid').inn.transform('max'); R=R[~((R.inn==g)&(R.half==1))]
    R['rest']=R.runs[::-1].groupby([R.gid,R.inn,R.half]).cumsum()[::-1]; T=R.groupby(['occ','outs']).rest.mean(); E=np.zeros((8,4))
    for (i,j),v in T.items():
        if j<3: E[int(i),int(j)]=v
    return E
if __name__=='__main__':
    with Pool(4) as p: b=pd.concat(p.map(rd,sorted(glob.glob('/root/w/bip/bip-*.csv')))).drop_duplicates(['game_pk','at_bat_number'])
    b=b[(b.game_type=='R')&(b.events!='catcher_interf')].sort_values(['game_pk','at_bat_number']).reset_index(drop=True)
    b['h']=(b.inning_topbot=='Bot')*1; b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b['k']=b.groupby(['game_pk','inning','h']).cumcount(); b['y']=b.game_date.str[:4].astype(int)
    b['des']=b.des.fillna('').map(L.bare).str.replace(r'\s+',' ',regex=True).str.strip()
    A=pd.read_pickle('/root/w/retro.pkl'); RE=table(A); pd.to_pickle(RE,'/root/w/re645.pkl'); print('run table (rows none,1,2,12,3,13,23,123; none, one, two out)'); print(RE[:,:3].round(3))
    A=A[A.type=='regular'].copy(); A['w']=A.runs+RE[A.occ2.values*(A.outs2.values<3),A.outs2.values.clip(0,3)]-RE[A.occ.values,A.outs.values]
    e=A.ev.str.replace(r'[!?#]','',regex=True); p=e.str.match(r'(?:\d|FC|E\d|S(?!B)|D(?!I)|T|H(?!P))')&~e.str.match(r'FLE|\d*E\d/TH$'); R=A[p].copy(); R['home']=R.home.map(lambda t:W.TEAM.get(t,t)); R['date']=R.gid.str[3:7]+'-'+R.gid.str[7:9]+'-'+R.gid.str[9:11]; R['k']=R.groupby(['gid','inn','half']).cumcount()
    S={g:x.set_index(['inning','h','k'])[['occ','outs_when_up']] for g,x in b.groupby('game_pk')}; D=b.drop_duplicates('game_pk').groupby(['game_date','home_team']).game_pk.apply(list).to_dict(); out=[]; lost=0
    for g,x in R.groupby('gid'):
        y=x.rename(columns={'inn':'inning','half':'h'}).set_index(['inning','h','k'])[['occ','outs','ev','ends','bend','runs','occ2','outs2','w']]; best=None
        for q in D.get((x.date.iloc[0],x.home.iloc[0]),[]):
            j=S[q].join(y,how='inner',rsuffix='_r'); a=(j.occ==j.occ_r)&(j.outs_when_up==j.outs)
            if best is None or a.mean()>best[0]: best=(a.mean(),q,j[a])
        if best is None or best[0]<.5: lost+=1; continue
        j=best[2].reset_index(); j['game_pk']=best[1]; out.append(j[['game_pk','inning','h','k','ev','ends','bend','runs','occ2','outs2','w']])
    n=len(b); b=b.merge(pd.concat(out),on=['game_pk','inning','h','k'],how='left'); print('balls in play',n,'with a code',b.ev.notna().sum(),'games lost',lost,'games',b.groupby('y').game_pk.nunique().to_dict())
    nm=b.drop_duplicates('batter').set_index('batter').player_name.map(lambda s:L.bare(' '.join(reversed([x.strip() for x in s.split(',',1)])))).to_dict()
    with Pool(4) as pool: b=b.join(pd.concat(pool.map(words,[(b.loc[i,['des','batter','on_1b','on_2b','on_3b']],nm) for i in np.array_split(b.index.values,16)])))
    s=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y)[['player_id','y','hp_to_1b','sprint_speed']] for y in (2024,2025,2026)]).rename(columns={'player_id':'batter'}).drop_duplicates(['batter','y']); b=b.merge(s,on=['batter','y'],how='left')
    b['x']=2.495671*(b.hc_x-125.42); b['yy']=2.495671*(198.27-b.hc_y); b['bunt']=b.t.str.contains(r'\bbunt')|b.ev.fillna('').str.contains(r'/B(?:G|P|L|F|\b)|/SH')
    b.drop(columns=['des','player_name']).to_pickle('/root/w/m645.pkl'); print(len(b),'bunts',b.bunt.sum(),'no time to first',b.hp_to_1b.isna().mean().round(3))
