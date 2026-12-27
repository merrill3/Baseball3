# Doubles, triples, homers a team-game with their errors (games drawn), by arm.   python3 dbl.py NAME=DIR,DIR ..
import sys,glob,numpy as np,pandas as pd; from multiprocessing import Pool
def one(p): d=pd.read_csv(p,sep='\t',usecols=['game_pk','events'],low_memory=False); return pd.DataFrame({k:(d.events==k).groupby(d.game_pk).sum()/2 for k in ('double','triple','home_run')})
for a in sys.argv[1:]:
    n,x=a.split('=')
    with Pool(4) as P: d=pd.concat(P.map(one,[p for q in x.split(',') for p in glob.glob(q+'/pitches-*')]))
    print('%-4s'%n,' '.join('%s %.4f ± %.4f'%(k,d[k].mean(),d[k].std()/len(d)**.5) for k in d))
