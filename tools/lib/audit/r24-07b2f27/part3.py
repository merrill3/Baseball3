# 7b2f27, part 3: first's two rulers, a step at a time; the catcher's double plays, by ball and with the old turn.   python3 -I -W ignore part3.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib27 import *
m=mlb27(); o=ours27(m); T=lambda d:d.turn; g=lambda d:'%.1f (%s) n %d'%(pc(d,T)[0],f1(pc(d,T)[2]),len(d))
print('double plays of 100 chances, under two outs: MLB | ours'); BS={1:'first only',3:'first and second',5:'first and third',7:'loaded'}
for p in P4:
    A,B=m[m.outs<2],o[o.outs<2]; hd=A.bases%2==1
    print(nm[p],'| first only, who had it first',g(A[(A.bases==1)&(A.man==p)]),'| first only, who ended with it',g(A[(A.bases==1)&(A.end==p)]),'|',g(B[(B.bases==1)&(B.end==p)]),'| any with first taken, ended',g(A[hd&(A.end==p)]),'|',g(B[(B.bases%2==1)&(B.end==p)]))
    for b,t in BS.items(): print('    %-17s'%t,g(A[(A.bases==b)&(A.end==p)]),'|',g(B[(B.bases==b)&(B.end==p)]))
print('\nthe catcher, first taken, under two outs'); A=m[(m.outs<2)&(m.bases%2==1)&(m.end==2)]; B=o[(o.outs<2)&(o.bases%2==1)&(o.end==2)].copy(); print(' all MLB',g(A),'| ours',g(B))
for b,t in BS.items(): print('  %-17s'%t,g(A[A.bases==b]),'|',g(B[B.bases==b]))
for l,h in ((0,50),(50,60),(60,70),(70,80),(80,200)): x,y=A[(A.ev>=l)&(A.ev<h)],B[(B.ev>=l)&(B.ev<h)]; print('  %d to %d mph'%(l,h),*('%s'%g(z) if len(z)>20 else 'few (%d)'%len(z) for z in (x,y)))
B['far']=np.hypot(B.x,B.z); print('  ours, feet from home of a double play',pct(B.far[B.turn],f='%.0f'),'of the rest',pct(B.far[~B.turn],f='%.0f'))
z=B[(B.tball>0)].copy(); print('  relays thrown %d of %d; by base %s; chose second %d, out there %d'%(len(z),len(B),z.ch.value_counts().to_dict(),B.chose.sum(),B.out2.sum())); z['old']=z.tball+np.maximum(.2,z.turnlen-.5942-.0047*z.back+.717+.0091*np.maximum(0,z.td-40))+z.fly; z['old']=np.maximum(z.old,z.cov1)
for t,q in (('all',z.ch>0),('second',z.ch==2),('home',z.ch==4),('third',z.ch==3)):
    u=z[q]; 
    if len(u)<5: continue
    print('  relay from %s n %d: feed feet %s, turned-back feet %s; release after the catch %s; worked again now %.1f, with the old turn %.1f, turned %d'%(t,len(u),pct(u.td,f='%.0f'),pct(u.back,f='%.0f'),pct(u.turnlen),p_(u.tb-u.t1b).sum(),p_(u.tb-u.old).sum(),u.turn.sum()))
    for a,b in (('new form, old pivot',np.maximum(u.tball+np.maximum(.2,u.turnlen+.1228)+u.fly,u.cov1)),('old form, new pivot',np.maximum(u.tball+np.maximum(.2,u.turnlen-.0047*u.back+.0091*np.maximum(0,u.td-40))+u.fly,u.cov1))): print('     %s: %.1f'%(a,p_(u.tb-b).sum()))
