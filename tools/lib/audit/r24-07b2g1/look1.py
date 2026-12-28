from lib46 import *
m=real(); r=np.linalg.lstsq
def fit(d,c,X): A=np.c_[np.ones(len(d)),d[X]]; b=r(A,d[c],rcond=None)[0]; e=d[c]-A@b; return b,e.std(),1-e.var()/d[c].var()
for n,d in [('MLB',m)]+([('ours',(lambda o:o[o.fair])(ours('r2','104 105 106 107')))] if len(sys.argv)>1 else []):
    print(n,len(d)); print('  fronts',T(q5(d.front)),'corr ad/front %.3f aa/front %.3f ad/aa %.3f'%(d.ad.corr(d.front),d.aa.corr(d.front),d.ad.corr(d.aa)))
    for R in (True,False):
        e=S(d,R)
        for c,X in (('ad',['front']),('ad',['front','ins','z']),('front',['ins','z']),('aa',['front']),('aa',['front','ins','z']),('aa',['ad']),('aa',['ad','front','z','ins'])): b,s,q=fit(e,c,X); print('  ','RL'[not R],c,X,T(b,'%6.2f'),'left %.2f R2 %.3f'%(s,q))
        for k in range(6): z=e[e.k==k]; b,s,_=fit(z,'ad',['front','ins','z']); a,s2,_=fit(z,'aa',['front','z','ins']); print('     %-9s n %6d ad mean %.2f sd %.2f front %.2f sd %.2f aa %.2f sd %.2f ins %.2f z %.2f | ad on front ins z %s left %.2f | aa on front z ins %s left %.2f'%(KD[k],len(z),z.ad.mean(),z.ad.std(),z.front.mean(),z.front.std(),z.aa.mean(),z.aa.std(),z.ins.mean(),z.z.mean(),T(b,'%6.2f'),s,T(a,'%6.2f'),s2))
