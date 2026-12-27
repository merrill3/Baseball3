# The same question with launch and speed held: bat's direction against written direction, launch, speed, and whether it was an out. If outs are written off to one side, the out term shows it. python3 -I written2.py
import glob,numpy as np,pandas as pd
from multiprocessing import Pool
C=['events','stand','launch_speed','launch_angle','hc_x','hc_y','attack_direction','plate_x','release_speed','hit_location']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C[2:]:
        if c in d: d[c]=pd.to_numeric(d[c],errors='coerce')
    return d[d.launch_angle.between(-20,6)&(d.launch_speed>=75)&d.hc_x.notna()&d.attack_direction.notna()&d.plate_x.notna()]
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat(P.map(one,sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.gz'))),ignore_index=True)
    d['p']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['hit']=d.events.isin(['single','double','triple']); d['out']=d.events.isin(['field_out','force_out','grounded_into_double_play','double_play','fielders_choice','fielders_choice_out'])
    d=d[(d.hit|d.out)&(d.p.abs()<47)]; print(len(d),'grounders with a bat reading; hit_location present:', 'hit_location' in d)
    import sys; SH=float(sys.argv[1]) if len(sys.argv)>1 else 0.; d['p']=d.p+SH*d.out
    Z={'R':(('the line',-46,-36,4.1),('third baseman',-42,-27,4.1),('shortstop',-24,-10,.9),('second baseman',2,20,7.2),('first baseman',26,40,2.8)),'L':(('third baseman',-34,-16,-.1),('shortstop',-14,2,-1.8),('second baseman',14,30,4.3),('first baseman',30,44,.2))}
    for R in 'RL':
        q=d[d.stand==R].copy(); 
        print('\n%s-handed batters: degrees of field the outs sit off the hits written in the same place (- toward third base), launch, speed and pitch place held | what 539 says the writing is off by'%R)
        for n,lo,hi,told in Z[R]:
            k=q[(q.p>=lo)&(q.p<hi)]; pc=k.p-k.p.mean(); la=k.launch_angle-k.launch_angle.mean(); ev=k.launch_speed-k.launch_speed.mean()
            X=np.c_[np.ones(len(k)),pc,pc**2,pc**3,la,la**2,ev,ev**2,la*pc,ev*pc,la*ev,k.plate_x,k.plate_x*pc,k.out*1.]
            b,res,rk,sv=np.linalg.lstsq(X,k.attack_direction.values,rcond=None); r=k.attack_direction.values-X@b; cov=np.linalg.inv(X.T@X)*r.var(); 
            # slope of bat on field from hits only, same controls
            h=k[k.hit]; hp=h.p-k.p.mean(); Xh=np.c_[np.ones(len(h)),hp,h.launch_angle-k.launch_angle.mean(),h.launch_speed-k.launch_speed.mean(),h.plate_x]; sl=np.linalg.lstsq(Xh,h.attack_direction.values,rcond=None)[0][1]
            print('   %-15s written %4d to %3d: outs %5d, hits %5d | out term %+5.2f bat (error %.2f); a degree of field = %.2f bat | so written outs are off by %+5.1f (error %.1f) | 539: %+4.1f'%(n,lo,hi,k.out.sum(),k.hit.sum(),b[-1],np.sqrt(cov[-1,-1]),sl,-b[-1]/sl,np.sqrt(cov[-1,-1])/abs(sl),told))
