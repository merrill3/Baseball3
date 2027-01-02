# 7b2q13: runs a team-game, double plays and balls in play a game, by season.   python3 -I -W ignore game759.py joined4 joined4n plan759 nohold > out/game.txt
import sys,glob,pandas as pd,numpy as np
from multiprocessing import Pool
def one(a):
    arm,s=a; d=pd.concat([pd.read_csv(f,sep='\t',usecols='game_pk at_bat_number inning inning_topbot events bat_score post_bat_score inplay outs_when_up on_3b'.split(),low_memory=False) for f in sorted(glob.glob('/root/w/n738/%s-%d/pitches-*.tsv.gz'%(arm,s)))]); g=d.game_pk.nunique(); e=d.events.fillna('').astype(str)
    return arm,s,(d.post_bat_score-d.bat_score).clip(lower=0).sum()/g/2,e.str.contains('double_play').sum()/g,d.inplay.sum()/g
if __name__=='__main__':
    A=sys.argv[1:]
    with Pool(3) as P: R=P.map(one,[(a,s) for a in A for s in (631,632,633,634)])
    T=pd.DataFrame(R,columns='arm s runs dp bip'.split()).set_index('arm')
    for c in ('runs','dp','bip'):
        print({'runs':'runs a team-game','dp':'double plays a game','bip':'balls in play a game'}[c])
        for a in A: v=T.loc[a][c].values; print('  %-9s %.3f (%.3f) [%s]'%(a,v.mean(),v.std(ddof=1)/2,' '.join('%.2f'%x for x in v)))
        for a,b in (('plan759','joined4'),('plan759','joined4n'),('nohold','plan759'),('joined4','joined4n')):
            if a in A and b in A: x,y=T.loc[a][c].values,T.loc[b][c].values; print('  %s less %s %+.3f (%.3f)'%(a,b,x.mean()-y.mean(),np.hypot(x.std(ddof=1),y.std(ddof=1))/2))
