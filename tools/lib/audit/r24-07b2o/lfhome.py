# 7b2o part 5: left field, hits in the air, runners put out at home, by who ran and the hit; MLB beside ours.
# Written after out/three.txt was seen. python3 -I -W ignore lfhome.py > out/lfhome.txt
import pandas as pd,numpy as np
x=pd.read_pickle('/root/w/x.pkl'); A=pd.read_pickle('/root/w/outs.pkl'); R=pd.read_pickle('/root/w/o.pkl')
G=x.game_pk.nunique(); GO=(R.e=='end').sum(); f,fo=2430/G,2430/GO; air=['line_drive','fly_ball','popup']
print('MLB, a league-season; put out at home on hits in the air, by first fielder, runner, hit and hands')
q=A[(A['at']==4)&(A.who!='B')&A.bb.isin(air)&A.of]; print(q.groupby(['f','who','ev',q.n.clip(upper=4)]).size().mul(f).round(1).unstack().fillna(0).to_string())
print('ours (hbf): code, fielder, runner; rn is where each runner ended (0 out). An out here is a runner put out anywhere; the base is not split')
o=R[R.x.notna()&R.code.isin(['1B','2B','3B'])&R.bb.isin(['line','fly','popup'])&R.fd.isin(['LF','CF','RF'])]
for i in (2,1):
    m=np.array([isinstance(r,list) and r[i-1]==0 for r in o.rn]); print('runner from',i); print(o[m].groupby(['fd','code']).size().mul(fo).round(1).unstack().fillna(0).to_string())
print('MLB the same (any base)')
q=A[(A.who!='B')&A.bb.isin(air)&A.of]
for i in '21': print('runner from',i); print(q[q.who==i].groupby(['f','ev']).size().mul(f).round(1).unstack().fillna(0).to_string())
