# 7b2f: Savant's rule for the way a fielder had to go (In, Back, Lateral), read off its own far plays.   python3 -W ignore way.py
from lib import *; a=pd.read_pickle('/root/w/oaa.pkl'); a=a[(a.y<2026)&(a.ft>28)]; x,y=a.sx+7,a.sy-6.5; dx,dy=a.ix-a.sx,a.iy-a.sy
for n,tx,ty in (('from home plate',x,y),('toward first base',x-63.6,y-63.6),('straight up the field',0*x,0*y+1)):
    t=np.degrees(np.arctan2(dx,dy)-np.arctan2(tx,ty)); t=(t+180)%360-180; print(n); print(a.assign(t=pd.cut(t,np.arange(-180,181,15))).groupby(['t','way'],observed=False).size().unstack().T.to_string())
