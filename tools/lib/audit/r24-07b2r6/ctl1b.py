# 7b2r6 part 1's control again, on the mended reader (joint2.py).   python3 -W ignore ctl1b.py > out/ctl1b.txt
from joint2 import *
T=dict(hbf=dict(home=.53,turn=.45,pick=.33,S=np.hypot(.33,.068),U=.34,plate=.23,third=.15),cF=dict(home=.70,turn=.30,pick=.33,S=np.hypot(.45,.068),U=.50,plate=.35,third=.30)); E8=[591,592,593,594,595,596,597,598]
SET={'hbf 591-598':[('hbf',E8,'/root/w/r632')],'cF 591-598':[('cF',E8,'/root/w/r632')],'hbf 603-606, 619-622':[('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]}
def one(n):
    F_=pd.concat([ourfly(*q) for q in SET[n]],ignore_index=True); X=pd.concat([ourhit(*q).assign(id=lambda d,i=i:d.id+i*10**7) for i,q in enumerate(SET[n])],ignore_index=True); j=J2(F_,X); return n,j.np,solve(j,FREE2)
if __name__=='__main__':
    scatter()
    with Pool(3) as p: R={x[0]:x for x in p.map(one,list(SET),1)}
    for n,(_,k,(p,l,e,C)) in R.items(): t=T[n.split()[0]]; print('%s [%d]: '%(n,k)+' | '.join('%s %.3f %.3f (%.3f) %+.1f'%(q,t[q],p[q],e[q],(p[q]-t[q])/e[q]) for q in FREE)+' | tH %+.3f (%.3f)'%(p['tH'],e['tH']))
    b=R['cF 591-598'][2]
    for n in ('hbf 591-598','hbf 603-606, 619-622'): a=R[n][2]; print('cF less %s: '%n+' | '.join('%s put in %+.2f read %+.3f (%.3f) %+.1f'%(q,T['cF'][q]-T['hbf'][q],b[0][q]-a[0][q],np.hypot(a[2][q],b[2][q]),(b[0][q]-a[0][q]-T['cF'][q]+T['hbf'][q])/np.hypot(a[2][q],b[2][q])) for q in FREE))
