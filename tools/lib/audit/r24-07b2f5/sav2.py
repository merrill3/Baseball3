# 571, part 3d: Savant's chance as seconds, and which low balls at the lines carry them; and is the ball touched, or turned by something, on its way?   python3 -W ignore sav2.py
from lib71 import *; import glob
d=pd.read_pickle('/root/w9/sav.pkl'); d=d[d.full==0]
C=['game_pk','at_bat_number','des','events','home_team','hit_location','stand','bb_type']; M=pd.concat([pd.read_csv(f,usecols=C,low_memory=False) for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number'])
k=pd.read_pickle('/root/w9/k.pkl'); k=k[k.kind=='b2'].drop_duplicates('ab')[['ab','game_pk','at_bat_number']]; d=d.drop(columns=[c for c in ('game_pk','at_bat_number','home_team') if c in d]).merge(k,on='ab').merge(M,on=['game_pk','at_bat_number'],how='left')
d['defl']=d.des.str.contains('eflect',na=False); lt=lambda p:np.log(p/(1-p))
d['T']=[P0['a']*0 if False else 0 for _ in range(0)] if False else 0
T=run(d.v.values,2,NEW) if False else None
# a runner's seconds from his speed alone: 180 ft; the slope of Savant's log-odds on it is Savant's own scale of a second
z=d[d.has&d.sr.between(.03,.97)&d.m.between(-1.5,1.5)]; rt=180/z.v; X=np.c_[np.ones(len(z)),rt,z.t,z.R/100,z.p.abs()>=38,z.m*0]; b=np.linalg.lstsq(X[:,:5].astype(float),lt(z.sr),rcond=None)[0]; print('log-odds a second of the runner %.2f, of our time in hand %.2f, a 100 ft of throw %.2f, at the lines %+.2f (n %d)'%(b[1],b[2],b[3],b[4],len(z)))
K=abs(b[1]); d['ss']=lt(d.sr.clip(.01,.99))/K
L=d[(d.p.abs()>=38)&(d.la<20)].copy(); L['side']=np.where(L.p<0,'left','right')
def row(n,z):
    h=z[z.has]; u=z[~z.has]; 
    if len(h)<25: return print('    %-26s too few (%d)'%(n,len(h)))
    print('    %-26s %5d | went %3.0f, ours %3.0f | listed %5d: went %3.0f, Savant %3.0f, ours %3.0f | not listed went %3.0f, ours %3.0f'%(n,len(z),100*z.tried.mean(),100*z.ours.mean(),len(h),100*h.tried.mean(),100*h.sr.mean(),100*h.ours.mean(),100*u.tried.mean(),100*u.ours.mean()))
for s in ('left','right'):
    for l,a,b_ in (('under 10',-90,10),('10 to 20',10,20)):
        Z=L[(L.side==s)&L.la.between(a,b_,inclusive='left')]; print(s,'line,',l); row('all',Z); row('a fielder named as deflecting',Z[Z.defl]); 
        for u,v in ((100,190),(190,215),(215,245),(245,275),(275,305),(305,400)): row('mark %d to %d ft'%(u,v),Z[Z.far.between(u,v,inclusive='left')])
        for u,v in ((38,41),(41,43),(43,45),(45,60)): row('mark %d to %d deg'%(u,v),Z[Z.p.abs().between(u,v,inclusive='left')])
        for u,v in ((38,41.5),(41.5,60)):
            for w,x in ((100,230),(230,280),(280,400)): row('%g to %g deg, %d to %d ft'%(u,v,w,x),Z[Z.p.abs().between(u,v,inclusive='left')&Z.far.between(w,x,inclusive='left')])
print('described as'); 
for t in ('line drive','ground ball','ground-rule','deflect','fly ball'): z=L[L.des.str.contains(t,na=False)]; print('  ',t,len(z),'went %.0f'%(100*z.tried.mean()))
print('two samples each: near marks (under 215), left, low'); print('\n'.join(L[(L.side=='left')&(L.la<10)&(L.far<200)].des.head(8).tolist()))
print('\nthe park: went less ours, left and right low balls, 2024-25 against 2026 (does it come back?)')
for s in ('left','right'):
    Z=L[(L.side==s)]; Z=Z.assign(o=Z.tried-Z.ours,near=(Z.far<215)*1.); a=Z[Z.y<2026].groupby('home_team'); b=Z[Z.y==2026].groupby('home_team'); 
    for c in ('o','near'): u,v=a[c].mean(),b[c].mean(); ix=u.index.intersection(v.index); print('  %s %s r %.2f | '%(s,c,np.corrcoef(u[ix],v[ix])[0,1])+' '.join('%s %.0f/%.0f'%(i,100*u[i],100*v[i]) for i in u.sort_values(ascending=False).index if i in ix))
d.to_pickle('/root/w9/sav2.pkl')
