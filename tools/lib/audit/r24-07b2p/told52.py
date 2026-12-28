# 7b2p (552): what rides on speed (547d's judge.py rows and hits of 100 low balls), arms framed by frame52.py, each less the first, seed by seed.   python3 -W ignore told52.py BASE ARM ..   (MLB 2024-26 and 2026 beside, kept in /root/w/v/t-mlb.pkl)
import sys,os,numpy as np,pandas as pd; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07d'); from judge import read
def more(d):
    o=read(d); D=d.description.astype(str); q=d[D.str.contains('hit_into_play')&~D.str.contains('bunt')&(d.bunt!=1)]; e=q.events.astype(str); low=pd.to_numeric(q.launch_angle,errors='coerce')<10; l=low&(e!='home_run'); o['hits of 100 low balls']=100*e[l].isin(['single','double','triple']).mean()
    o.pop('fouls, of touched'); sw=D.str.contains('swinging|foul|hit_into_play')&~D.str.contains('bunt')&(d.bunt!=1); f=(sw&D.str.startswith('foul')&(D!='foul_tip')).sum(); o['fouls, of touched']=100*f/(f+len(q)); z=d.k.between(0,7); o['swings of 100 pitches']=100*sw.sum()/len(d)
    return o
if __name__=='__main__':
    p='/root/w/v/t-mlb.pkl'
    if os.path.exists(p): m=pd.read_pickle(p)
    else: x=pd.read_pickle('/root/w/v/f-mlb.pkl'); m=pd.DataFrame({'MLB':more(x),'MLB 26':more(x[x.yr==2026])}); m.to_pickle(p)
    R={}
    for a in sys.argv[1:]: d=pd.read_pickle('/root/w/v/f-%s.pkl'%a); R[a]=pd.DataFrame({s:more(g) for s,g in d.groupby('yr')})
    b=R[sys.argv[1]]; T=m.round(3).reindex(b.index)
    for a in R:
        q=R[a]-b; T[a]=['%.3f'%x for x in R[a].mean(axis=1)]
        if a!=sys.argv[1]: T[a+' less '+sys.argv[1]]=['%+.3f (%.3f)'%(x,y) for x,y in zip(q.mean(axis=1),q.std(axis=1)/len(b.columns)**.5)]
    print(T.to_string())
