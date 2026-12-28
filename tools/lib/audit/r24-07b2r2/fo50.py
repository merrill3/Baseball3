# 7b2r2 (550): force outs and choices a team-game by outs and by who is on, MLB beside our arms.   python3 -W ignore fo50.py DIR "SEEDS" ARM ..
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r'); import pandas as pd,numpy as np,dp49; from multiprocessing import Pool
D=sys.argv[1]; S=[int(s) for s in sys.argv[2].split()]; A=sys.argv[3:]
def one(j):
    a,s=j; d=dp49.load(sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%s if a=='MLB' else '%s/%s-%d/pitches-*'%(D,a,s)))); g=2*d.game_pk.nunique(); e=d.groupby(['game_pk','at_bat_number']).tail(1); f=e[e.events.isin(['force_out','fielders_choice_out','fielders_choice'])]; oc=f.on_1b.notna()*1+f.on_2b.notna()*2+f.on_3b.notna()*4; return a,g,f.groupby([f.outs_when_up,oc.map({1:'1',3:'12',5:'13',7:'123'}).fillna('no man on first')]).size()
with Pool(3) as P: W=P.map(one,[('MLB',y) for y in (2024,2025,2026)]+[(a,s) for a in A for s in S])
R=pd.DataFrame({a:sum((w[2] for w in W if w[0]==a),start=pd.Series(0,index=W[0][2].index)).div(sum(w[1] for w in W if w[0]==a)) for a in ['MLB']+A}); print('force outs a team-game: outs, men on'); print(R.round(3).to_string()); print(R.groupby(level=0).sum().round(3).to_string())
