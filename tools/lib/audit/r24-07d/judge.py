# 547d part 4: what rides on speed, an arm less t1 on the same seeds, with the error from seed to seed.   python3 -W ignore judge.py ARM ..   (MLB 2024-26 beside)
import sys,os,numpy as np,pandas as pd
from frame import one
KD=['FF','SI','FC','SL','ST','CU','CH','FS']; S=(104,105,106,107)
def read(d):
    D=d.description.astype(str); sw=D.str.contains('swinging|foul|hit_into_play')&~D.str.contains('bunt'); tip=D=='foul_tip'; mi=D.str.contains('swinging')|tip; o={}
    o['misses all']=100*(mi&sw).sum()/sw.sum()
    for i,k in enumerate(KD): q=(d.k==i); o['misses '+k]=100*(mi&sw&q).sum()/(sw&q).sum()
    o['fouls, of touched']=100*(D.str.startswith('foul')&sw&~tip).sum()/(sw&~mi).sum()
    e=d[d.events.notna()]; ev=e.events.astype(str); pa=~ev.isin(['truncated_pa','pickoff_1b','pickoff_2b','pickoff_3b','caught_stealing_2b','caught_stealing_3b','caught_stealing_home']); n=pa.sum(); g=d.groupby('yr').game_pk.nunique().sum()*2
    o['strikeouts %']=100*ev.str.contains('strikeout').sum()/n; o['walks %']=100*ev.isin(['walk','intent_walk']).sum()/n; o['homers a team game']=(ev=='home_run').sum()/g
    x=pd.to_numeric(d.launch_speed[D.str.contains('hit_into_play')],errors='coerce').dropna(); o['exit speed']=x.mean(); o['exit speed 90th']=x.quantile(.9); h=ev.isin(['single','double','triple']).sum(); bip=n-ev.str.contains('strikeout').sum()-ev.isin(['walk','intent_walk','hit_by_pitch','home_run']).sum(); o['babip']=h/bip
    o['pitches a batter']=len(d)/n; f=d[d.k==0]; o['FF mph']=f.v.mean()
    if 'post_bat_score' in d: o['runs a team game']=(d.post_bat_score-d.bat_score).sum()/g
    return o
def rows(a):
    p='/root/w/v/j-%s.pkl'%a
    if os.path.exists(p): return pd.read_pickle(p)
    r=pd.DataFrame({s:read(one('/root/w/v/%s-%d/pitches-*.tsv.gz'%(a,s),s)) for s in S}); r.to_pickle(p); return r
if __name__=='__main__':
    b=rows('t1'); m=pd.Series(read(pd.read_pickle('/root/w/v/f-mlb.pkl'))); T=pd.DataFrame({'MLB':m,'t1':b.mean(axis=1)}).round(3).reindex(list(b.index))
    for a in sys.argv[1:]: q=rows(a)-b; T[a]=pd.Series(['%+.3f (%.3f)'%(x,y) for x,y in zip(q.mean(axis=1),q.std(axis=1)/2)],index=q.index)
    print(T.to_string())
