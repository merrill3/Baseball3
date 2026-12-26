# Where our homers a team-game go missing: balls in play, their exit speeds and launches, their direction, or the homers those same balls give.   homers.py HE.pkl NAME=DIR,DIR ..
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24arch'); import numpy as np,pandas as pd,homeedge as H; from multiprocessing import Pool
def prep(D,o):
    X=D[D.pa&D.launch_speed.notna()&D.launch_angle.notna()&~(D.k|D.ev.str.startswith(('walk','hit_by')))].copy(); s=X.spray.astype(float) if o else np.degrees(np.arctan2(X.hc_x.astype(float)-126.,205.-X.hc_y.astype(float))); X['p']=-s*np.where(X.stand=='R',1,-1); X=X[X.p.notna()]; X['h']=X.ev.eq('home_run')*1.
    X['e']=(np.clip(X.launch_speed.astype(float),60,115)//2.5).astype(int); X['l']=(np.clip(X.launch_angle.astype(float),0,59)//4).astype(int); X['d']=np.clip((X.p+45)//15,0,5).astype(int); return X,D.groupby(['game_pk','h']).ngroups,D
M,gm,D=prep(pd.read_pickle(sys.argv[1]),0); T1=M.groupby(['e','l']).h.mean(); T2=M.groupby(['e','l','d']).h.mean(); hf=lambda X:X[(X.launch_speed>=95)&X.launch_angle.between(20,45)]
def say(n,X,g,D): a=X.set_index(['e','l']).index.map(T1).fillna(0) if 0 else T1.reindex(pd.MultiIndex.from_frame(X[['e','l']])).fillna(0).values; b=T2.reindex(pd.MultiIndex.from_frame(X[['e','l','d']])); b=np.where(b.isna(),a,b); f=hf(X); print('%-6s'%n,'homers a team-game %.3f | balls in play a team-game %.2f | homers a ball in play x1000 %.1f; by MLB\'s table of exit speed and launch %.1f, with direction %.1f | hard flies (95+, 20 to 45) a ball %.1f %%, homers on them %.1f %%, by the table %.1f %%'%(D.ev.eq('home_run').sum()/g,len(X)/g,1000*X.h.mean(),1000*a.mean(),1000*b.mean(),100*len(f)/len(X),100*f.h.mean(),100*b[X.index.get_indexer(f.index)].mean()))
M=M.reset_index(drop=True); say('MLB',M,gm,D)
for x in sys.argv[2:]:
    n,x=x.split('=')
    with Pool(4) as P: O=pd.concat(P.map(H.one,[f for k in x.split(',') for f in sorted(glob.glob(k+'/pitches-*'))]),ignore_index=True)
    O['game_pk']=O.src+O.game_pk.astype(str); X,g,O=prep(O,1); say(n,X.reset_index(drop=True),g,O)
