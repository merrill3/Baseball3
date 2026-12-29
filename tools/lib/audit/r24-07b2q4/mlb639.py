# 7b2q4 part 2: MLB's grounders to an infielder with a runner who isn't forced, one row a play, from Savant's search files (r24-07b2f/fetch.sh bip). Writes /root/w/m639.pkl. No play text or names leave /root/w.   python3 -I -W ignore mlb639.py
import pandas as pd,numpy as np,glob,re,importlib.util as iu,os
from concurrent.futures import ProcessPoolExecutor as Pool
s=iu.spec_from_file_location('ph',os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2o/phrases_lib.py'); L=iu.module_from_spec(s); s.loader.exec_module(L)
C='game_pk game_date at_bat_number pitch_number batter pitcher player_name events des stand home_team launch_speed launch_angle bb_type hc_x hc_y hit_location on_1b on_2b on_3b outs_when_up inning inning_topbot bat_score fld_score post_bat_score balls strikes game_type'.split()
def one(f): return pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig')
def rows(q):
    d,nm=q; o=[]
    for r in d.itertuples(index=False):
        des=re.sub(r'\s+',' ',L.bare(str(r.des))).strip()
        t,who=L.code(des,{k:nm.get(int(v)) for k,v in (('B',r.batter),('1',r.on_1b),('2',r.on_2b),('3',r.on_3b)) if v==v}); o.append((t,''.join(sorted(who)))+L.ends(t,who))
    return pd.DataFrame(o,columns='t has eB e1 e2 e3 aB a1 a2 a3'.split(),index=d.index)
if __name__=='__main__':
    with Pool(4) as p: d=pd.concat(p.map(one,sorted(glob.glob('/root/w/bip/bip-*.csv'))),ignore_index=True)
    d=d.drop_duplicates(['game_pk','at_bat_number']); d=d[d.game_type=='R'].reset_index(drop=True); d['y']=d.game_date.str[:4].astype(int); G=d.groupby('y').game_pk.nunique().to_dict(); print('balls in play',len(d),'games',G)
    nm=d.drop_duplicates('batter').set_index('batter').player_name.map(lambda s:L.bare(' '.join(reversed([x.strip() for x in s.split(',',1)])))).to_dict()
    on=lambda k:d[k].notna(); d['occ']=on('on_1b')*1+on('on_2b')*2+on('on_3b')*4
    q=d[d.occ.isin((2,4,5,6))&d.launch_angle.notna()&(d.launch_angle<=9)&d.hit_location.between(1,6)].copy(); print('low balls an infielder had, runner not forced',len(q),'| launch missing among such balls',(d.occ.isin((2,4,5,6))&d.launch_angle.isna()&d.hit_location.between(1,6)).sum())
    k=np.array_split(q.index.values,16)
    with Pool(4) as p: R=pd.concat(p.map(rows,[(q.loc[i,['des','batter','on_1b','on_2b','on_3b']],nm) for i in k]))
    q=q.join(R); w=q.t; q['bunt']=w.str.contains('bunt'); q['air']=w.str.contains(r'\b(?:lines|flies|pops|lined|flied|popped)\b')&~w.str.contains('ground'); q['err']=w.str.contains('error')
    q['hands']=w.str.split('. ',n=1,regex=False).str[0].str.count(r'(?: to )?<')
    q['dir']=np.degrees(np.arctan2(q.hc_x-125.42,198.27-q.hc_y)); q['ft']=2.4*np.hypot(q.hc_x-125.42,198.27-q.hc_y); q['diff']=q.fld_score-q.bat_score
    print('bunts',q.bunt.sum(),'air',q.air.sum()); q.to_pickle('/root/w/m639.pkl'); pd.to_pickle(G,'/root/w/g639.pkl')
    z=q[~q.bunt&~q.air]; print('kept',len(z)); print(z.events.value_counts().to_dict()); no=(z.occ>=4)&~z.has.str.contains('3'); print('man on third not named in the words (held, or unread name):',no.sum())
