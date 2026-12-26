# MLB's own fair balls of 2024 to 2026 (not in Denver, no bunts) for toss25.js: SCR/m/balls.f32 and .pkl.   SCR=.. python3 -I balls25.py [LOW HIGH MINEV]
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']; b=pd.read_pickle(S+'/m/bip.pkl'); lo,hi,me=[float(x) for x in (sys.argv[1:4] or (-90,91,0))]
b=b[~b.bunt&(b.home_team!='COL')&b.launch_speed.notna()&b.launch_angle.between(lo,hi)&b.launch_speed.ge(me)&b.hc_x.notna()&(b.pull.abs()<45)].reset_index(drop=True); aa=b.attack_angle.where(b.attack_angle.between(-30,50)).fillna(4+.3*b.launch_angle)
n=sys.argv[4] if len(sys.argv)>4 else 'balls'; np.column_stack([b.launch_speed,b.launch_angle,b.pull,aa,b.stand=='L']).astype('<f4').tofile(S+f'/m/{n}.f32'); b.to_pickle(S+f'/m/{n}.pkl'); print(len(b))
