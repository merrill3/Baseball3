# 7b2h3 (563): 553's two clocks as one misfit for many ground rules (the rule in plan.md, written before the fit).   from lib63 import *
import pandas as pd,numpy as np,json,subprocess,os,itertools
H=os.path.dirname(os.path.abspath(__file__)); C='/root/w/c65'
SW=[((80,90,-15,-5),1.77,1.90),((90,100,-20,-10),1.58,1.82),((90,100,-10,-5),1.52,1.63),((100,125,-20,-10),1.58,1.74),((100,125,-10,-5),1.41,1.50)]; ST=(100,125,-30,-20); RC=[((40,60),2.92),((60,70),2.84),((70,80),2.56),((80,90),2.34)]
def rows(n=700):   # need.py's plays, at most n a cell
    j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.y<2026)&(j.launch_angle<10)]; q=pd.read_pickle('/root/w/q.pkl'); q=q[(q.y<2026)&(q.how==1)&q.pos.between(4,6)&(q.b==0)&(q.la<=-30)]; r=[]; c_=[]
    for k,c in enumerate([s[0] for s in SW]+[ST]):
        d=j[(j.launch_speed>=c[0])&(j.launch_speed<c[1])&(j.launch_angle>=c[2])&(j.launch_angle<c[3])]; d=d.sample(min(n,len(d)),random_state=1); r.append(np.c_[d.launch_speed,d.launch_angle,d.attack_angle.fillna(9.),np.hypot(d.sx+7,d.sy-6.5)]); c_+=[k]*len(d)
    for k,(c,_) in enumerate(RC): d=q[(q.ev>=c[0])&(q.ev<c[1])]; d=d.sample(min(n,len(d)),random_state=1); r.append(np.c_[d.ev,d.lj,d.aa,np.hypot(d.cx,d.cy)]); c_+=[6+k]*len(d)
    return np.concatenate(r).astype('f4'),np.array(c_)
X,CL=rows()
def secs(L,tag='a'):   # median seconds in the ten cells for each rule: the five, the steep one, the race's four
    f='/root/w/t/secs-'+tag; X.tofile(f+'.in'); json.dump(L,open(f+'.json','w')); P=[subprocess.Popen(['node',H+'/secs.js',C,f+'.in',f+'.json',f,str(i),'4']) for i in range(4)]; assert not any(p.wait() for p in P)
    r=np.array([[np.median(t[CL==k]) for k in range(10)] for t in (np.fromfile('%s.%d'%(f,j),'f4') for j in range(len(L)))]); [os.remove('%s.%d'%(f,j)) for j in range(len(L))]; return r
MID=np.array([(a+b)/2 for _,a,b in SW]); HW=np.array([max((b-a)/2,.04) for _,a,b in SW]); RM=np.array([v for _,v in RC])
def score(r):   # misfit: stopwatch, race, hands, steep cell off its reading of .35 to .42 s later than g3
    a=(((r[:5]-MID)/HW)**2).sum(); h=RM-r[6:]; return a,(((h-h.mean())/.08)**2).sum(),h.mean()
def show(n,r): a,b,h=score(r); return '%-34s %6.1f %6.1f %6.1f | %s | %.2f | %s | %.2f'%(n,a+b,a,b,' '.join('%+.2f'%v for v in r[:5]-MID),r[5],' '.join('%.2f'%v for v in RM-r[6:]),h)
HEAD='rule                               misfit  stopw.   race | stopwatch, ours less the middle of MLB\'s range: 80-90 -15; 90-100 -20, -10; 100 up -20, -10 | 100 up, -30 to -20 (left out) | hands left at 40 60 70 80 mph (one size wanted) | mean'
