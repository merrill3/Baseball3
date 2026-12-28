# 7b2f (543): corner and middle infielders on balls hit within 7 ft of their spot, by speed: out, past him, a hit he has, an error, of 100; and the seconds he had. MLB twice: Savant's plays with a launch (j, weighted), and all of them (A, out only).   python3 -W ignore first.py ARM ..
from lib43 import *; from scipy.interpolate import RegularGridInterpolator as I
T_=pd.read_pickle('/root/w/time.pkl'); tt=I((T_['ev'],T_['la'],T_['r']),T_['t'],bounds_error=False,fill_value=None); A=sav(); j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.y<2026)&(j.launch_angle<10)].reset_index(drop=True); j['ev']=j.mph; j['la']=j.launch_angle; j['out']=j.out==1; j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=(j.hit==1)&(j.hit_location>=7); K=lambda d:d.pos*100+np.clip(d.ev//5,0,24)+1000*(d.hit>0); j['w']=K(j).map(K(A).value_counts()/K(j).value_counts()).fillna(0)
S={'MLB':j}
for n in sys.argv[1:]: S[n]=asked(toss(n)); S[n]['w']=1.
for p in (3,5,6,4):
    for lo,hi in ((80,90),(90,98),(98,104),(104,125)):
        q=A[(A.pos==p)&(A.ev>=lo)&(A.ev<hi)&(A.feet.abs()<7)]; print('%s %d-%d  MLB, all plays: out %.0f of %d'%(PN[p],lo,hi,100*q.out.mean(),len(q)))
        for n,d in S.items():
            q=d[(d.pos==p)&(d.ev>=lo)&(d.ev<hi)&(d.feet.abs()<7)]; W=q.w/q.w.sum(); f=lambda v:100*(W*v).sum(); t=tt(np.c_[q.ev,q.la,q.deep]); print('     %-4s out %3.0f | past %3.0f | has it, hit %3.0f | no out, not a hit %3.0f | launch %5.1f, seconds %.2f, start %.0f ft, n %d'%(n,f(q.out*1.),f(q.thru*1.),f(((q.hit>0)&~q.thru)*1.),f((~(q.out>0)&(q.hit==0))*1.),(W*q.la).sum(),(W*np.minimum(t,5)).sum(),(W*q.deep).sum(),len(q)))
