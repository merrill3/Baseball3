# MLB's own fair balls (2024 to 2026, not in Denver) as a balls file: N of them; the direction off the bat found by mballs.js, so they come down where MLB's were fielded.   SCR=.. python3 -I mkballs.py N OUT LOW_LAUNCH
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']; b=pd.read_pickle(S+'/m/bip.pkl'); b=b[~b.bunt&(b.home_team!='COL')&b.launch_angle.ge(float(sys.argv[3]))&b.launch_speed.notna()&b.hc_x.notna()&(b.pull.abs()<45)]
b=b.sample(min(int(sys.argv[1]),len(b)),random_state=5).reset_index(drop=True); aa=b.attack_angle.where(b.attack_angle.between(-30,50)).fillna(4+.3*b.launch_angle)
np.column_stack([b.launch_speed,b.launch_angle,b.pull,aa,b.stand=='L']).astype('<f4').tofile(sys.argv[2]+'.in'); b.to_pickle(sys.argv[2]+'.pkl'); print(len(b))
