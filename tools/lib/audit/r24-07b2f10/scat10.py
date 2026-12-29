# 7b2f10 (654), part 3: MLB's own scatter from the hitters' positioning pages (every man, every time up; 10 ft squares; no ball named), so from outside the fit. A group: one hitter, one side, one season, one ROAD park (one fielding club), men on alike. PLANT: the reader on planted scatter; READ: MLB; DIST: a man's distance from his club's usual spot.   python3 -I -W ignore scat10.py MAKE | PLANT | READ | DIST
import sys,glob,json,os; import numpy as np,pandas as pd; from multiprocessing import Pool
PO={5:'third',6:'short',4:'second',3:'first'}; D2=10.; CV=D2**2/12; ST={'0':'nobody on','1':'first only','27':'others'}
def one(f):
    y,b,s=os.path.basename(f)[:-5].split('-'); d=pd.DataFrame(json.load(open(f)).get('positionData') or []); 
    if not len(d): return None
    for c in ('pos_id','start_pos_x','start_pos_y','venue_id'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[d.pos_id.between(3,6)&d.start_pos_y.notna()&d.start_pos_x.notna()&(d.bat_side==s)]; return pd.DataFrame(dict(y=int(y),bat=int(b),R=s=='R',pos=d.pos_id.astype(int),x=d.start_pos_x+5,yy=d.start_pos_y+5,ven=d.venue_id.fillna(-1).astype(int),st=d.group_runners_on_cd.astype(str)))
def load():
    h=pd.read_pickle('/root/w/hp10.pkl'); h['g']=h.groupby(['y','bat','R','ven','st','pos'],sort=False).ngroup(); h['n']=h.groupby('g').x.transform('size'); return h
def axes(h):   # feet across and deep about the group's own mean, turned to the group's own direction
    g=h.groupby('g'); mx,my=g.x.transform('mean').values,g.yy.transform('mean').values; r=np.hypot(mx,my); u,v=h.x.values-mx,h.yy.values-my; return (u*my-v*mx)/r,(u*mx+v*my)/r
def within(a,g): return (a*a).sum()/(len(a)-len(np.unique(g)))     # freed for each group's mean
def plant(h,sa,sd,rng,mix=None):   # the real groups; middles where the real means are, moved anywhere in a square; planted feet across and deep; squared
    ng=h.g.max()+1; k=rng.uniform(-5,5,(ng,2))[h.g.values]; g=h.groupby('g'); mx,my=g.x.transform('mean').values+k[:,0],g.yy.transform('mean').values+k[:,1]; r=np.hypot(mx,my); z=np.ones(len(h))
    if mix: f,t=mix; z=np.where(rng.random(len(h))<f,t,1.); z=z/np.sqrt(1-f+f*t*t)
    a,d=rng.normal(0,1,len(h))*sa*z,rng.normal(0,1,len(h))*sd*z; X,Y=mx+(a*my+d*mx)/r,my+(d*my-a*mx)/r; o=h.copy(); o['x'],o['yy']=np.floor(X/D2)*D2+5,np.floor(Y/D2)*D2+5; return o,np.hypot(a,d)
GR=np.array([0,1,2,2.5,3,3.5,4,5,6,8,10,13,17])
def curve(h,rng):   # what each true sd reads as (variance within groups): both ways at once
    C=[]
    for s in GR: o,_=plant(h,s,s,rng); a,d=axes(o); C.append((within(a,o.g.values),within(d,o.g.values)))
    return np.maximum.accumulate(np.array(C),0)
def back(C,va,vd): return np.interp(va,C[:,0],GR),np.interp(vd,C[:,1],GR)
def boot(h,B=40):   # the within variance's error: hitters drawn again
    a,d=axes(h); g=h.g.values; b=pd.factorize(h.bat)[0]; nb=b.max()+1; sa,sd=np.bincount(b,a*a,nb),np.bincount(b,d*d,nb); n=np.bincount(b,minlength=nb)-pd.DataFrame(dict(b=b,g=g)).drop_duplicates().groupby('b').size().reindex(range(nb)).values; r=np.random.default_rng(1); w=r.multinomial(nb,np.ones(nb)/nb,B); return (w@sa)/(w@n),(w@sd)/(w@n)
if __name__=='__main__':
    W=sys.argv[1]
    if W=='MAKE':
        with Pool(2) as P: h=pd.concat([x for x in P.map(one,sorted(glob.glob('/root/w/hp/*.json')),chunksize=20) if x is not None],ignore_index=True)
        h.to_pickle('/root/w/hp10.pkl'); print('times up a man stands in: %d; hitter-sides %d; at home (club not named) %.1f of 100; men on: %s'%(len(h),h.groupby(['y','bat','R']).ngroups,100*(h.ven==0).mean(),h.st.value_counts(normalize=True).round(3).to_dict())); sys.exit()
    H=load(); H=H[(H.ven>0)&(H.n>=2)]; H['g']=pd.factorize(H.g)[0]
    if W=='PLANT':
        r=np.random.default_rng(3); print('planted, across; deep -> read back (nobody on, short and third) | naive: the square\'s 100/12 taken off')
        for p in (6,5):
            h=H[(H.pos==p)&(H.st=='0')].copy(); h['g']=pd.factorize(h.g)[0]; C=curve(h,r)
            for sa,sd,mix in ((0,0,None),(3,3,None),(6,6,None),(4,8,None),(3,3,(.1,3.)),(5,4,(.1,3.))): o,_=plant(h,sa,sd,r,mix); a,d=axes(o); va,vd=within(a,o.g.values),within(d,o.g.values); print('  %-6s n %6d groups %5d: %g; %g%s -> %.2f; %.2f | %.2f; %.2f'%(PO[p],len(h),h.g.max()+1,sa,sd,' (one in ten 3 times as wide)' if mix else '',*back(C,va,vd),max(va-CV,0)**.5,max(vd-CV,0)**.5))
    if W=='READ':
        print('left about the club\'s usual spot for that hitter, sd in feet, squares out: across (error); deep (error) | by year across; deep')
        r=np.random.default_rng(4)
        for s in ('0','1','27'):
            for p in (5,6,4,3):
                for R in (True,False,None):
                    h=H[(H.pos==p)&(H.st==s)&((H.R==R) if R is not None else True)].copy(); h['g']=pd.factorize(h.g)[0]; C=curve(h,r); f=lambda q:(lambda a,d:back(C,within(a,q.g.values),within(d,q.g.values)))(*axes(q)); A=f(h); ba,bd=boot(h); e=[np.std(back(C,ba,bd)[i]) for i in (0,1)]; yv=[f(h[h.y==y]) for y in (2024,2025,2026)]
                    print('  %-10s %-6s %-8s n %6d: %4.1f (%.1f); %4.1f (%.1f) | %s; %s'%(ST[s],PO[p],{True:'v right',False:'v left',None:'both'}[R],len(h),A[0],e[0],A[1],e[1],' '.join('%.1f'%v[0] for v in yv),' '.join('%.1f'%v[1] for v in yv)))
    if W=='DIST':
        r=np.random.default_rng(5); Q=[10,25,50,75,90,97]; print('a man\'s distance from his club\'s usual spot for that hitter, feet: 10 25 50 75 90 97 as on the page (squares and the mean\'s error in, groups of 5 up) | the planted shape that gives it | its true distances 10 50 90')
        for s in ('0','1','27'):
            for p in (5,6,4,3):
                h=H[(H.pos==p)&(H.st==s)&(H.n>=5)].copy(); h['g']=pd.factorize(h.g)[0]; C=curve(h,r); a,d=axes(h); A=back(C,within(a,h.g.values),within(d,h.g.values)); m=np.percentile(np.hypot(a,d),Q); best=None
                for f,t in ((0,1.),(.05,3),(.05,4),(.1,2.5),(.1,3.5),(.1,5),(.2,2.5),(.2,3.5),(.3,2.5),(.3,4)):
                    o,q=plant(h,*A,r,(f,t) if f else None); x,y=axes(o); k=np.percentile(np.hypot(x,y),Q); l=((k-m)**2).sum()
                    if best is None or l<best[0]: best=(l,f,t,k,np.percentile(q,[10,50,90]))
                yy=[np.percentile(np.hypot(a,d)[(h.y==y).values],[50,90]) for y in (2024,2025,2026)]
                print('  %-10s %-6s n %6d sd %.1f; %.1f: %s | %s: %s | %s | page by year, 50 90: %s'%(ST[s],PO[p],len(h),*A,' '.join('%.1f'%v for v in m),'%d of 100 at %.1f times'%(100*best[1],best[2]) if best[1] else 'one bell',' '.join('%.1f'%v for v in best[3]),' '.join('%.1f'%v for v in best[4]),' '.join('%.1f %.1f'%tuple(v) for v in yy)))
