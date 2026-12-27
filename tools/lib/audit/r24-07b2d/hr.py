# The homer rows of Part 3 on played seasons (hrdir.py's and hrcheck.py's readings, the two sides turned to opposite and pulled), pulled homers by hand, hard flies past 30 the other way; ± one standard error where it helps.   python3 hr.py NAME=F32,F32 ..
import sys; sys.path.insert(0,'../r24-07b2c'); from replay import *; import pandas as pd
T=lambda a,w=5,k=1:' '.join('%*.*f'%(w,k,x) for x in a); V=[0,86,90,93,95,97,99,101,103,105,107,109,112,125]; K=np.r_[-91,12,np.arange(16,46,3),50,91]; D=[-91,-30,-15,0,15,30,91]; D6=[-60,-30,-15,0,15,30,60]; L6=[15,20,25,30,35,40,50]
c=lambda d:[pd.cut(d.la,K,right=False),pd.cut(d.ev,V,right=False),pd.cut(d.p,D)]
m=mlb((2024,2025,2026)); m=m[m.fair&m.la.notna()&m.ev.notna()&m.p.notna()]; m=m.assign(hr=(m.events=='home_run')*1.)
def rows(d):
    q=d[(d.ev>=98)&d.la.between(20,40)]; g=q.groupby(pd.cut(q.p,D6,labels=False)).hr; r=[100*g.mean(),100*np.sqrt(g.mean()*(1-g.mean())/g.size()),100*(q.p<-30).mean()]
    z=d[(d.ev>=98)&(d.ev<107)&(d.la>=15)&(d.la<50)]; t=z.groupby([pd.cut(z.la,L6,right=False,labels=False),pd.cut(z.ev,[98,101,104,107],right=False,labels=False)]).hr; return r+[100*t.mean().unstack(),t.size().unstack()]
M=rows(m); w=M[4].div(M[4].sum(axis=1),axis=0); h=m[m.hr>0]; side=lambda d,f:[100*(d[f(d,s)].p>20).mean() for s in ('R','L')]
print('MLB      | 4.45 | directions',T(M[0]),'| launch 98-107',T((M[3]*w).sum(axis=1)),'| pulled R L',T(side(h,lambda d,s:d.R==(s=='R'))),'| past 30 the other way %.1f'%M[2])
for a in sys.argv[1:]:
    n,x=a.split('=',1); o=ours(*x.split(',')); f=o[o.r==2]; f=f.assign(hr=(f.hit==4)*1.); A=f.groupby(c(f),observed=False).hr.mean(); r=[]
    for y in ((2024,2025,2026),(2024,2025),(2026,)): q=m[m.y.isin(y)]; N=q.groupby(c(q),observed=False).size(); k=A.notna()&(N>0); r.append((A*N)[k].sum()/N[k].sum()*100)
    R=rows(f); h=f[f.hr>0]; print('%-8s | %.2f (24-25 %.2f, 26 %.2f) | directions'%(n,*r),T(R[0]),'(±',T(R[1],4),')| launch, less MLB',T(((R[3]-M[3])*w).sum(axis=1)),'| pulled R L',T(side(h,lambda d,s:(d.R==1)==(s=='R'))),'| past 30 the other way %.1f | homers of 100 %.2f'%(R[2],100*f.hr.mean()))
