# 7b2f18 (683): is "too many hard balls up the middle" the ruler's? Hard low balls within 10 degrees of the middle, of 100: by year and season, on balls that reached an outfielder only, and with home plate moved on Savant's map.   python3 -I -W ignore check18.py ARM NSET
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); os.chdir(H); AV=sys.argv[1:]; exec(open('lib18.py').read())
M=mlb18(); o,W,T,k=ours18(AV[0],int(AV[1])); M=M[(M.ev>=85)&M.side.notna()]; o=o[o.ev>=85]; f=lambda s:100*(np.abs(s)<55*np.sin(np.radians(10))).mean()
print('all: MLB %.1f (%s) ours %.1f (%s)'%(f(M.side),' '.join('%.1f'%f(M.side[M.y==y]) for y in sorted(M.y.unique())),f(o.side),' '.join('%.1f'%f(o.side[o.y==y]) for y in SEEDS)))
print('outfielder had it: MLB %.1f ours %.1f; an infielder had it: MLB %.1f ours %.1f'%(f(M.side[M.man>6]),f(o.side[o.who>=6]),f(M.side[M.man.between(1,6)]),f(o.side[o.who<6])))
for d in (-7,7): y=M.yy+d*2.375; print('home plate %+d on the map: MLB %.1f'%(d,f(55*np.sin(np.arctan2(M.x,y)))))
P=[14.2,4.0,8.5,40.7]; A=[18.2,7.4,13.5,31.5]
for n,h in (('t3e',[4.80,2.19,2.30,5.27]),('chops in the fit (.709, 1.89)',[4.24,1.74,1.67,4.19])): r=[a/b for a,b in zip(h,A)]; q=[a*b for a,b in zip(r,P)]; print('681\'s table at MLB\'s counts, %s: of 100 %s; of 1,000 low balls %s, all %.1f (MLB 3.75 .43 1.35 5.23, 10.8)'%(n,' '.join('%.0f'%(100*x) for x in r),' '.join('%.2f'%x for x in q),sum(q)))
