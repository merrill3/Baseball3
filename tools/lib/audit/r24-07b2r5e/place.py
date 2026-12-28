# 7b2r5e, an added check (602a): where our reader puts MLB's catches, and what a few feet do. Nothing refitted for the game.   python3 -W ignore place.py > out/place.txt
from habit import *
m=pd.read_pickle('/root/w9/m.pkl').drop_duplicates('ab')[['ab','hit_distance_sc','hc_x','hc_y','home_team']]; A=M.merge(m,on='ab',how='left'); A['u']=np.hypot(A.hc_x-126,205-A.hc_y)
print('the reader\'s place is 2.375 ft times the chart\'s mark: largest difference %.4f ft on %d flies'%((A.D3-2.375*A.u).abs().max(),len(A)))
GL={20:7,25:5,30:4,35:4,40:3,50:3}; gap=lambda la:np.interp(la,list(GL),list(GL.values())); A=A[A.hit_distance_sc.notna()].reset_index(drop=True); A['glove']=A.hit_distance_sc-gap(A.la); ok=(A.D3-A.hit_distance_sc).abs()<25; print('marks more than 25 ft from Savant\'s distance, left out of the two rows below: %d'%(~ok).sum())
for n,b in (('launch',[(0,20),(20,25),(25,30),(30,35),(35,40),(40,50),(50,90)]),('depth, ft (ours)',[(180,220),(220,260),(260,300),(300,340),(340,420)])):
    c=A.la if n=='launch' else A.D3; print('%s: reader less Savant\'s distance | reader less the glove (distance less 602\'s 7 5 4 4 3 3), middle and mean'%n)
    for a,z in b: k=ok&(c>=a)&(c<z); x=(A.D3-A.hit_distance_sc)[k]; y=(A.D3-A.glove)[k]; print('  %3d to %3d: %+.1f %+.1f | %+.1f %+.1f [%d]'%(a,z,x.median(),x.mean(),y.median(),y.mean(),k.sum()))
k=ok; print('all: %+.1f %+.1f | %+.1f %+.1f'%((A.D3-A.hit_distance_sc)[k].median(),(A.D3-A.hit_distance_sc)[k].mean(),(A.D3-A.glove)[k].median(),(A.D3-A.glove)[k].mean()))
i=ok&(A.la>=20)&(A.la<50); s=(A.glove*A.u)[i].sum()/(A.u**2)[i].sum(); s2=(A.hit_distance_sc*A.u)[i].sum()/(A.u**2)[i].sum(); print('feet a chart unit, launch 20 to 50: to the glove %.4f, to Savant\'s distance %.4f (used 2.375)'%(s,s2))
def moved(dx,D=None):
    B=A.copy(); f=(D if D is not None else B.D3-dx)/B.D3; B['x']=B.x*f; B['y_']=B.y_*f; r=ruler(B)[0]; B['m']=np.asarray(r); B['D3']=np.hypot(B.x,B.y_); B['s']=B.m-B.ask; return prep(B)
F=dict(S=.34,U=.34); base0=read(A[A.year<2026],('home',),hold=dict(F,a=.25))[0]['home']
print('\nMOVED IN: seconds to spare, mean | the throw home alone | `home` that fits then (24-25, the rest held; as is %.3f) | tries of 100 at 220 to 260, 260 to 300 | half go at'%base0)
from dist import prb
for n,B in (('as read',moved(0)),('2 ft',moved(2)),('3 ft',moved(3)),('4 ft',moved(4)),('5 ft',moved(5)),('the glove itself',moved(0,np.where(ok,A.glove,A.D3)))):
    fl=(thrown(B.D3.values,B.arm.values)-thrown(A.D3.values,A.arm.values)).mean(); h=read(B[B.year<2026].reset_index(drop=True),('home',),hold=dict(F,a=.25))[0]['home']; t=[(lambda x:'%.1f [%d]'%(100*x.went.mean(),len(x)))(B[B.D3.between(a,z)]) for a,z in ((220,260),(260,300))]; print('  %-17s %+.3f | %+.3f | %.3f | %s | %+.2f'%(n,(B.m-A.m).mean(),fl,h,' '.join(t),prb(B.s.values,B.went.values*1.)[0]))
O=mine([104,105,106,107,555,556,557,558,559,560],'/root/w/r82'); O6=O[O.seed>500]; print('ours, a8, at the glove: 555-560 %s'%' '.join('%.1f [%d]'%(100*x.went.mean(),len(x)) for x in (O6[O6.D3.between(a,z)] for a,z in ((220,260),(260,300)))))
print('tries by depth, 10 ft at a time from 210: MLB %s | ours, ten seasons %s'%tuple(' '.join('%.0f'%(100*d.went[d.D3.between(a,a+10)].mean()) for a in range(210,310,10)) for d in (A,O)))
for n,d in (('MLB as read',A),('ours',O)): k=d.D3.between(220,260); print('  inside 220 to 260, %s: middle depth %.1f, seconds to spare %.2f'%(n,d.D3[k].median(),d.s[k].mean()))
