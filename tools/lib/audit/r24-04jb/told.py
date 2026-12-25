# Told lines of tossed balls (toss.sh): for 100 fair balls homers, doubles, triples; hits on grounders; homers at 20 to 35 degrees by four sides; doubles by line; hits by kind.   python3 told.py NAME=TOSS.bip[@WEIGHTS.npy] ..
#   MLB: 2024 to 2026 the same way (SCR/m/sw.pkl). A ball caught in foul ground is a foul here. Bases empty and average fielders, so levels are read beside an arm that was played too.
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']; z=lambda x,f='%.1f':' '.join(f%v for v in x)
def lines(ev,la,p,k,w):
    a=lambda m,q:100*(w*m*q).sum()/max((w*m).sum(),1e-9); s=(la>=20)&(la<=35); one=np.ones(len(la),bool); h=(k>0)&(k<4)
    return dict(hr=a(one,k==4),d=a(one,k==2),t=a(one,k==3),gb=a(la<10,h)/100,side=[a(s&(p>=u)&(p<v),k==4) for u,v in((-46,-15),(-15,15),(15,25),(25,46))],line=[10*a(one,(k==2)&(p>=u)&(p<v)) for u,v in((30,46),(-30,30),(-46,-30))],kind=[1000*(w*h*(k<4)*m).sum()/max((w*(k<4)*m).sum(),1e-9) for m in((la<10),(la>=10)&(la<25),(la>=25)&(la<=50),la>50)],fly=a(one,s),lin=a(one,(la>=10)&(la<20)))
def say(n,r): print('%-10s HR %.2f 2B %.2f 3B %.3f | hits on grounders %.4f | HR at 20-35 by side %s | 2B in 1,000 by line %s | hits by kind %s | balls at 20-35 %.1f %%, 10-20 %.1f'%(n,r['hr'],r['d'],r['t'],r['gb'],z(r['side']),z(r['line']),z(r['kind'],'%.0f'),r['fly'],r['lin']))
def mlb():
    y=pd.read_pickle(S+'/m/sw.pkl'); y=y[(y.inplay==1)&(y.bunt!=1)&y.launch_angle.notna()&y.launch_speed.notna()&y.hc_x.notna()]; g=np.degrees(np.arctan2(y.hc_x-126.,205.-y.hc_y)); p=np.where(y.stand=='L',g,-g); m=abs(p)<45; k=y.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0).values; return lines(y.launch_speed.values[m],y.launch_angle.values[m],p[m],k[m],np.ones(m.sum()))
def toss(f,w=None):
    b=np.concatenate([np.fromfile(x,'<f4').reshape(-1,23) for x in f.split(',')]); w=np.ones(len(b)) if w is None else w; ok=(b[:,0]==0)&(abs(b[:,4])<45); b,w=b[ok],w[ok]; return lines(b[:,1],b[:,2],b[:,4],np.clip(b[:,6]-7,0,4),w)
if __name__=='__main__':
    say('MLB',mlb())
    for a in sys.argv[1:]: n,f=a.split('='); f,_,w=f.partition('@'); say(n,toss(f,np.load(w) if w else None))
