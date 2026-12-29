# second check for answer 24: is the plane-term slope the tilted bat's own geometry (depends on attack angle less launch, stronger at steeper tilt) or attack/tan(tilt) (weaker at steeper tilt)?
import gzip,csv,glob,math
import numpy as np
R=[]
for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-2025-0[5-8].tsv.gz')):
    with gzip.open(f,'rt') as g:
        for r in csv.DictReader(g,delimiter='\t'):
            if r.get('type')!='X': continue
            try:
                ad=float(r['attack_direction']); aa=float(r['attack_angle']); tl=float(r['swing_path_tilt']); bs=float(r['bat_speed']); x=float(r['hc_x']); y=float(r['hc_y']); la=float(r['launch_angle'])
            except: continue
            if bs<60 or not(-15<=la<35): continue
            sp=math.degrees(math.atan2(x-125.42,198.27-y)); R.append((-ad,-sp if r['stand']=='R' else sp,la,bs,aa,tl))
A=np.array(R); print('n',len(A))
def ols(X,y,names):
    X1=np.column_stack([np.ones(len(y))]+X); b=np.linalg.lstsq(X1,y,rcond=None)[0]; e=y-X1@b; se=np.sqrt(np.diag(e@e/(len(y)-X1.shape[1])*np.linalg.inv(X1.T@X1)))
    for n,bb,ss in zip(['middle']+names,b,se): print('    %-34s %+7.3f (%.3f)'%(n,bb,ss))
    print('    sd left %.2f'%e.std())
tr,pull,la,bs,aa,tl=A.T; off=aa-la; tt=np.tan(np.radians(np.clip(tl,5,80)))
print('free: ball to pull on travel, bat, attack angle, launch, tilt'); ols([tr,bs-72,aa-10,la-10,tl-32],pull,['travel','bat mph','attack angle','launch','tilt'])
print('geometry form: (attack less launch) and (attack less launch) x tan(tilt)'); ols([tr,bs-72,off,off*(tt-tt.mean())],pull,['travel','bat mph','attack less launch','... x (tan tilt less its mean)'])
print('artifact form: attack/tan(tilt), plus launch'); ols([tr,bs-72,aa/tt,la-10],pull,['travel','bat mph','attack/tan(tilt)','launch'])
print('by tilt third, slope of pull on (attack less launch), travel and bat held:')
q=np.percentile(tl,[33.3,66.7])
for lo,hi in ((0,q[0]),(q[0],q[1]),(q[1],90)):
    m=(tl>=lo)&(tl<hi); X1=np.column_stack([np.ones(m.sum()),tr[m],bs[m]-72,off[m]]); b=np.linalg.lstsq(X1,pull[m],rcond=None)[0]
    print('    tilt %.0f to %.0f (mean %.1f, tan %.2f): n %d, slope %.3f; at attack = launch the ball is %.1f to pull'%(lo,hi,tl[m].mean(),math.tan(math.radians(tl[m].mean())),m.sum(),b[3],b[0]))
