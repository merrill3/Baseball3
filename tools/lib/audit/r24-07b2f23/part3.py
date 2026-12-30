# 7b2f23 (692), part 3: low balls by 5-degree strip; infielders' balls at tracked places, scaled to the full count by man, result, speed and side.   python3 -I -W ignore part3.py
import sys; sys.path.insert(0,'.'); from lib23 import *
m=mlb23(); m=m[m.la<10].copy(); o=us(); j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.launch_angle<10)&((j.hit==0)|(j.hit_location==j.pos))].copy(); k=1000; R=np.random.default_rng(1)
u=np.sort(j.ix.unique()); du=np.diff(u); print('tracked places: %d plays, %d different x, step 10 50 90 ft'%(len(j),len(u)),pct(du)); G=float(np.median(du)); G=G if G>3 else 0
X=np.where(o.inf>=0,o.mx,o.ox); Z=np.where(o.inf>=0,o.my,o.oy); X=np.where(o.who6>=6,o.ox,X); Z=np.where(o.who6>=6,o.oy,Z); o['g']=np.where((X==0)&(Z==0),np.degrees(np.arcsin(np.clip(o.side/55,-1,1))),np.degrees(np.arctan2(X,Z)))
m['g']=np.degrees(np.arctan2(m.x,m.z)); B=np.arange(-30,31,5)
def mhist(y,lo,hi,L,part):
    d=m[(m.y==y)&(m.ev>=lo)&(m.ev<hi)&(m.L==L)]; h=np.zeros(12); n=len(d); inf=d.man.between(3,6)
    if part!='had': q=d[~inf] if part=='all' else d[d.man>=7]; h+=np.histogram(q.g,B)[0]
    if part!='of':
        for (p,a,b),q in d[inf].groupby(['man','hit','err']):
            t=j[(j.pos==p)&(j.hit==a*1)&(j.err==b*1)&(j.launch_speed>=lo)&(j.launch_speed<hi)&(j.stand==('L' if L else 'R'))]; t=t[t.y==y] if (t.y==y).sum()>=30 else t
            if len(t)<5: h+=np.histogram(q.g,B)[0]; continue
            e=R.uniform(-.5,.5,(2,20,len(t)))*G; gg=np.degrees(np.arctan2(t.tx.values+e[0],t.ty.values+e[1])); h+=np.histogram(gg,B)[0]/gg.size*len(q)
    return k*h/n
def ohist(s,lo,hi,L,part):
    d=o[(o.y==s)&(o.ev>=lo)&(o.ev<hi)&(o.L==L)]; q=d if part=='all' else d[d.man>=7] if part=='of' else d[d.man.between(3,6)]; return k*np.histogram(q.g,B)[0]/len(d)
for L,nm in ((0,'right'),(1,'left')):
    for lo,hi in ((85,95),(95,130)):
        for part in ('all','of','had'):
            a=np.array([mhist(y,lo,hi,L,part) for y in Y]); b=np.array([ohist(s,lo,hi,L,part) for s in SEEDS]); se=lambda v:v.std(0,ddof=1)/np.sqrt(len(v)); 
            print('%s-handers %d up, %s:'%(nm,lo,part),' '.join('%d:%.0f,%.0f'%(B[i],a.mean(0)[i],b.mean(0)[i]) for i in range(12)))
            for i,w in ((slice(4,8),'-10 to 10'),(slice(0,4),'-30 to -10'),(slice(8,12),'10 to 30')): A,C=a[:,i].sum(1),b[:,i].sum(1); print('    %s: MLB %.0f (%s) ours %.0f, %+.0f (%.0f), times %.2f'%(w,A.mean(),' '.join('%.0f'%v for v in A),C.mean(),C.mean()-A.mean(),np.hypot(se(A),se(C)),C.mean()/A.mean()))
