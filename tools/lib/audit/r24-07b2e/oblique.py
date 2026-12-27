# Part 1.2, fork B: does a ball that leaves far from the way the bat was moving keep less of its speed? Kept: exit speed over the most the swing could give. By the ball's direction less the bat's, at one angle between ball and bat (u).   python3 oblique.py
from lib7e import *
m=have(big()); m=m[m.fair&m.p.notna()]; m6=have(big((2026,))); m6=m6[m6.fair&m6.p.notna()]; o=our(*G4); o=o[o.fair&(o.meant>-900)]; Qs=[.05,.2,.5,.8,.95]
top=lambda d:1.2242*d.bat_speed+.2018*d.release_speed; DP=[-90,-40,-30,-20,-10,0,10,20,30,40,90]
for n,d in (('MLB 24-25',m),('MLB 26',m6),('ours',o)): d['kept']=100*d.ev/top(d); d['u']=d.la-d.aa; d['dp']=d.p-d.ad
print('kept, %, at 5 20 50 80 95; n of 100 in the row. Direction less the bat\'s:',DP)
for a,b in ((-25,-10),(-10,0),(0,8),(8,16),(16,24),(24,32),(32,45)):
    for n,d in (('MLB 24-25',m),('MLB 26',m6),('ours',o)):
        z=d[(d.u>=a)&(d.u<b)&(d.bat_speed>60)]; print('u %3d %3d %-9s'%(a,b,n),' | '.join('%4.1f: '%(100*((z.dp>=x)&(z.dp<y)).mean())+(' '.join('%3.0f'%v for v in z.kept[(z.dp>=x)&(z.dp<y)].quantile(Qs)) if ((z.dp>=x)&(z.dp<y)).sum()>40 else '-') for x,y in zip(DP,DP[1:])))
print('\nthe same by the ball\'s direction less the RULE\'s middle of it (what neither bat nor place says), median kept')
RP=[-90,-30,-20,-12,-6,0,6,12,20,30,90]
def med(d): u,l,mid,sd,w=parts(d,lean=False); air=1/(1+np.exp((10-d.la.values)/2)); K=(1-air)[:,None]*GR+air[:,None]*AI; return np.array([np.interp(x,[k[0]-90,*k,k[-1]+90],[-135,*FLD,135]) for x,k in zip(mid,K)])
for n,d in (('MLB 24-25',m),('MLB 26',m6),('ours',o)): d['e']=d.p-med(d)
for a,b in ((-25,-10),(-10,0),(0,8),(8,16),(16,24),(24,32),(32,45)):
    for n,d in (('MLB 24-25',m),('MLB 26',m6),('ours',o)): z=d[(d.u>=a)&(d.u<b)&(d.bat_speed>60)]; print('u %3d %3d %-9s'%(a,b,n),' '.join('%5.1f'%z.kept[(z.e>=x)&(z.e<y)].median() for x,y in zip(RP,RP[1:])))
