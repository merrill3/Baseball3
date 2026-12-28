# 7b2h5a (584): bat.py's method where spin has been published, balls in the air; how far it leans on what it's given; and the friction "stop at -30" would need.   python3 -I check.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bat import *
D=load(); D=D[D.y<2026]; g=2/7
print('A. Backspin, rpm (10 25 50 75 90), 90 mph up; Nathan\'s line for a tracked fly, level part: 120 a degree less 763 (as this repository holds it, 517 to 521)')
for a in (10,15,20,25,30,35,40,50):
    d=D[(D.launch_angle>=a)&(D.launch_angle<a+(10 if a>=40 else 5))&(D.launch_speed>=(90 if a<40 else 70))]; m=d.launch_angle.median(); print('  %d: n %6d | rolls %s | lab grip %s | his line %5.0f'%(a,len(d),pc(-solve(d).rpm),pc(-solve(d,g*1.405).rpm),120*m-763))
c=D[(D.launch_angle<-45)]; b=solve(c).rpm.median(); print('\nB. Chops under -45 (%d balls), the middle, rolls: %.0f; moved by'%(len(c),b))
for n,k in (('bat 5 mph slower',dict(bat_speed=c.bat_speed-5)),('exit 5 mph slower',dict(launch_speed=c.launch_speed-5)),('launch 5 degrees flatter',dict(launch_angle=c.launch_angle+5)),('bat climbs 5 degrees less',dict(attack_angle=c.attack_angle-5)),('pitch without spin',dict(back=c.back*0)),('half the grip (1/7)',None)): print('   %-28s %+5.0f'%(n,(solve(c,1/7) if k is None else solve(c.assign(**k))).rpm.median()-b))
print('\nC. Friction that would hold the middle of the topspin at "stop at -30"\'s middle'); st=lambda d:line(d.assign(launch_angle=d.launch_angle.clip(lower=-30)))
for lo,hi in B[:3]:
    d=D[(D.launch_angle>=lo)&(D.launch_angle<hi)]; t=np.median(st(d)); u=np.arange(.02,.5,.005); r=[solve(d,g*1.405,m).rpm.median() for m in u]; print('   %d to %d: %.0f rpm needs friction %.3f'%(lo,hi,t,np.interp(t,r,u)))
print('\nD. Exit speed and launch by themselves: the same rule at one bat (71 mph), one pitch (83 mph, falling 7, its middle spin) against each ball\'s own: middle, sd of the difference'); 
f=D[D.launch_angle<5]; e=solve(f.assign(bat_speed=71,pv=83,fall=7,back=f.back.median())).rpm-solve(f).rpm; print('   middle pitch spin %.0f rpm, fall %.1f, speed %.1f, bat %.1f'%(f.back.median()*RPM,f.fall.median(),f.pv.median(),f.bat_speed.median()))
for lo,hi in B: m=(f.launch_angle>=lo)&(f.launch_angle<hi); print('   %d to %d: %+.0f, %.0f'%(lo,hi,e[m].median(),e[m].std()))
