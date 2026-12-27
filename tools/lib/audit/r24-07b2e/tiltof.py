# Part 1.14: what a swing's tilt goes with on MLB's touched balls (2024-25; 2026), so that ours can carry one; and how hitters differ.   python3 tiltof.py
from lib7e import *
for y in ((2024,2025),(2026,)):
    m=have(big(y)); m=m[m.tl.between(3,70)&(m.bat_speed>50)].copy(); m['u']=m.la-m.aa; m['one']=1.; m['L']=1.-m.R; m['z0']=m.z-2.45
    print(y,len(m),'mean %.2f sd %.2f; tan mean %.4f sd %.4f'%(m.tl.mean(),m.tl.std(),np.tan(np.radians(m.tl)).mean(),np.tan(np.radians(m.tl)).std()))
    h=m.groupby('batter').tl; g=h.transform('mean'); n=h.transform('size'); 
    for V in (['z0'],['z0','ins'],['z0','ins','ad'],['z0','ins','ad','aa'],['z0','ins','ad','aa','u'],['z0','ins','ad','aa','u','L','bat_speed','release_speed']):
        X=m[['one']+V].values; b=np.linalg.lstsq(X,m.tl.values,rcond=None)[0]; e=m.tl.values-X@b
        W=m[V]-m.groupby('batter')[V].transform('mean'); bw=np.linalg.lstsq(W.values,(m.tl-g).values,rcond=None)[0]; ew=(m.tl-g).values-W.values@bw; k=(n>200).values; hm=pd.Series(m.tl.values-m[V].values@bw,index=m.index).groupby(m.batter).mean()[m.groupby('batter').size()>200]
        print('  across:',dict(zip(['at']+V,b.round(3))),'left %.2f | within hitter:'%e.std(),dict(zip(V,bw.round(3))),'left %.2f, hitters sd %.2f'%(ew[k].std(),hm.std()))
    X=m[['one','z0']].values
    for a,b in ((-90,-40),(-40,-20),(-20,-8),(-8,8),(8,20),(20,30),(30,45),(45,90)): i=m.u.between(a,b); print('   u %4d %4d tilt less what height says %+.2f'%(a,b,(m.tl[i]-33.0+0*m.z0[i]-(-6.5*m.z0[i])).mean()),end='')
    print()
