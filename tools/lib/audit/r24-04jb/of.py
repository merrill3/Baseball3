# Balls in the air to the outfield, by launch and by direction: hits and doubles in 1,000, MLB and tosses of MLB's own balls.   python3 of.py NAME=TOSS.bip[,TOSS] ..
from told import *; LB=(0,10,15,20,25,30,35,45); DB=(-46,-34,-22,-8,8,22,34,46)
def row(n,la,ev,p,k):
    s=(la>=0)&(la<45); a=lambda m,q:1000*(m&q&s).sum()/max((m&s&(k<4)).sum(),1); h=(k>0)&(k<4); d=k==2; t=k==3; f=lambda q:'launch '+z([a((la>=x)&(la<y),q) for x,y in zip(LB,LB[1:])],'%4.0f')+' | other to pull line '+z([a((p>=x)&(p<y),q) for x,y in zip(DB,DB[1:])],'%4.0f')
    c=(la>=10)&(la<45); print('%-9s hits   %4.0f'%(n,a(c,h)),f(h),'\n          doubles %4.0f'%a(c,d),f(d),'| triples %.1f'%a(c,t))
y=pd.read_pickle(S+'/m/sw.pkl'); y=y[(y.inplay==1)&(y.bunt!=1)&y.launch_angle.notna()&y.launch_speed.notna()&y.hc_x.notna()]; g=np.degrees(np.arctan2(y.hc_x-126.,205.-y.hc_y)); p=np.where(y.stand=='L',g,-g); m=abs(p)<45; k=y.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0).values; row('MLB',y.launch_angle.values[m],y.launch_speed.values[m],p[m],k[m])
for a in sys.argv[1:]: n,f=a.split('='); b=np.concatenate([np.fromfile(x,'<f4').reshape(-1,23) for x in f.split(',')]); b=b[(b[:,0]==0)&(abs(b[:,4])<45)]; row(n,b[:,2],b[:,1],b[:,4],np.clip(b[:,6]-7,0,4))
