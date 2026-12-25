# Do MLB's outfielders start later on soft flies?  Their own chances, caught beside what BALL.legs says, by the ball's speed and launch.   SCR=.. python3 read.py
import sys,json; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); from fitof import *
def need(p,d,g): c=-np.cos(np.radians(g)); far=np.minimum(1,d/20); return p['react']+run(d-G,p['accel'],p['top'])+far*np.where(c>0,p['back']*np.abs(c)**p['backPow'],p['in']*np.abs(c)**p['inPow'])
p=json.load(open('tools/lib/audit/r24-04jb4/arms/h2.json'))['BALL.legs']; m=pd.read_pickle(S+'/m/match.pkl'); m=m[(m.wall==0)&(m.d>=5)].dropna(subset=['release_speed']); m=m.assign(tm=m.t-53./(m.release_speed*1.4667*.955),g=side(m)); m['z']=m.tm-need(p,m.d,m.g); m['p']=.989/(1+np.exp(-(m.z/.13).clip(-30,30))); q=m[m.z.abs()<.9]
def shift(w):   # seconds more the chances ask for than the legs say: likelihood
    s=np.arange(-.4,.41,.02); L=[np.mean(np.where(w.out==1,np.log((.989/(1+np.exp(-((w.z-x)/.13).clip(-30,30)))).clip(1e-4)),np.log((1-.989/(1+np.exp(-((w.z-x)/.13).clip(-30,30)))).clip(1e-4)))) for x in s]; return s[int(np.argmax(L))]
for n,k,E in(('speed off the bat','launch_speed',[50,70,76,82,88,94,100,115]),('launch','launch_angle',[8,15,20,25,30,35,40,50,65])):
    for t,w0 in(('coming in',q[q.g<67]),('across',q[q.g.between(67,113)]),('going back',q[q.g>113])): print(n,t.ljust(11),' '.join('%s %.2f/%.2f %+.2f(%d)'%(iv.left,w.out.mean(),w.p.mean(),shift(w),len(w)) for iv,w in w0.groupby(pd.cut(w0[k],E),observed=True) if len(w)>40))
