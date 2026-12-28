import sys; from g3 import *; EB=np.r_[0,40:121:5]
for y in ((2024,2025),(2026,)):
    m=fair(real(y))
    for a in ('g8a','jam','jampl'):
        v=[wrong(fair(played(a,[s])).ev,m.ev,EB) for s in range(104,108)]; al=fair(played(a,range(104,108))); print(y,a,'fit by season',T(v,'%.2f'),'mean %.2f (%.2f); pooled %.2f; room to 1.8 pooled %+.2f'%(np.mean(v),np.std(v,ddof=1)/2,wrong(al.ev,m.ev,EB),1.8-wrong(al.ev,m.ev,EB)))
m=fair(real((2024,2025))); a,b=[m[m.yr==y].ev for y in (2024,2025)]; print('MLB 2024 against 2025 by the same measure %.2f; even against odd games %.2f'%(wrong(a,b,EB),wrong(m[m.game_pk%2==0].ev,m[m.game_pk%2==1].ev,EB)))
