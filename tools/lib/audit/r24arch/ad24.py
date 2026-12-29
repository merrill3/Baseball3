# test of outside answer 24: what moves the ball's pull at a given attack_direction. Counts and fits only.
import gzip,csv,glob,math,collections
import numpy as np
R=[]
for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-2025-0[5-8].tsv.gz')):
    with gzip.open(f,'rt') as g:
        for r in csv.DictReader(g,delimiter='\t'):
            if r.get('type')!='X': continue
            try:
                ad=float(r['attack_direction']); aa=float(r['attack_angle']); tl=float(r['swing_path_tilt']); bs=float(r['bat_speed'])
                x=float(r['hc_x']); y=float(r['hc_y']); la=float(r['launch_angle']); rs=float(r['release_speed']); px=float(r['plate_x']); iy=float(r['intercept_ball_minus_batter_pos_y_inches'])
            except: continue
            sp=math.degrees(math.atan2(x-125.42,198.27-y)); pull=-sp if r['stand']=='R' else sp
            R.append((-ad,pull,la,bs,rs,aa,tl,px,iy,r['batter'],r['stand']))
A=np.array([r[:9] for r in R],float); bat=np.array([r[9] for r in R])
print('balls in play with bat tracking',len(A)); nm=['travel to pull','ball to pull','launch','bat speed','pitch speed','attack angle','tilt','plate_x','intercept y in']
for i,n in enumerate(nm): print('  %-16s mean %6.1f sd %5.1f  10 50 90: %6.1f %6.1f %6.1f'%(n,A[:,i].mean(),A[:,i].std(),*np.percentile(A[:,i],[10,50,90])))
plane=A[:,5]/np.tan(np.radians(np.clip(A[:,6],5,80)))
def ols(X,y,names,tag):
    X1=np.column_stack([np.ones(len(y))]+X); b,res,rk,sv=np.linalg.lstsq(X1,y,rcond=None); e=y-X1@b; s2=e@e/(len(y)-X1.shape[1]); se=np.sqrt(np.diag(s2*np.linalg.inv(X1.T@X1)))
    print(tag,'n',len(y),'sd left %.1f'%e.std()); 
    for n,bb,ss in zip(['at the middle']+names,b,se): print('    %-22s %+7.3f (%.3f)'%(n,bb,ss))
def demean(v,g):
    o=v.copy().astype(float); idx=collections.defaultdict(list)
    for i,k in enumerate(g): idx[k].append(i)
    for k,ii in idx.items(): o[ii]-=v[ii].mean()
    return o
for (lo,hi) in ((4,10),(-10,0),(10,25)):
    m=(A[:,2]>=lo)&(A[:,2]<hi)&(np.abs(A[:,7])<=.25)&(A[:,3]>=60)
    a=A[m]; pl=plane[m]
    ols([a[:,0],a[:,3]-72,a[:,4]-90,pl-pl.mean()],a[:,1],['per deg of travel','per mph of bat','per mph of pitch','per deg of plane term'],'launch %d to %d, middle of the plate: ball to pull ='%(lo,hi))
    print('    plane term here: mean %.1f sd %.1f'%(pl.mean(),pl.std()))
    g=bat[m]; ols([demean(a[:,0],g),demean(a[:,3],g),demean(a[:,4],g),demean(pl,g)],demean(a[:,1],g),['per deg of travel','per mph of bat','per mph of pitch','per deg of plane term'],'   the same within hitters:')
# near travel 0 only, by bat-speed band and by plane-term band
m=(A[:,2]>=4)&(A[:,2]<10)&(np.abs(A[:,0])<=3)
for lo,hi in ((50,65),(65,70),(70,75),(75,90)):
    k=m&(A[:,3]>=lo)&(A[:,3]<hi); print('travel within 3 of zero, launch 4 to 10, bat %d to %d mph: n %d, ball to pull %.1f (%.1f)'%(lo,hi,k.sum(),A[k,1].mean(),A[k,1].std()/math.sqrt(max(1,k.sum()))))
for lo,hi in ((-40,5),(5,15),(15,25),(25,80)):
    k=m&(plane>=lo)&(plane<hi); print('travel within 3 of zero, launch 4 to 10, plane term %d to %d: n %d, ball to pull %.1f (%.1f)'%(lo,hi,k.sum(),A[k,1].mean(),A[k,1].std()/math.sqrt(max(1,k.sum()))))
for lo,hi in ((60,82),(82,90),(90,95),(95,105)):
    k=m&(A[:,4]>=lo)&(A[:,4]<hi); print('travel within 3 of zero, launch 4 to 10, pitch %d to %d mph: n %d, ball to pull %.1f (%.1f)'%(lo,hi,k.sum(),A[k,1].mean(),A[k,1].std()/math.sqrt(max(1,k.sum()))))
# travel against depth, within hitters, fastballs over the middle
m=(A[:,4]>=91)&(np.abs(A[:,7])<=.35)&(A[:,3]>=60); g=bat[m]
ols([demean(A[m,8],g)],demean(A[m,0],g),['travel per inch of depth'],'within hitters, pitches 91 mph up over the middle:')
ols([plane-plane.mean()],A[:,0],['travel per deg of plane term'],'all balls: travel to pull =')
