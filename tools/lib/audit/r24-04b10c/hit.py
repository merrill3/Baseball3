# Hitters' and pitchers' true spread of chase, swings in the zone and walks (odd and even games), and hard contact by height.   python3 hit.py CACHE BF NAME=DIR,..=BF ..
from eyes import *
def go(nm,d,bf):
    ev=d.events.fillna('').str.strip(); z=(d.x.abs()<=.83)&d.z.between(1.6,3.5); d=d.assign(pa=((ev!='')&(ev!='truncated_pa')).astype(float),bb=(ev=='walk').astype(float),chase=np.where(~z,d.sw,np.nan),zsw=np.where(z,d.sw,np.nan),brk=np.where(~z&(G[d.t.values]==1),d.sw,np.nan),fst=np.where(~z&(G[d.t.values]==0),d.sw,np.nan),o=d.game_pk%2); o=[]
    for who in ('batter','pitcher'):
        k=['src','y',who]; g=d.groupby(k+['o']); t=g[['chase','zsw','brk','fst']].mean(); s=g[['pa','bb']].sum(); t['walk']=s.bb/s.pa; t['pa']=s.pa; t=t.unstack(); t=t[(t.pa.sum(axis=1)>=bf)&(t.pa.min(axis=1)>bf/5)].dropna(); cv=lambda a,b:(t[a][0].cov(t[b][1])+t[a][1].cov(t[b][0]))/2; o.append('%ss %d: chase %.1f, zone swing %.1f, walks %.2f; breaking with fastball chases %+.2f'%(who,len(t),*[100*max(0,cv(a,a))**.5 for a in ('chase','zsw','walk')],cv('brk','fst')/max(1e-9,cv('brk','brk')*cv('fst','fst'))**.5))
    print(nm,'| '.join(o))
def hard(p):
    d=pd.read_csv(p,sep='\t',usecols=['plate_z','launch_speed','description','pitch_type'],low_memory=False); d=d[(d.description=='hit_into_play')]; e=pd.to_numeric(d.launch_speed,errors='coerce'); z=pd.to_numeric(d.plate_z,errors='coerce'); m=e.notna()&z.between(0,4.2); i=np.digitize(z[m],[0,1.2,1.6,2.2,2.9,3.5,4.21])-1; return np.bincount(i,(e[m]>=95).astype(float),6),np.bincount(i,minlength=6)
def H(x):
    with Pool(4) as P: r=P.map(hard,[f for p in x.split(',') for f in sorted(glob.glob(p+'/pitches-*.gz'))])
    a,b=sum(v[0] for v in r),sum(v[1] for v in r); return ' '.join('%.0f (%.0f%%)'%(100*p/q,100*q/b.sum()) for p,q in zip(a,b))
print('true sd, points'); M=load(sys.argv[1]); [go('MLB %d'%y,M[M.y==y],int(sys.argv[2])) for y in (2024,2025,2026)]; print('hard hit % by height (0, 1.2, 1.6, 2.2, 2.9, 3.5 to 4.2 ft) and the share of balls in play: MLB',H(sys.argv[1]))
for a in sys.argv[3:]: n,x,b=a.split('='); go(n,load(x),int(b)); print('  ',n,'hard hit',H(x))
