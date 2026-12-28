# 7b2g8: how the turn's tail falls with the swing's hang, on our replay (camera on, nothing fitted here) with the barrel at 1, .85, .66, .5 of its path, against MLB's (over.py).   python -W ignore fall.py
import os,sys; H8=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H8+'/../r24-07b2g7'); from fit7 import *; W=json.load(open(os.path.realpath(H8+'/../r24-07b2g7')+'/out/p3-shared.json'))['W1']; x,D=our7()
s=pd.read_pickle('/root/w/sw.pkl'); s=s[(s.bat_speed>=50)&(s.r>=2)&(s.home_team!='XXX')&s[['z','ins','ad','aa','front','v','swing_path_tilt','launch_angle']].notna().all(axis=1)]; Qs=(.9,.95,.975,.99,.997)
def fall(l,h,u,ad,z):
    f=np.digitize(h,[24,28,32,36,40]); a=[h[f==i].mean() for i in range(6)]; ex=u-(90-h); c=np.digitize(ad,AB); print('%-26s falls a degree of hang %s; undercut past 30 only %s | over by 0 5 10 15 %s | over 5 by hang %s by pointing %s by height %s'%(l,T([-np.polyfit(a,[np.quantile(u[f==i],q) for i in range(6)],1)[0] for q in Qs],'%.2f'),T([-np.polyfit(a,[np.quantile(u[(f==i)&(u>30)],q) for i in range(6)],1)[0] for q in (.9,.95,.99)],'%.2f'),T([100*(ex>t).mean() for t in (0,5,10,15)],'%.2f'),T([100*(ex>5)[f==i].mean() for i in range(6)]),T([100*(ex>5)[c==i].mean() for i in range(7)]),T([100*(ex>5)[np.digitize(z,[1.7,2.2,2.7,3.2,3.7])==i].mean() for i in range(6)])))
fall('MLB',s.swing_path_tilt.values,(s.launch_angle-s.aa).values,s.ad.values,s.z.values)
for c in (1.,.85,.66,.5):
    L=turn7(x,D,dict(W,hc=c))[4]; fall('barrel %.2f of its path'%c,x.h.values,np.round(L)-x.aa.values,x.ad.values,x.z.values)
