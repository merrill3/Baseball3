# 7b2f23 (692), chosen after rows were seen: part 3 with ours put on the tracked list's own 15 ft grid and spread the same way; how much lies past 30 degrees; the size of the direction in balls and hits of 1,000 low balls.   python3 -I -W ignore grid23.py
import sys,io,contextlib; sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()): exec(open('part3.py').read())
off=j.ix.dropna().iloc[0]%G,j.iy.dropna().iloc[0]%G; inf=o.man.between(3,6)&(o.inf>=0); sn=lambda v,a,s:np.round((v-s-a)/G)*G+a+s
gx=sn(o.mx[inf],off[0],7)+R.uniform(-.5,.5,inf.sum())*G; gz=sn(o.my[inf],off[1],-6.5)+R.uniform(-.5,.5,inf.sum())*G; raw=o.g.copy(); o.loc[inf,'g']=np.degrees(np.arctan2(gx,gz)); H=lambda d:(d.hit|d.err)
for L,nm in ((0,'right'),(1,'left')):
    for lo,hi in ((85,95),(95,130)):
        a=np.array([mhist(y,lo,hi,L,'all') for y in Y]); b=np.array([ohist(s,lo,hi,L,'all') for s in SEEDS]); A,C=a[:,4:8].sum(1),b[:,4:8].sum(1); d=o[(o.ev>=lo)&(o.ev<hi)&(o.L==L)]; M=m[(m.ev>=lo)&(m.ev<hi)&(m.L==L)]; sh=len(d)/len(o)
        r=np.array([H(d[(d.g>=B[i])&(d.g<B[i+1])]).mean() for i in range(12)]); mv=(b.mean(0)-a.mean(0))/k; out=-mv.sum(); mr=H(d[(d.g<-30)|(d.g>=30)]).mean()
        print('%s %d up: -10 to 10 MLB %.0f ours on the grid %.0f, times %.2f, %+.0f (%.0f) | past 30 degrees MLB %.0f ours %.0f | share of low balls: MLB %.3f ours %.3f | extra middle balls of 1,000 low balls %+.1f | hits+errors the whole shape moves %+.2f'%(nm,lo,A.mean(),C.mean(),C.mean()/A.mean(),C.mean()-A.mean(),np.hypot(se(A),se(C)),k-a.mean(0).sum(),k-b.mean(0).sum(),len(M)/len(m),sh,sh*(C.mean()-A.mean()),k*sh*((mv*r).sum()+out*mr)))
