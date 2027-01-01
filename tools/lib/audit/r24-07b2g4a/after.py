# 7b2g4a (728): chosen AFTER parts 1 to 6 were seen: why 660's law reads higher than ours here; bat speed and tilt by 5's groups; the middle over all speeds; 610's own cut, fouls in.   python3 -I -W ignore after.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib728 import *
m=mlb(); o=ours(); m=m[~m.high]; o=o[~o.high]
print('a. the law by home-plate origin (MLB, 2024-26): (126,205) against 660\'s (125.42,198.27)'); L=[]
for f in sorted(glob.glob(W+'/bip/bip-*.csv')): d=one(f); L.append(d[~d.des.fillna('').str.lower().str.contains('bunt')])
d=pd.concat(L).drop_duplicates(['game_pk','at_bat_number']); s=np.where(d.stand=='R',-1.,1.); d=pd.DataFrame(dict(y=d.game_year,p=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))*s,ad=-d.attack_direction,b=d.bat_speed-72,off=d.attack_angle-d.launch_angle,la=d.launch_angle,tl=d.swing_path_tilt)).dropna(); d=d[(d.b>=-12)&(d.la>=-15)&(d.la<35)]; q=np.percentile(d.tl,[33.3,66.7])
for lo,hi,t in ((0,q[0],'flat'),(q[0],q[1],'middle'),(q[1],90,'steep')): show('  660 origin, '+t,d[(d.tl>=lo)&(d.tl<hi)],['off','ad','b'])
print('b. launch under 10, by speed and side: middles of bat speed, direction, attack less launch, tilt; ball to pull')
for lo,hi in ((0,75),(75,95),(95,130)):
    for R in (True,False):
        for t,x in (('MLB',m),('ours',o)):
            k=x[(x.la<10)&(x.ev>=lo)&(x.ev<hi)&(x.R==R)&x.ad.notna()&x.bs.notna()&x.aa.notna()]; print('  %-3s up, %-5s %-4s bat %.1f | direction %+.1f (10 to 90: %.1f) | attack less launch %+.1f | %sball %.1f'%(lo,'right' if R else 'left',t,k.bs.mean(),k.ad.mean(),np.ptp(np.percentile(k.ad,[10,90])),(k.aa-k.la).mean(),'tilt %.1f | '%k.tl.mean() if 'tl' in k else '',k.p.mean()))
print('c. launch under 10, of 1,000 balls, within 10 degrees of the middle, by speed; shares of all low balls that are each speed')
for R in (True,False):
    for lo,hi in ((0,130),(0,75),(75,95),(95,130)):
        v=[]
        for x in (m,o): k=x[(x.la<10)&x.p.notna()&x.ev.notna()&(x.R==R)]; g=k[(k.ev>=lo)&(k.ev<hi)]; v+=[*share((g.p.abs()<10).values*1.,g.y.values),100*len(g)/len(k)]
        print('  %-5s %3d to %d: MLB %.0f (%.0f) ours %.0f (%.0f) times %.2f | of low balls MLB %.1f ours %.1f'%('right' if R else 'left',lo,hi,10*v[0],10*v[1],10*v[3],10*v[4],v[3]/v[0],v[2],v[5]))
print('d. ours, camera, fouls in, 610\'s bins of direction (-20 -12 -4 4 12 20): under 10, under 0, under -10 of 100 touched and sent off'); f=ours(True,1); f=f[~f.high&(f.bs>=50)]
for R in (True,False):
    for l in (10,0,-10): k=f[f.R==R]; g=np.digitize(k.ad,[-20,-12,-4,4,12,20]); print('  %-5s under %3d'%('right' if R else 'left',l),' '.join('%.0f'%(100*(k.la.values[g==i]<l).mean()) for i in range(7)))
