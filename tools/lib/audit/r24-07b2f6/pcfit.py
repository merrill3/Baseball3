# 7b2f6c (574), 3: each arm's shares of chops (launch under -30, 0 to 80 mph) the pitcher and the catcher have, and how far out (middle ft), against MLB's: one misfit in shares and one in feet, by 12 cells. Hits are not in it; they are printed beside it.   python3 -W ignore pcfit.py ARM .. [YEARS=2026]
from pc import *
m=next(sets())[1]; CE_=[(a,b,c,e) for a,b in ((0,50),(50,65),(65,80)) for c,e in ((-91,-60),(-60,-45),(-45,-30))]; S_=lambda d,k:d[(d.ev>=k[0])&(d.ev<k[1])&(d.la>=k[2])&(d.la<k[3])]
print(YR,'cells',CE_); T=lambda d:[(100*(z.pos==1).mean(),z.r_[z.pos==1].median(),100*(z.pos==2).mean(),z.r_[z.pos==2].median() if (z.pos==2).sum()>19 else np.nan,100*(z.hit>0).mean(),100*(z.hit[z.pos.between(3,6)]>0).mean(),len(z)) for z in (S_(d,k) for k in CE_)]
M=np.array(T(m)); pr=lambda n,a:print('%-5s P %s | P ft %s | C %s | C ft %s | hits %s | an infielder\'s %s'%(n,*(' '.join('%3.0f'%v if v==v else '  .' for v in a[:,i]) for i in range(6))))
pr('MLB',M)
for n in ARM:
    a=np.array(T(our(n))); w=M[:,6]; sh=np.sqrt((w*((a[:,0]-M[:,0])**2+(a[:,2]-M[:,2])**2)).sum()/w.sum()); ft=np.sqrt(np.nansum(w*(a[:,1]-M[:,1])**2)/w.sum()); pr(n,a); print('      misfit: shares %.1f of 100, pitcher\'s feet %.1f'%(sh,ft))
