# 7b2o part 1 and 2: every plate appearance as one row: its words with names out and positions kept (t), each runner's end from his own words, the bases, outs and runs before and after. Writes /root/w/x.pkl and /root/w/re.pkl.   python3 -I -W ignore extract.py   (after words.py)
import pandas as pd,numpy as np,re,sys,importlib.util as iu
from concurrent.futures import ProcessPoolExecutor as Pool
s=iu.spec_from_file_location('ph',__file__.replace('extract.py','phrases_lib.py')); L=iu.module_from_spec(s); s.loader.exec_module(L)
def rows(q):
    d,nm=q; o=[]
    for r in d.itertuples(index=False):
        t,who=L.code(r.des,{k:nm.get(int(v)) for k,v in (('B',r.batter),('1',r.on_1b),('2',r.on_2b),('3',r.on_3b)) if v==v})
        o.append((t,)+L.ends(t,who))
    return pd.DataFrame(o,columns='t eB e1 e2 e3 aB a1 a2 a3'.split(),index=d.index)
if __name__=='__main__':
    p=pd.read_pickle('/root/w/pitches.pkl'); a=pd.read_pickle('/root/w/pa.pkl')
    occ=lambda d:d.on_1b.notna()*1+d.on_2b.notna()*2+d.on_3b.notna()*4
    a['occ']=occ(a); f=p.drop_duplicates(['game_pk','at_bat_number'],keep='first').reset_index(drop=True); f['occ']=occ(f)
    assert (f.at_bat_number.values==a.at_bat_number.values).all()
    a['occ0']=f.occ; a['outs0']=f.outs_when_up; a['score0']=f.bat_score
    h=a.game_pk.astype(str)+a.inning.astype(str)+a.inning_topbot; same=(h==h.shift(-1)).values
    a['occ2']=np.where(same,a.occ0.shift(-1).fillna(0),0).astype(int); a['outs2']=np.where(same,a.outs0.shift(-1).fillna(3),3).astype(int); a['last']=~same
    a['runs']=(np.where(same,a.score0.shift(-1).fillna(0),a.post_bat_score)-a.bat_score).astype(int)
    # the last half of a game won by the home side ends without three outs: left out of the run table and of every price
    g=a.groupby('game_pk').inning.transform('max'); a['cut']=(a.inning==g)&(a.inning_topbot=='Bot')
    ok=(a.inning<=9)&~a.cut; a['end']=a.groupby(h).post_bat_score.transform('max'); q=a[ok]
    T=(q.end-q.score0).groupby([q.occ0,q.outs0]).mean(); RE=np.zeros((8,4)); 
    for (i,j),v in T.items(): RE[int(i),int(j)]=v
    pd.to_pickle(RE,'/root/w/re.pkl'); print('run table (rows none,1,2,12,3,13,23,123; none, one, two out)'); print(RE[:,:3].round(3))
    I=lambda c:a[c].astype(int).values
    a['w']=a.runs+RE[I('occ2'),I('outs2')]-RE[I('occ'),I('outs_when_up')]; a.loc[~ok,'w']=np.nan
    nm=a.drop_duplicates('batter').set_index('batter').player_name.map(lambda s:L.bare(' '.join(reversed([x.strip() for x in s.split(',',1)])))).to_dict()
    k=np.array_split(a.index.values,16)
    with Pool(4) as pool: R=pd.concat(pool.map(rows,[(a.loc[i,['des','batter','on_1b','on_2b','on_3b']],nm) for i in k]))
    a=a.join(R); a.to_pickle('/root/w/x.pkl'); print(len(a),'mean price by event'); print(a.groupby('events').w.agg(['size','mean']).round(3).to_string())
