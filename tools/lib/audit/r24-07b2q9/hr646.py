# 7b2q9: homers and runs a team-game, checks only: hbfw beside each arm (error of the pair).   python3 -I -W ignore hr646.py SEED .. > out/hr.txt
import sys,glob,pandas as pd,numpy as np; from multiprocessing import Pool
def one(j): e=pd.concat([pd.read_csv(f,sep='\t',usecols=['events','bat_score','post_bat_score','game_pk'],low_memory=False) for f in glob.glob('/root/w/r642/%s-%s/*.gz'%j)]); n=2*e.game_pk.nunique(); return (e.events=='home_run').sum()/n,(e.post_bat_score-e.bat_score).sum()/n
if __name__=='__main__':
    S=sys.argv[1:]; A=('hbfw','second3','second3s')
    with Pool(4) as p: W=dict(zip([(a,s) for a in A for s in S],p.map(one,[(a,s) for a in A for s in S],1)))
    for i,n in enumerate(('homers','runs')):
        v={a:np.array([W[a,s][i] for s in S]) for a in A}; print('%-7s a team-game: '%n+' | '.join('%s %.3f'%(a,v[a].mean())+('' if a=='hbfw' else ' (%+.3f, error %.3f)'%((v[a]-v['hbfw']).mean(),(v[a]-v['hbfw']).std(ddof=1)/len(S)**.5)) for a in A))
