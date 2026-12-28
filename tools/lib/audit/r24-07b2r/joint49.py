# 7b2r, 549b: the turn beside what goes with it (feet of throw, his arm), all in one fit: seconds added to our clock = c + h x ramp(angle) + g x (feet - 280)/50 + a x (arm - 88)/5.   python3 -W ignore joint49.py
from turn49 import *
def shift(x,q,ramp): return x.m+q[0]*ramp(x.A)+q[1]*(x.L-280)/50+q[2]*(x.arm-88)/5
def fit4(x,use,ramp=share):
    idx=[i for i in range(3) if use[i]]
    def cost(z,full=False):
        q=np.zeros(3); q[idx]=z[5:]; C=cells(x.assign(m=shift(x,q,ramp))); return nll(z[:5],C)
    p0=best(cells(x))[0]; return nm(cost,np.r_[p0,[.1]*len(idx)],500),idx
if __name__=='__main__':
    rng=np.random.default_rng(3)
    for k in ('f3h','f2t'):
        m=MM[(MM.kind==k)&(MM.la<=50)&MM.L.between(170,360)]; print('\n== '+KN[k]+', throws of 170 to 360 ft')
        for n,x in (('24-25',m[m.y.isin([2024,2025])]),('2026',m[m.y==2026]),('six',m)):
            b=best(cells(x))[1]
            for t,u in (('turn alone',(1,0,0)),('feet alone',(0,1,0)),('arm alone',(0,0,1)),('all three',(1,1,1))):
                (z,l),idx=fit4(x,u); e=''
                if t=='all three' and n!='six': Bz=[fit4(x.iloc[rng.integers(0,len(x),len(x))],u)[0][0] for _ in range(4)]; e=' errors about '+' '.join('%.2f'%v for v in np.std(Bz,0,ddof=1)[[0,5,6,7]])
                q=np.zeros(3); q[idx]=z[5:]; print('  %-6s %-11s better by %5.1f | clock %+.2f, turn (120 up) %+.2f, 50 ft more %+.2f, 5 mph more %+.2f, asks %+.2f%s'%(n,t,b-l,z[0],*q,z[3],e),flush=True)
