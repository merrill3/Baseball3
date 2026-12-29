# 7b2f9 (651), part 4: the rows of 540, 631 and 633 that lean on joined pairs, three ways: the old pairs; the old pairs weighed back to every listed play (fielder, side, result, speed, year); the new pairs.   python3 -I -W ignore old4.py
import pandas as pd,numpy as np
N={3:'1B',4:'2B',5:'3B',6:'SS'}; j=pd.read_pickle('/root/w/j.pkl'); n=pd.read_pickle('/root/w/jb.pkl'); a=pd.read_pickle('/root/w/oab.pkl'); a=a[(a.pos<7)&(a.way!='Back')]
j=j[j.wp.notna()&(j.mph>=60)&(j.launch_angle<10)].copy(); n=n[(n.pos<7)&n.wp.notna()&(n.mph>=60)&(n.launch_angle<10)&~n.bunt&((n.hit==1)|(n.pos==n.pos_))].copy(); n['hit_location']=n.pos_
B=[60,70,75,80,85,90,95,100,140]; c=['pos','stand','hit','err','y']; f=lambda z:z.groupby(c+[pd.cut(z.mph,B,right=False,labels=False).rename('s')]).size()
full=pd.read_pickle('/root/w/j.pkl'); full=full[full.mph>=60]; k=(f(a[a.mph>=60])/f(full)).rename('w').reset_index(); j=j.assign(s=pd.cut(j.mph,B,right=False,labels=False)).merge(k,on=c+['s'],how='left'); j['w']=j.w.fillna(1).clip(1,10); n['w']=1.
for d in (j,n): d['d']=d.wp-d.tp; d['thru']=(d.hit==1)&(d.hit_location>=7)
W=lambda z,c:np.average(z[c],weights=z.w)
print('WRITTEN LESS TRACKED, outs, degrees: old | old weighed | new | new, pairs over 25 apart out (n old, new; sd new)')
for s in 'RL':
    for p in (5,6,4,3): g=lambda d:d[(d.stand==s)&(d.pos==p)&(d.hit==0)&(d.err==0)&(d.tp.abs()<50)&(d.wp.abs()<50)]; o,m=g(j),g(n); print('  %s %s  %+.1f | %+.1f | %+.1f | %+.1f  (%d, %d; %.1f)'%(s,N[p],o.d.mean(),W(o,'d'),m.d.mean(),m.d[m.d.abs()<=25].mean(),len(o),len(m),m.d.std()))
print('HITS THROUGH, written less tracked: old | weighed | new'); 
for s in ('RL','R','L'): o,m=[d[d.thru&d.stand.isin(list(s))] for d in (j,n)]; print('  %-3s mean %+.2f | %+.2f | %+.2f ; new sd %.1f, 10 25 50 75 90: %s ; over 25 apart, of 100: old %.2f, new %.2f (n %d, %d)'%(s,o.d[o.d.abs()<=25].mean(),W(o[o.d.abs()<=25],'d'),m.d[m.d.abs()<=25].mean(),m.d[m.d.abs()<=25].std(),' '.join('%.1f'%v for v in np.percentile(m.d,[10,25,50,75,90])),100*(o.d.abs()>25).mean(),100*(m.d.abs()>25).mean(),len(o),len(m)))
# the bat: its direction's spread left over, whole games held out (631's reader), weighed
def C(z): la,ev=z.launch_angle/10,(z.mph-90)/10; return np.c_[np.ones(len(z)),la,la**2,ev,ev**2,la*ev,z.plate_x,z.plate_z,z.release_speed/10,z.plate_x*la]
r=np.random.default_rng(3)
def left(z,c):
    X=C(z); v=z[c].values/10; X=np.c_[X,v,v**2,v*z.plate_x]; y=z.attack_direction.values; q=z.w.values**.5; f=z.game_pk.values%5; e=np.zeros(len(z))
    for k in range(5): u=f!=k; e[~u]=(y[~u]-X[~u]@np.linalg.lstsq(X[u]*q[u,None],y[u]*q[u],rcond=None)[0])**2
    return e
def bat(z):
    t,w=left(z,'tp'),left(z,'wp'); D=(w-t)*z.w.values; g=np.unique(z.game_pk.values,return_inverse=True)[1]; b=np.bincount(g,D); m=np.bincount(g,z.w.values); I=r.integers(0,len(m),(200,len(m))); s=np.average(t,weights=z.w)**.5; return s,np.average(w,weights=z.w)**.5,np.std(b[I].sum(1)/m[I].sum(1))/2/s
ok=lambda d:d[d.attack_direction.notna()&d.plate_x.notna()&d.release_speed.notna()&(d.mph>=75)&(d.launch_angle>-20)&(d.d.abs()<=25)]
J,M=ok(j),ok(n); print('THE BAT, spread left over, tracked; written (tracked better by, error), pairs within 25 degrees: old | old weighed | new')
def row(t,k): print('  %-34s '%t+' | '.join('%.2f; %.2f (%+.2f, %.2f) n %d'%(a_,b_,b_-a_,e,len(z)) for z in (k(J.assign(w=1.)),k(J),k(M)) for a_,b_,e in [bat(z)]))
for s in 'RL':
    for p in (5,6,4,3): row('outs %s %s'%(s,N[p]),lambda d:d[(d.stand==s)&(d.pos==p)&(d.hit==0)])
for s in 'RL':
    for p in (5,6,4,3): row('hits through %s %s'%(s,N[p]),lambda d:d[(d.stand==s)&(d.pos==p)&d.thru])
    row('hits through %s, right side'%s,lambda d:d[(d.stand==s)&d.thru&((d.tp+d.wp)>=0)]); 
    for y in (2024,2025,2026): row('  ... %d'%y,lambda d:d[(d.stand==s)&d.thru&((d.tp+d.wp)>=0)&(d.y==y)])
# the hole in the hits, 90 up
def low(x,C=8):
    h,e=np.histogram(x,np.arange(-C,C+1,1.)); m=(e[1:]+e[:-1])/2; X=np.c_[np.ones(len(m)),m/5,(m/5)**2]; w=np.array([np.log(h.mean()+.1),0,0])
    for _ in range(40): p=np.exp(X@w); w+=np.linalg.solve(X.T@(X*p[:,None]),X.T@(h-p))
    return -5*w[1]/(2*w[2]) if w[2]>0 else np.nan
dg=lambda x,y:np.degrees(np.arctan2(x,y)); print('THE HOLE: hits 90 mph up, degrees from the man\'s tracked start to where they are scarcest (error); written the same: old | new; share at the man against beside him')
for d in (j,n): u=lambda:r.uniform(-7.5,7.5,len(d)); d['ds']=dg(d.sx+7,d.sy-6.5); d['tr']=dg(d.ix+7+u(),d.iy-6.5+u())
for p in (4,6):
    for s in 'RL':
        o=[]
        for d in (j,n):
            z=d[d.thru&(d.mph>=90)&(d.pos==p)&(d.stand==s)]
            for c in ('tr','wp'): x=(z[c]-z.ds).values; e=np.nanstd([low(x[r.integers(0,len(x),len(x))]) for _ in range(60)]); o.append('%s %+.1f (%.1f), %.2f'%('tracked' if c=='tr' else 'written',low(x),e,((abs(x)<1.5).sum()/3)/(((abs(x)>=6)&(abs(x)<12)).sum()/12)))
        print('  %s v %s  '%(N[p],s)+' | '.join(o))
