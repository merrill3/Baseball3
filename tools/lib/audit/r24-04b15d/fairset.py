# MLB's tables with caught fouls counted as fouls (sim15d.py counts fair balls only): $SCR/fo beside $SCR.   SCR=.. python3 fairset.py
import os,numpy as np,pandas as pd
S=os.environ['SCR']; F=S+'/fo'; os.makedirs(F+'/m',exist_ok=True)
for x in os.listdir(S+'/m'):
    if x not in('sw.pkl','mt.pkl','curves.pkl','mdir.pkl') and not os.path.lexists(F+'/m/'+x): os.symlink(S+'/m/'+x,F+'/m/'+x)
if not os.path.lexists(F+'/pit'): os.symlink(S+'/pit',F+'/pit')
y=pd.read_pickle(S+'/m/sw.pkl'); a=np.degrees(np.arctan2(y.hc_x-126.,205.-y.hc_y)).abs(); c=(y.inplay==1)&(a>=45); print('caught fouls, share of balls in play %.4f'%(c.sum()/(y.inplay==1).sum())); y.loc[c,'inplay']=0; y.loc[c,'foul']=1; y.to_pickle(F+'/m/sw.pkl')
