# 7b2h2 (557): doubles and triples a team-game by launch and by direction (degrees to the pull side or not don't matter here: from center), MLB 2024-26, base, build. Montreal's games and Denver's out.   python3 -W ignore extra.py "SEEDS" ARM ..
import sys,glob,pandas as pd,numpy as np; from multiprocessing import Pool
C='game_pk home_team events inplay bunt launch_angle launch_speed hc_x hc_y spray'.split(); LA=[-90,10,14,20,28,45,91]; DR=[0,12,24,38,60]
def one(j):
    a,s=j; P=glob.glob('/root/b3-audit/ruled/pitches-%s-*'%s) if a=='MLB' else glob.glob('/root/w/r8/%s-%s/pitches-*'%(a,s)); d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for p in P]); d=d[~d.home_team.isin(['MTL','COL','DEN'])]; g=2*d.game_pk.nunique(); d=d[(d.inplay==1)&(d.bunt!=1)]; x=np.degrees(np.arctan2(pd.to_numeric(d.hc_x,errors='coerce')-126,205-pd.to_numeric(d.hc_y,errors='coerce'))).abs(); x=x if a=='MLB' else pd.to_numeric(d.spray,errors='coerce').abs(); l=pd.cut(d.launch_angle,LA,labels=False,right=False); r=pd.cut(x,DR,labels=False,right=False)
    return a,[1000*((d.events==e)&(l==i)&(r==k)).sum()/g for e in ('double','triple') for i in range(6) for k in range(4)]+[1000*((l==i)&(r==k)).sum()/g for i in range(6) for k in range(4)]
if __name__=='__main__':
    S=sys.argv[1].split(); A=sys.argv[2:]
    with Pool(4) as P: R=P.map(one,[('MLB',y) for y in (2024,2025,2026)]+[(a,s) for a in A for s in S],chunksize=1)
    V={a:np.mean([v for n,v in R if n==a],0).reshape(3,6,4) for a in ['MLB']+A}
    for e,t in enumerate(('doubles','triples','balls in play')):
        print('%s of 1,000 team-games, by launch (rows) and degrees from center %s; then all'%(t,DR[:-1]))
        for i in range(6): print('  %3d to %3d: '%(LA[i],LA[i+1])+' | '.join('%-3s %s = %4.0f'%(a,' '.join('%4.0f'%x for x in V[a][e,i]),V[a][e,i].sum()) for a in V))
        print('  all        '+' | '.join('%-3s %s = %4.0f'%(a,' '.join('%4.0f'%x for x in V[a][e].sum(0)),V[a][e].sum()) for a in V))
