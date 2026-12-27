# 7b2e: is 537's "our bats are turned farther" the recorder's? rec.sh wrote ad with SWING.dir's slopes (2.302 an inch, 3.1 a foot, +.2); the rule in play uses steer's (2.037, 2.744, -.023).   python3 check1.py F32 ..
import sys; sys.path.insert(0,'../r24-07b2c'); from replay import *
o=ours(*sys.argv[1:]); o['ad2']=S['per']*(o.front-28.8)+S['foot']*o.ins+S['mean']; print('recorded ad = dir\'s formula, largest miss %.4f'%(o.ad-(2.302*(o.front-28.8)+3.1*o.ins+.2)).abs().max())
m=mlb((2024,2025)); m6=mlb((2026,)); q=lambda v:' '.join('%6.1f'%x for x in np.quantile(v,[.05,.2,.5,.8,.95]))
def mid(d,ad): u=(d.la-d.aa).values; return S['A']+S['bat']*ad+S['inside']*d.ins-S['topped']*u-(S['under']-S['topped'])*soft(u)
F=lambda d:d.la.between(18,36)&(d.ev>=98)
for n,d,c in (('MLB 24-25',m[m.fair],'ad'),('MLB 26',m6[m6.fair],'ad'),('ours, as recorded',o[o.r==2],'ad'),('ours, as played',o[o.r==2],'ad2')):
    d=d.dropna(subset=['ad','aa','ins','la','ev']); 
    for k,z in (('hard 18-36',d[F(d)]),('hard 20-40',d[d.la.between(20,40)&(d.ev>=98)]),('all fair',d)): M_=mid(z,z[c]); print('%-18s %-11s n %6d | attack direction sd %.2f: %s | the middle sd %.2f: %s'%(n,k,len(z),z[c].std(),q(z[c]),M_.std(),q(M_)))
