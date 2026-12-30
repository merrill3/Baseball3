# 7b2f24 (693), part 3: misplays by exit speed and by the ball's time to the man.   python3 -I -W ignore p3.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib24 import *
m=placed(mlb()); m=m[m.man.between(3,6)&~m.of].copy(); o=ours('t5'); o=o[(o.la<9.5)&o.man.between(3,6)&(o.t>0)].copy(); o['h2f']=np.nan
m['r']=np.hypot(m.px,m.pz); o['r']=np.hypot(o.x,o.z); m['raw']=m.r/(m.ev*1.4667); o['raw']=o.r/(o.ev*1.4667); o['q']=o.t/o.raw
key=lambda d:np.clip(d.ev//10,3,11)*100+np.digitize(d.la,[-50,-35,-20,-10,-5,0,5])*10+np.digitize(d.r,[70,100,115,130,145]); M=o.groupby(key(o)).q.agg(['median','size']); M=M['median'][M['size']>=20]; F=o.groupby(np.clip(o.ev//10,3,11)).q.median()
tm=lambda d:d.raw*key(d).map(M).fillna(np.clip(d.ev//10,3,11).map(F)); m['t']=tm(m); g=tm(o); print('MLB %d, ours %d. map on ours: true less mapped s'%(len(m),len(o)),pct(o.t-g),'| the same map on MLB: seconds by man',{n:pct(m.t[m.man==p]) for p,n in N4},'ours',{n:pct(o.t[o.man==p]) for p,n in N4})
m['he']=m.hit|m.err; o['he']=o.hit|o.err; T=np.r_[0,np.percentile(m.t,[20,40,60,80]),99]; V=[0,70,80,90,100,200]
def cell(d,w):
    n=len(d); p=d[w].mean() if n else np.nan; v=[d[w][d.y==y].mean() for y in d.y.unique()]; return 100*p,100*max(np.sqrt(max(p*(1-p),1e-4)/max(n,1)),np.std(v,ddof=1)/np.sqrt(len(v)))
for w,nm in (('err','errors alone'),('he','hits and errors')):
    for c,B,x in (('t',T,'time, s'),('ev',V,'exit speed')):
        ok=0; X=0; print('\n%s of 100 had, by %s: MLB (error) ours | first, second, third, short | furthest from the four\'s mean, errors'%(nm,x))
        for l,h in zip(B,B[1:]):
            a=[cell(m[(m.man==p)&(m[c]>=l)&(m[c]<h)],w) for p,_ in N4]; b=[cell(o[(o.man==p)&(o[c]>=l)&(o[c]<h)],w) for p,_ in N4]; q=np.mean([v[0] for v in a]); z=[(v[0]-q)/v[1] for v in a]; good=max(map(abs,z))<=2; ok+=good; X+=sum(np.square(z))
            print('  %.2f '%l+' | '.join('%.1f (%.1f) %.1f'%(*u,v[0]) for u,v in zip(a,b))+' | '+' '.join('%+.1f'%v for v in z)+(' agree' if good else ''))
        print('  bands that agree: %d of 5; sum of squares %.0f'%(ok,X))
print('\nboth held: MLB errors of 100, third less short, second less short, inside time by speed (5 x 5 cells, weighted by the pair\'s balls); before: '); ct=np.digitize(m.t,T[1:-1])*5+np.digitize(m.ev,V[1:-1])
for w in ('err','he'):
    for p,q in ((5,6),(4,6),(3,6)):
        for nme,kk in (('raw',ct*0),('time',ct//5),('speed',ct%5),('both',ct)):
            s=0;W_=0;v=0
            for i in np.unique(kk): A,B=m[(kk==i)&(m.man==p)][w],m[(kk==i)&(m.man==q)][w]; 
            for i in np.unique(kk):
                A,B=m[(kk==i)&(m.man==p)][w],m[(kk==i)&(m.man==q)][w]
                if min(len(A),len(B))<30: continue
                n=len(A)*len(B)/(len(A)+len(B)); s+=n*(A.mean()-B.mean()); W_+=n; v+=n*n*(A.var()/len(A)+B.var()/len(B))
            print('  %s %s less short, %s: %+.2f (%.2f)'%(w,dict(N4)[p],nme,100*s/W_,100*np.sqrt(v)/W_),end=' ;')
        print()
# hits by the batter's thirds inside time bands: ours needs the batter's seconds (rec15's rows)
sys.path.insert(0,'../r24-07b2f23'); L=[]
for s in SE: a=np.fromfile(W+'s15/t5-%d.f32'%s,'f4').reshape(-1,31).astype(float); x=np.fromfile(W+'s15/t5-%d.f32.x'%s,'f4').reshape(-1,3).astype(float); q=np.fromfile(W+'s15/t5-%d.f32.q'%s,'f4').reshape(-1,40); L.append(np.c_[a[:,1],a[:,2],a[:,3]+1,a[:,16],x[:,0],x[:,1],np.full(len(a),s)])
u=pd.DataFrame(np.concatenate(L),columns='la code man t h2f lost y'.split()); u=u[(u.la<9.5)&u.man.between(3,6)&(u.t>0)]; u['hit']=u.code>=8; E=np.nanpercentile(m.h2f,[33.3,66.7]); print('\nhits of 100 had by fast, middle, slow batters (cut %.2f %.2f) inside time bands: MLB; ours; ours with no misplay'%tuple(E)); cl=u[u.lost==0]
f=lambda d,p,l,h:' '.join('%.1f'%(100*d.hit[(d.man==p)&(d.t>=l)&(d.t<h)&(d.h2f>=a)&(d.h2f<b)].mean()) for a,b in ((0,E[0]),(E[0],E[1]),(E[1],99)))
for p,n in N4[1:]: print('  %-7s'%n+' | '.join('%.2f: %s; %s; %s'%(l,f(m,p,l,h),f(u,p,l,h),f(cl,p,l,h)) for l,h in zip(T,T[1:])))
