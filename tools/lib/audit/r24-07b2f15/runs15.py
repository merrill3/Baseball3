# 7b2f15 (677): runs a team a game, batting average and singles off the bat, by arm and season, from the season files.   python3 -I runs15.py ARM ..
import sys,glob,pandas as pd,numpy as np
from multiprocessing import Pool
def one(t):
    a,s=t; r=g=0; h=ab=0
    for f in glob.glob('/root/w/s15/%s-%d/pitches-*.tsv.gz'%(a,s)):
        d=pd.read_csv(f,sep='\t',usecols=['game_pk','bat_score','post_bat_score','events']); r+=(d.post_bat_score-d.bat_score).sum(); g+=d.game_pk.nunique(); h+=d.events.isin(['single','double','triple','home_run']).sum(); ab+=(d.events.notna()&(d.events!='')&~d.events.isin(['walk','hit_by_pitch','sac_fly','sac_bunt','intent_walk','catcher_interf'])).sum()
    return a,r/2/g,h/ab
if __name__=='__main__':
    with Pool(2) as p: R=p.map(one,[(a,s) for a in sys.argv[1:] for s in (631,632,633,634)])
    for a in sys.argv[1:]: x=np.array([r[1:] for r in R if r[0]==a]); print('%-4s runs a team-game %.3f (%s) | hits of 1,000 at-bats %.1f'%(a,x[:,0].mean(),' '.join('%.2f'%v for v in x[:,0]),1000*x[:,1].mean()))
