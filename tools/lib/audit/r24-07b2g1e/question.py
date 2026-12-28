# 7b2g1e part 3: the tables for the outside question: left-handed hitters, slow pitches: where the ball is met against left-handers and right-handers, everything the point knows held, by slices; 10 25 50 75 90; both sides beside.   python3 -W ignore question.py [2026]
from grid import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); L0=pd.read_pickle('/root/w/lead.pkl'); d=L0[L0.yr.isin(Y)&(L0.bat_speed>=60)&(L0.c>0)].copy(); d['same']=d.same.astype(bool); d=d[d.groupby('id').v.transform('size')>=60]; V=lambda c:d[c].values.astype(float); sl=np.clip((V('gap')-1.5)/5,0,1); two=lambda x:np.column_stack([x*(1-sl),x*sl]); cnt=np.column_stack([((d.strikes==s)&(d.balls==b))*1. for s in range(3) for b in range(4)][1:]); g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda M:M-np.column_stack([np.bincount(g,M[:,j])/n for j in range(M.shape[1])])[g]
X=np.column_stack([S(V('gap'),12),V('v'),two(V('ins')),two(V('z')),two(V('ins')**2),two(V('z')**2),cnt,two(V('rise')),two(V('tow')),two(V('rs')),np.column_stack([(d.k==k)*1. for k in range(1,6)])]); D4=np.column_stack([(d.same&d.R&(sl>.5)),(d.same&d.R&(sl<=.5)),(d.same&~d.R&(sl>.5)),(d.same&~d.R&(sl<=.5))])*1.; b=np.linalg.lstsq(dm(np.column_stack([X,D4])),dm(V('front')[:,None])[:,0],rcond=None)[0]; r=V('front')-X@b[:X.shape[1]]; r=r-dm(D4)@b[X.shape[1]:]*0; own=pd.Series(r-D4@b[X.shape[1]:]).groupby(g).transform('mean').values; d['e']=r-own
se=lambda x,y:np.hypot(x.std()/len(x)**.5,y.std()/len(y)**.5); print('##',Y,'| own hand less other, inches farther out in front, same hitter, all else held: middle by 10 25 50 75 90 (error of the mean; own-hand balls)')
def row(l,m,s):
    o=[]
    for R in (False,True):
        q=d[m&(d.R==R)&s]; a,c=q[q.same].e,q[~q.same].e; o.append('%-5s %s (%.2f; %d)'%('right' if R else 'left',T(q5(a)-q5(c),'%+5.1f'),se(a,c),len(a)) if min(len(a),len(c))>=300 else '%-5s         too few          '%('right' if R else 'left'))
    print('  %-34s %s'%(l,' | '.join(o)))
al=d.v>0
for t0,s in (('SLOW, over 3 mph under his fastball',d.gap>3),('NEAR HIS FASTBALL',d.gap<=3)):
    print(t0); row('all',al,s)
    for c,B,u in (('gap',[3,6,9,12,16,30] if t0[0]=='S' else [-9,0,1.5,3],'mph under'),('ins',[-3,-.8,-.3,.2,.7,3],'ft inside'),('z',[0,1.6,2.2,2.8,3.4,6],'ft high'),('tow',[-30,-10,-3,3,10,30],'in of break toward him'),('rise',[-30,-6,0,6,12,30],'in of rise'),('strikes',[-.5,.5,1.5,2.5],'strikes'),('front',[-20,18,27,36,80],'(place itself)')):
        if c=='front': continue
        for a,z in zip(B,B[1:]): row('%g to %g %s'%(a,z,u),(d[c]>=a)&(d[c]<z),s)
