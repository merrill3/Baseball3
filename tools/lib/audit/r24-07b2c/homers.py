# 7b2c: a season's homers beside MLB's, taken apart: how many balls go up, how fast, where to, and what the field gives for them. MLB's whole-degree launch is spread over its degree.   python3 homers.py NAME=DIR,DIR ..   (homers of 100 fair balls)
from read7b import *
C+=['hc_x','hc_y','spray']; L=np.r_[-91,12,np.arange(15,46,3),50,91]; V=np.array([0,86,90,93,95,97,99,101,103,105,107,109,112,130.]); D=np.array([-181,-30,-15,0,15,30,181.])
def get(ps,mlb=0):
    with Pool(4) as P: d=pd.concat(P.map(one,ps),ignore_index=True)
    G=2*d.groupby('src').game_pk.nunique().sum(); q=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()&d.launch_speed.notna()].copy(); raw=np.where(q.spray.notna(),q.spray,np.degrees(np.arctan2(q.hc_x-126,205-q.hc_y))); q['p']=np.where(q.stand=='R',-raw,raw); q=q[q.p.notna()]; la=q.launch_angle+(np.random.default_rng(1).uniform(-.5,.5,len(q)) if mlb else 0)
    i=np.digitize(la,L)-1; j=np.digitize(q.launch_speed,V)-1; k=np.digitize(q.p,D)-1; n=np.zeros((len(L)-1,len(V)-1,6)); h=n.copy(); np.add.at(n,(i,j,k),1.); np.add.at(h,(i,j,k),(q.events=='home_run').values*1.); return n,h,len(q)/G
def rate(n,h): r=h/np.maximum(n,1); g=h.sum(2)/np.maximum(n.sum(2),1); return np.where(n>=15,r,g[:,:,None])
if __name__=='__main__':
    mn,mh,mg=get(sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*')),1); N=mn.sum(); m=mn/N; R=rate(mn,mh); T0=(m*R).sum()*100; print('MLB %.2f of 100 fair, %.1f fair balls a team-game'%(mh.sum()/N*100,mg)); s=lambda x:x.sum((1,2)); 
    for a in sys.argv[1:]:
        n,x=a.split('='); on,oh,og=get([p for v in x.split(',') for p in sorted(glob.glob(v+'/pitches-*'))]); o=on/on.sum(); r=rate(on,oh); wl=s(o); ml=s(m); sv=o.sum(2); mv=m.sum(2)
        a1=((wl/ml)[:,None,None]*m*R).sum()*100; a2=(sv[:,:,None]*(m/np.maximum(mv,1e-12)[:,:,None])*R).sum()*100; a3=(o*R).sum()*100; a4=oh.sum()/on.sum()*100
        print('%-4s %.2f = MLB %.2f, launch %+.2f, speed at each launch %+.2f, direction %+.2f, the field %+.2f | fair balls %.1f | a team-game %.3f'%(n,a4,T0,a1-T0,a2-a1,a3-a2,a4-a3,og,a4*og/100))
        print('     the field by launch from 12 by 3 to 45:',' '.join('%+.2f'%v for v in ((r-R)*o).sum((1,2))[1:13]*100),'| by direction (opposite to pulled)',' '.join('%+.2f'%v for v in ((r-R)*o).sum((0,1))*100),'| by speed from 86 90 93 95 97 99 101 103 105 107 109 112',' '.join('%+.2f'%v for v in ((r-R)*o).sum((0,2))[1:]*100)); sys.stdout.flush()
