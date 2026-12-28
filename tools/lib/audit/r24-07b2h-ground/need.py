# 7b2h (553): the seconds MLB's balls ask for, beside each arm's, no fielder of ours in it. Two clocks: (a) the stopwatch (stop2.py, its lean taken off; cells where 5 of 100 or more get by), seconds to where he stood; (b) the runners' race (clock.py; launch -30 and steeper), ball and hands together, seconds to where he had it: the hands are what is left, and should be one size.
#   python3 -I -W ignore need.py COPY ARM ..     (every 3rd play; four arms at a time)
import pandas as pd,numpy as np,sys,subprocess,os; C,*N=sys.argv[1:]; H=os.path.dirname(os.path.abspath(__file__))
j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.y<2026)&(j.launch_angle<10)&(j.launch_speed>=80)&(j.launch_angle>=-30)].iloc[::3]; a=np.c_[j.launch_speed,j.launch_angle,j.attack_angle.fillna(9.),np.hypot(j.sx+7,j.sy-6.5)]
q=pd.read_pickle('/root/w/q.pkl'); q=q[(q.y<2026)&(q.how==1)&q.pos.between(4,6)&(q.b==0)&(q.la<=-30)&q.ev.between(40,90)]; b=np.c_[q.ev,q.lj,q.aa,np.hypot(q.cx,q.cy)]; X=np.r_[a,b].astype('f4'); f='/root/w/t/need'; X.tofile(f+'.in'); T={}
for i in range(0,len(N),4):
    P=[subprocess.Popen(['node',H+'/when.js',C,f+'.in','%s-%s.out'%(f,n),n]) for n in N[i:i+4]]; assert not any(p.wait() for p in P)
T={n:np.fromfile('%s-%s.out'%(f,n),'f4') for n in N}; n0=len(a); ev,la=X[:,0],X[:,1]
SW=[((80,90,-15,-5),1.77,1.90),((90,100,-20,-10),1.58,1.82),((90,100,-10,-5),1.52,1.63),((100,125,-30,-20),1.58,2.26),((100,125,-20,-10),1.58,1.74),((100,125,-10,-5),1.41,1.50)]; RC=[((40,60),2.92),((60,70),2.84),((70,80),2.56),((80,90),2.34)]
print('stopwatch: cell, MLB\'s seconds (lowest and highest of the readings on c1, spin, whole, n2, n8) | race: ball and hands'); print('%-9s'%'','  '.join('%d-%d %d>%d'%c for c,_,_ in SW),'|','  '.join('%d-%d'%c for c,_ in RC)); print('%-9s'%'MLB','  '.join('%.2f to %.2f  '%(x,y) for _,x,y in SW),'|','  '.join('%.2f'%v for _,v in RC),'| off (rms) of the first, without the steep cell; hands: middle, spread')
for n in N:
    t=T[n]; g=lambda m:np.median(t[m]); s=[g((np.arange(len(t))<n0)&(ev>=c[0])&(ev<c[1])&(la>=c[2])&(la<c[3])) for c,_,_ in SW]; r=[g((np.arange(len(t))>=n0)&(ev>=c[0])&(ev<c[1])) for c,_ in RC]; h=np.array([v-x for (_,v),x in zip(RC,r)]); d=np.array([x-(u+w)/2 for (c,u,w),x in zip(SW,s)])[[0,1,2,4,5]]
    print('%-9s'%n,'  '.join('%.2f (%+.2f) '%(x,x-(u+w)/2) for (_,u,w),x in zip(SW,s)),'|','  '.join('%5.2f>%+.2f'%(x,v) if x<9 else ' never     ' for x,v in zip(r,h)),'| %.2f; %s'%(np.sqrt((d**2).mean()),'%.2f, %.2f'%(np.median(h),h.max()-h.min()) if max(r)<9 else 'never there'))
