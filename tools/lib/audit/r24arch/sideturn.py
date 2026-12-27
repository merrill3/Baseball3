# MLB's carry by where the ball landed (toward pull +), by launch band, brought to 98 mph and the band's middle; beside sideturn.js land
import glob,sys,numpy as np,pandas as pd
from multiprocessing import Pool
C=['events','stand','launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc','home_team','bb_type']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C[2:7]: d[c]=pd.to_numeric(d[c],errors='coerce')
    return d[d.launch_angle.between(10,40)&d.launch_speed.between(93,103)&d.hit_distance_sc.notna()&d.hc_x.notna()&(d.home_team!='COL')]
if __name__=='__main__':
    yrs=sys.argv[1] if len(sys.argv)>1 else '202[45]'
    with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*.gz'%yrs))),ignore_index=True)
    raw=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['p']=np.where(d.stand=='R',-raw,raw)
    print('n',len(d))
    for lo,hi,mid in ((10,14,12),(14,18,16),(18,22,20),(22,26,24),(26,30,28),(30,35,32.5),(35,40,37.5)):
        q=d[(d.launch_angle>=lo)&(d.launch_angle<hi)]
        # slopes of carry on exit speed and launch within the band, landing direction held (dummies)
        b=((q.p+45)//10).clip(0,8).astype(int); X=np.c_[q.launch_speed-98,q.launch_angle-mid,np.eye(9)[b]]; co=np.linalg.lstsq(X,q.hit_distance_sc,rcond=None)[0]
        row=[]; ns=[]
        for k in range(9):
            m=(b==k)&(q.p>=-45)&(q.p<45); row.append('%3.0f'%co[2+k] if m.sum()>=40 else '  -'); ns.append(m.sum())
        print('%4s MLB              %s   | ft a mph %.1f, a degree %.1f | n %s'%(mid,' '.join(row),co[0],co[1],' '.join(map(str,ns))))
