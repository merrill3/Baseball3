# Who is off in the 1st, again: 2021 to 2023 (years not looked at before), and home DHs against fielders 2024 to 2026 (state.md 525a).   python3 -I homewho2.py HE.pkl
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
def f(p): d=H.one(p); return None if d is None else d[d.pa][['game_pk','game_date','at_bat_number','pitch_number','inning','h','batter','pitcher','stand','p_throws','ev','k','w','home_team']].assign(y=lambda q:int(str(d.game_date.iloc[0])[:4]))
def res(P):
    P=P.sort_values(['game_pk','at_bat_number']).reset_index(drop=True); P['bf']=P.groupby(['game_pk','pitcher']).cumcount()+1; P['sp']=P.groupby(['game_pk','h']).pitcher.transform('first').eq(P.pitcher)
    for c,kb,kp in (('k',60,70),('w',250,300)):
        P[c]=P[c].astype(float); lg=P[c].mean(); g=lambda k,m:(P.groupby(['y',k])[c].transform('sum')+lg*m)/(P.groupby(['y',k])[c].transform('size')+m); b,p=g('batter',kb),g('pitcher',kp); o=(b/(1-b))*(p/(1-p))/(lg/(1-lg)) if c=='k' else 0; r=P[c]-(o/(1+o) if c=='k' else b+p-lg); P['r'+c]=r-r.groupby([P.stand,P.p_throws]).transform('mean')
    return P
def line(l,q): print('  %-22s'%l,' | '.join('%s k %+.1f (%.1f) w %+.0f (%.0f)'%(n,100*z.rk.mean(),100*z.rk.std()/len(z)**.5,1000*z.rw.mean(),1000*z.rw.std()/len(z)**.5) for n,z in (('visitors',q[q.h==0]),('home',q[q.h==1])) if len(z)))
if __name__=='__main__':
    with Pool(4) as Q: O=pd.concat(Q.map(f,sorted(glob.glob('/root/b3-audit/cache-v3/pitches-*'))))
    O=res(O); s=O[O.sp]; print('2021 to 2023',len(O),'against own level, starters by batters faced (standard error)'); [line('%d-%d'%(a,b),s[s.bf.between(a,b)]) for a,b in ((1,3),(4,5),(6,9),(10,12),(13,18),(19,27))]; [line('%d, batters 1-5'%y,s[(s.y==y)&(s.bf<=5)]) for y in (2021,2022,2023)]
    N=pd.read_pickle(sys.argv[1]); N=res(N[N.pa][['game_pk','game_date','at_bat_number','pitch_number','inning','h','batter','pitcher','stand','p_throws','ev','k','w','home_team','y']])
    d=pd.concat([pd.read_csv(p,usecols=['game_pk','at_bat_number']) for p in glob.glob('/root/b3-audit/dh/dh-*.csv')]).drop_duplicates(); print('DH rows',len(d)); N=N.merge(d.assign(dh=1),on=['game_pk','at_bat_number'],how='left'); q=N[(N.inning==1)&N.sp]; q=q.assign(rk=q.rk,dh=q.dh.fillna(0)); print('1st inning, 2024 to 2026'); line('DHs',q[q.dh==1]); line('fielders, batters 2-5',q[(q.dh==0)&q.bf.between(2,5)]); line('fielders, all',q[q.dh==0])
