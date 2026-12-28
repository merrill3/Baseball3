# 7b2h3 (563): the told rows on seasons of ours (play.sh, seeds 104 to 107), a team-game, each arm less the first seed by seed; Montreal's games out. After 557's seasons.py; MLB's column is 560's table (its files aren't in this container). Infield hits: low balls (under 10 degrees) a pitcher, catcher or infielder had that were hits. Lines: doubles and triples 35 degrees or more off the middle.   python3 -W ignore seasons.py "SEEDS" ARM ..
import sys,glob; SE=sys.argv[1].split(); AR=sys.argv[2:]; import numpy as np,pandas as pd; from multiprocessing import Pool
R_=[('runs',4.45),('singles',5.36),('doubles',1.578),('triples',.137),('homers',1.144),('double plays',.728),('strikeouts',8.41),('walks',3.09),('infield hits',.783),('through of 1,000 low balls',193.7),('pitcher of 1,000 low balls',69.2),('hits of 100 low balls',26.4),('doubles, launched under 10',.279),('doubles, launched under 10, down the lines',np.nan),('doubles, 10 up, down the lines',np.nan)]
FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split()
WHO,CODE,MTL=0,4,14   # columns of file.who; Montreal in B3.teams.list
def one(j):
    a,s=j; d=pd.concat([pd.read_csv(p,sep='\t',low_memory=False,usecols=['game_pk','inning_topbot','at_bat_number','pitch_number','events','home_team','post_bat_score']) for p in glob.glob('/root/w/r8/%s-%s/pitches-*'%(a,s))]); d=d[d.home_team!='MTL'].sort_values(['game_pk','at_bat_number','pitch_number']); g=2*d.game_pk.nunique()
    e=d.groupby(['game_pk','at_bat_number']).tail(1).events.fillna(''); n=lambda *x:e.isin(x).sum()/g
    f=pd.DataFrame(np.fromfile('/root/w/r8/%s-%s.fly'%(a,s),'f4').reshape(-1,24).astype('f8'),columns=FC); w=np.fromfile('/root/w/r8/%s-%s.who'%(a,s),'f4').reshape(-1,8).astype('f8'); assert len(f)==len(w); f['pos']=w[:,WHO]+1; f['code']=w[:,CODE]; f=f[(f.foul==0)&(f.park!=MTL)]
    lo=f.la<10; q=f[lo]; hit=q.code.between(8,10); D=f.code==9; ang=f.p.abs()>=35
    return a,s,[d.groupby(['game_pk','inning_topbot']).post_bat_score.max().mean(),n('single'),n('double'),n('triple'),n('home_run'),n('grounded_into_double_play','double_play','sac_fly_double_play','triple_play'),e.str.startswith('strikeout').sum()/g,n('walk'),(hit&(q.pos<7)).sum()/g,1000*(q.pos>=7).mean(),1000*(q.pos==1).mean(),100*hit.mean(),(D&lo).sum()/g,(D&lo&ang).sum()/g,(D&~lo&ang).sum()/g]
if __name__=='__main__':
    with Pool(4) as P: R=P.map(one,[(a,s) for a in AR for s in SE],chunksize=1)
    V={a:np.array([r[2] for r in R if r[0]==a]) for a in AR}; b=V[AR[0]]; print('seeds',*SE,'| a team-game: MLB (560\'s table), '+', '.join(AR)+' | less %s (error, seed to seed) by seed'%AR[0])
    for i,(r,m) in enumerate(R_): print('%-44s %7.3f '%(r,m)+' '.join('%8.3f'%V[a][:,i].mean() for a in AR)+''.join(' | %+.3f (%.3f) %s'%((V[a]-b)[:,i].mean(),(V[a]-b)[:,i].std(ddof=1)/len(SE)**.5,' '.join('%+.2f'%v for v in (V[a]-b)[:,i])) for a in AR[1:]))
