# 7b2f (543): is what an infielder loses of balls hit at him a matter of time? MLB's plays joined to launch (join.py), within 5 ft of his spot sideways, 85 mph up: past him and out, of 100, by the seconds the ball takes to him (our flight), corner and middle infielders apart; and within one time by how fast the ball is.   python3 -W ignore bytime.py ARM
from lib43 import *; import subprocess,json
T_=pd.read_pickle('/root/w/time.pkl')   # flight times: ev, la, feet from home -> seconds, mph over the ground
from scipy.interpolate import RegularGridInterpolator as I
tt=I((T_['ev'],T_['la'],T_['r']),T_['t'],bounds_error=False,fill_value=None); vv=I((T_['ev'],T_['la'],T_['r']),T_['v'],bounds_error=False,fill_value=None)
A=sav(); j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.y<2026)&(j.launch_angle<10)].copy(); j['ev']=j.mph; j['la']=j.launch_angle; j['out']=j.out==1; j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=(j.hit==1)&(j.hit_location>=7); j['ih']=(j.hit==1)&(j.hit_location<7)
O=asked(toss(sys.argv[1])); O['ih']=(O.hit>0)&~O.thru; W=5
B=[.7,.9,1.,1.1,1.2,1.3,1.4,1.5,1.7,2.]; print('seconds to him from       ',s4(B[:-1],'%5.1f'))
# joined plays are weighted so hits and outs count as in Savant's whole list, by fielder and speed
k=lambda d:d.pos*100+np.clip(d.ev//5,0,24)+1000*(d.hit>0); w=k(A).value_counts()/k(j).value_counts(); j['w']=k(j).map(w).fillna(0); O['w']=1.
for t,d in (('MLB',j),('ours',O)):
    d=d[(d.feet.abs()<W)&(d.ev>=80)].copy(); d['t']=tt(np.c_[d.ev,d.la,d.deep]); d['v']=vv(np.c_[d.ev,d.la,d.deep])
    for n,P in (('corners',(3,5)),('middle',(4,6)),('3B',(5,)),('1B',(3,)),('SS',(6,)),('2B',(4,))):
        q=d[d.pos.isin(P)]; c=pd.cut(q.t,B,labels=False); f=lambda x:((100.*x*q.w).groupby(c).sum()/q.w.groupby(c).sum()).reindex(range(9)); N=q.groupby(c).size().reindex(range(9)).fillna(0); m=lambda x:x.where(N>=60); print('%-4s %-8s past him %s | hits he has %s | errors %s | n %s'%(t,n,s4(m(f(q.thru)),'%5.1f'),s4(m(f(q.ih)),'%5.1f'),s4(m(f(q.err>0)),'%5.1f'),s4(N)))
    q=d; 
    for a,b in ((.9,1.05),(1.05,1.2),(1.2,1.35),(1.35,1.5)):
        z=q[(q.t>=a)&(q.t<b)]; c=pd.cut(z.v,[0,65,75,85,95,120],labels=False); print('   %s %.2f to %.2f s, past him by mph over the ground there (under 65, 65, 75, 85, 95): %s | by depth under 110, 110, 125, 140, 155: %s'%(t,a,b,s4(((100.*z.thru*z.w).groupby(c).sum()/z.w.groupby(c).sum()).where(z.groupby(c).size()>=60).reindex(range(5)),'%5.1f'),s4((lambda e:((100.*z.thru*z.w).groupby(e).sum()/z.w.groupby(e).sum()).where(z.groupby(e).size()>=60).reindex(range(5)))(pd.cut(z.deep,[0,110,125,140,155,200],labels=False)),'%5.1f')))
