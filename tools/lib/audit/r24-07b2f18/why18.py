# 7b2f18 (683), part 1's third: his count by kind split into how many balls come near him and how often he has one that does; hard low balls by direction; soft chops by exit speed, who and where.   python3 -I -W ignore why18.py ARM NSET
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); os.chdir(H); AV=sys.argv[1:]; exec(open('lib18.py').read())
M=mlb18(); o,W,T,k=ours18(AV[0],int(AV[1])); NM,NO=len(M),len(o); M['pw']=(M.man==1)*1.; EB=np.r_[0,2,4,6,8,10,15,20,30,56]
print('1. his balls of 1,000 low balls: MLB, ours, and the gap split at the mean of the other: balls near him, how often he has one (cells: 5 mph by feet to the side)')
for i,n in enumerate(KN):
    c=lambda d:(np.digitize(np.abs(d.side),EB[1:-1])*30+np.clip(d.ev//5,0,29)).astype(int)
    a,b=M[(M.kind==i)&M.side.notna()],o[o.kind==i]; fa,fb=(np.bincount(c(d),minlength=300)*1000/N for d,N in ((a,NM),(b,NO))); ra,rb=(np.bincount(c(d),d.pw,300)*1000/N/np.maximum(f,1e-9) for d,N,f in ((a,NM,fa),(b,NO,fb)))
    print('  %-14s %5.1f %5.1f | balls there %+.1f, how often %+.1f | balls within 10 ft of the line %.1f %.1f (x%.2f), his of 100 of them %.0f %.0f'%(n,(fa*ra).sum(),(fb*rb).sum(),((fb-fa)*(ra+rb)/2).sum(),((rb-ra)*(fa+fb)/2).sum(),fa[:150].sum(),fb[:150].sum(),fb[:150].sum()/fa[:150].sum(),100*(fa*ra)[:150].sum()/fa[:150].sum(),100*(fb*rb)[:150].sum()/fb[:150].sum()))
print('\n2. low balls by direction, degrees either side of the middle, of 100 of the kind: MLB / ours')
for i,n in enumerate(KN+['all']): f=lambda d:np.histogram(np.abs(np.degrees(np.arcsin(np.clip(d.side[(d.kind==i)|(i==4)].dropna()/55,-1,1)))),[0,5,10,15,20,25,30,35,40,90])[0]; x,y=f(M),f(o); print('  %-14s '%n+' '.join('%.1f/%.1f'%(100*p/x.sum(),100*q/y.sum()) for p,q in zip(x,y)))
print('   (0-5 5-10 .. 35-40 40+)')
print('\n3. soft chops by exit speed, of 1,000 low balls: MLB / ours; all, the pitcher, the catcher, third, first; feet from home where met (median)')
z=o[o.kind==3].copy(); z['m']=np.where(z.by,1,np.minimum(z.who,6)+1).astype(int); z['r']=np.where(z.mt>0,np.hypot(z.mx,z.my),np.nan); y=M[M.kind==3].copy(); y['m']=y.man; y['r']=np.hypot(y.x,y.yy)
for lo,hi in ((0,40),(40,50),(50,60),(60,70),(70,80),(80,85)):
    a,b=y[(y.ev>=lo)&(y.ev<hi)],z[(z.ev>=lo)&(z.ev<hi)]; print('  %d-%d  all %.1f/%.1f '%(lo,hi,1000*len(a)/NM,1000*len(b)/NO)+' '.join('%s %.1f/%.1f'%(n,1000*(a.m==j).sum()/NM,1000*(b.m==j).sum()/NO) for n,j in (('P',1),('C',2),('3B',5),('1B',3)))+' | met at %.0f/%.0f, the pitcher %.0f/%.0f | ours would stop by itself at %.0f, in %.1f s; under 60 ft: %.0f of 100; launch MLB %.0f ours %.0f'%(a.r.median(),b.r.median(),a.r[a.m==1].median(),b.r[b.m==1].median(),b.end.median(),b.tend.median(),100*(b.end<60).mean(),a.la.median(),b.la.median()))
