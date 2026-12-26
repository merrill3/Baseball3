import pandas as pd,numpy as np
S='/tmp/claude-0/s/436410762147/scratchpad/'; M=pd.read_pickle(S+'hl.pkl').reset_index(drop=True); M=M[M.attack_angle.notna()&M.bat_speed.between(66,80)&M.release_speed.between(75,100)&M.vaa.notna()].copy(); M['L']=M.launch_angle
M['sq']=M.launch_speed/(1.2242*M.bat_speed+.2242*.9*M.release_speed)  # share of the most the swing can give
def peak(q,x,lo=-30,hi=45,w=5):  # vertex of the upper edge: 85th percentile by slice, parabola round the top
    b=np.arange(lo,hi,w); g=q.groupby(pd.cut(q[x],b)).sq.quantile(.85); n=q.groupby(pd.cut(q[x],b)).size(); c=b[:-1]+w/2; ok=(n.values>60); y=g.values; i=np.nanargmax(np.where(ok,y,np.nan)); s=slice(max(0,i-3),i+4); p=np.polyfit(c[s][ok[s]],y[s][ok[s]],2,w=np.sqrt(n.values[s][ok[s]])); return -p[1]/2/p[0],p[0]*1e4,np.nanmax(y)
for n,c in (('vaa',(-14,-9,-7.5,-6,-5,-3)),('attack_angle',(-5,0,5,10,15,20,25)),('bat_speed',(66,70,73,76,80)),('release_speed',(75,82,87,92,95,100)),('swing_path_tilt',(20,28,32,36,45))):
    for a,z in zip(c,c[1:]): q=M[M[n].between(a,z)]; k=peak(q,'L'); print('%-16s %5.1f..%5.1f n %6d attack %5.1f vaa %5.1f | launch at the hardest %5.1f, less attack %5.1f, bend %5.2f, top %.3f'%(n,a,z,len(q),q.attack_angle.mean(),q.vaa.mean(),k[0],k[0]-q.attack_angle.mean(),k[1],k[2]))
