# 7b2f8 (631), 3: where a hit's direction should be read, on the right side: the bat (540's test, whole games held out; errors by games drawn again), the lines, and the hole in the hits against the man's own start.   run.py ref8.py BAT|LINES|HOLE
import sys; import numpy as np,pandas as pd; W=sys.argv[1]
q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); h=pd.read_pickle('/root/w/ht.pkl'); S=np.fromfile('/root/w/st-M.f32','f4').reshape(-1,16)
for c in 'hx hy hsx hsy hp htr t'.split(): q[c]=h[c].values
for m,p in enumerate((3,4,5,6)): q["s%d"%p]=S[:,4*m]
b=pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab')[['attack_direction','plate_x','plate_z','release_speed']]; q=q.drop(columns='release_speed').join(b,on='ab')
if W=='BAT':
    q=q[q.attack_direction.notna()&q.plate_x.notna()&q.release_speed.notna()&(q.ev>=75)&(q.la>-20)].copy(); q['tm']=np.where(q.pos>=7,np.degrees(np.arctan2(q.hx,q.hy)),np.degrees(np.arctan2(q.cx,q.cy)))
    G=lambda v:np.round(np.asarray(v,float)/15)*15
    def C(z): la,ev=z.la/10,(z.ev-90)/10; return np.c_[np.ones(len(z)),la,la**2,ev,ev**2,la*ev,z.plate_x,z.plate_z,z.release_speed/10,z.plate_x*la]
    def left(z,cols,man=None):   # squared misses of the bat's direction, each fold of games foretold from the others
        X=C(z); 
        for c in cols: v=z[c].values/10; X=np.c_[X,v,v**2,v*z.plate_x]
        if man is not None: X=np.c_[X,z[man]/10]
        y=z.attack_direction.values; f=(z.game_pk.values//1)%5; e=np.zeros(len(z))
        for k in range(5): u=f!=k; e[~u]=(y[~u]-X[~u]@np.linalg.lstsq(X[u],y[u],rcond=None)[0])**2
        return e
    r=np.random.default_rng(3)
    def line(n,z,man=None):
        if len(z)<300: print('  %-42s n %d: too few'%(n,len(z))); return
        L=[left(z,c,man) for c in ([],['tm'],['p'],['tm','p'])]; g=np.unique(z.game_pk.values,return_inverse=True)[1]; D=[np.bincount(g,L[1]-L[2]),np.bincount(g,L[1]-L[3]),np.bincount(g,L[2]-L[3])]; N=np.bincount(g); I=r.integers(0,len(N),(400,len(N))); sd=[np.std(d[I].sum(1)/N[I].sum(1)) for d in D]; s=L[1].mean()**.5
        print('  %-42s n %5d | left over: none %.2f, tracked %.2f, written %.2f, both %.2f | tracked worse than written by %+.3f (%.3f) degrees | written adds to tracked %.3f (%.3f), tracked adds to written %.3f (%.3f)'%(n,len(z),*[e.mean()**.5 for e in L],(L[1]-L[2]).mean()/2/s,sd[0]/2/s,(L[1]-L[3]).mean()/2/s,sd[1]/2/s,(L[2]-L[3]).mean()/2/s,sd[2]/2/s))
    j=q[(q.pos>=7)&(q.htr==1)]; j=j.assign(m=(j.tm+j.p)/2); mx=lambda z,a,b:z[(z.m>=a)&(z.m<b)]
    print('HITS THROUGH, pairs alone on their key; zones by the mean of the two readings against the men\'s usual spots')
    for s in (True,False):
        z=j[j.R==s]; n='RL'[not s]
        line(n+' every direction',z); line(n+' second base to the second baseman',z[(z.m>=0)&(z.m<z.s4)]); line(n+' second baseman to first baseman',z[(z.m>=z.s4)&(z.m<z.s3)]); line(n+' first baseman to the line',z[z.m>=z.s3]); line(n+' whole right side',z[z.m>=0]); line(n+' left side',z[z.m<0])
        for y in (2024,2025,2026): line(n+' right side %d'%y,z[(z.m>=0)&(z.y==y)])
    j=q[(q.pos.between(3,6))&(q.how==1)&(q.hit==0)]; print('OUTS, the man\'s own start (tracked) held, so that a point drawn to the man gains nothing by it')
    k=pd.read_pickle('/root/w/j.pkl'); k['ab']=k.game_pk*1000+k.at_bat_number; k=k[k.hit==0].drop_duplicates('ab',keep=False).set_index('ab'); j=j.join(np.degrees(np.arctan2(k.sx+7,k.sy-6.5)).rename('man'),on='ab'); j=j[j.man.notna()]
    for s in (True,False):
        for p,n in ((5,'3B'),(6,'SS'),(4,'2B'),(3,'1B')): line('RL'[not s]+' '+n,j[(j.R==s)&(j.pos==p)],'man')
if W=='LINES':
    d=pd.read_pickle('/root/w/lowc.pkl'); d=d[d.la<10]; m=np.where(d.cx.notna(),np.degrees(np.arctan2(d.cx,d.cy)),np.nan); f=d.pos.between(3,6); print('fair low balls put past a line, of 1,000 (third base side; first base side)')
    for n,k in (('all years',d.y>0),*((str(y),d.y==y) for y in (2024,2025,2026))):
        c=lambda v,k:'%.1f; %.1f'%(1000*(v[k]<-45).mean(),1000*(v[k]>45).mean()); a=f&(d.hit==0)&k; ih=f&(d.hit==1)&k; t=(d.pos>=7)&k; print('  %-9s infielders\' outs: written %s, square\'s middle %s, spread %s | infield hits: written %s, middle %s | hits through: written %s'%(n,c(d.p,a),c(m,a),c(d.q,a),c(d.p,ih),c(m,ih),c(d.p,t)))
    for z,n in ((q.htr.isin([1,2]),'joined'),(q.htr==1,'alone')): g=np.degrees(np.arctan2(q.hx,q.hy)); print('  hits through (%s, n %d): Savant\'s middle %.1f; %.1f, spread %.1f; %.1f, written %.1f; %.1f'%(n,z.sum(),*[1000*(v[z]*s>45).mean() for v in (g,q.t,q.p) for s in (-1,1)]))
    z=q[q.htr==1]; g=np.degrees(np.arctan2(z.hx,z.hy)); print('  hits through within 10 degrees of a line by both readings: written less tracked, degrees: third-base line %+.1f (n %d), first-base line %+.1f (%d)'%(*[v for s in (-1,1) for k in [((z.p*s)>30)&((g*s)>30)] for v in ((z.p-g)[k].mean(),k.sum())],))
if W=='HOLE':
    o=pd.read_pickle('/root/w/j.pkl'); o['ab']=o.game_pk*1000+o.at_bat_number; o=o[(o.launch_angle<10)&(o.mph>=90)].copy(); o['R']=o.stand=='R'; o['ds']=np.degrees(np.arctan2(o.sx+7,o.sy-6.5)); r=np.random.default_rng(1); j2=lambda v,w:np.degrees(np.arctan2(v+r.uniform(-7.5,7.5,len(o)),w+r.uniform(-7.5,7.5,len(o)))); o['tr']=j2(o.ix+7,o.iy-6.5); o['t0']=o.tp
    out=o[(o.hit==0)]; th=o[(o.hit==1)&(o.hit_location>=7)]; print('90 mph up. Hits through by degrees from the man charged (his tracked start), + toward right field; the hole\'s middle: where hits on the two sides of it are as thick (hits per out beside it)')
    B=np.arange(-14,15,2.)
    # hits alone (no outs in it): counts by 1 degree within C of the man, exp(a + bx + cx^2): the low point; and how thick hits are within 1.5 degrees of the man against 6 to 12 degrees off
    def low(x,C=8):
        h,e=np.histogram(x,np.arange(-C,C+1,1.)); m=(e[1:]+e[:-1])/2; X=np.c_[np.ones(len(m)),m/5,(m/5)**2]; w=np.array([np.log(h.mean()+.1),0,0])
        for _ in range(40): p=np.exp(X@w); w+=np.linalg.solve(X.T@(X*p[:,None]),X.T@(h-p))
        return -5*w[1]/(2*w[2]) if w[2]>0 else np.nan
    thick=lambda x:((np.abs(x)<1.5).sum()/3)/(((np.abs(x)>=6)&(np.abs(x)<12)).sum()/12)
    def say(n,x): bs=[low(x[r.integers(0,len(x),len(x))]) for _ in range(100)]; print('     %-34s %s | hole at %+.1f (%.1f) | at the man, share of the thickness beside him %.2f'%(n,' '.join('%4d'%c for c in np.histogram(x,B)[0]),low(x),np.nanstd(bs),thick(x)))
    print('   two degrees a step from -14 to 14')
    for p,n in ((5,'3B'),(6,'SS'),(4,'2B')):
        for s in (True,False):
            a=th[(th.pos==p)&(th.R==s)]; print('  %s v %s, hits %d'%(n,'RL'[not s],len(a))); say('MLB tracked',(a.tr-a.ds).values); say('MLB written',(a.wp-a.ds).values)
            for y in ((2024,2025),(2026,)): z=a[a.y.isin(y)]; print('        hole, %s: tracked %+.1f, written %+.1f'%('-'.join(map(str,y)),low((z.tr-z.ds).values),low((z.wp-z.ds).values)))
    # ours, where the truth is known: P0's own plays, charged as Savant charges, his start on its square, the hit's line exact, on its square
    sys.argv=['x','P0-M','YEARS=2024,2025,2026']; from ruler import oursown,GX,GY
    o=oursown('P0-M'); o=o[(o.ev>=90)&o.thru&(o._==0)] if '_' in o else o[(o.ev>=90)&o.thru]; ds=np.degrees(np.arctan2(GX(o.sx_),GY(o.sy_))); g=np.degrees(np.arctan2(o.ix_,o.iy_)); c=np.degrees(np.arctan2(GX(o.ix_)+r.uniform(-7.5,7.5,len(o)),GY(o.iy_)+r.uniform(-7.5,7.5,len(o))))
    for p,n in ((5,'3B'),(6,'SS'),(4,'2B')):
        for s in (True,False): k=((o.pos==p)&(o.R==s)).values; print('  ours (P0) %s v %s'%(n,'RL'[not s])); say('the truth',np.asarray(g-ds)[k]); say('on squares',np.asarray(c-ds)[k])
