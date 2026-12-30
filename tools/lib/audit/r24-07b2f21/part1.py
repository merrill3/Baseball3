# 7b2f21 (690), part 1: the ball alone, the loss, the men, the spread.   python3 -I -W ignore part1.py [1|2|3|4 ..]
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.argv,WANT=[sys.argv[0]],sys.argv[1:] or list('1234'); sys.path.insert(0,H); from part3 import *
b='bf vi di vo uo lo hi nx nt a8 a12 a16 a20 end z0 z1'.split()
A=rows('a',66,'ev la L who r t'.split()+b+[k+'n' for k in b]+'w2 r2 w4 r4 w6 r6'.split()+['k%d'%k for k in range(1,13)]+['h%d'%k for k in range(4,10)]+'ov low ov_r top'.split())
M=m[(m.ev<70)&(m.la<-20)&(m.man>0)].copy(); BA=((-91,-65.5,'-66 up'),(-65.5,-50.5,'-65:-51'),(-50.5,-35.5,'-50:-36'),(-35.5,-20.5,'-35:-21')); SP=((0,40,'<40'),(40,50,'40'),(50,60,'50'),(60,70,'60'))
CE=[(l,s) for l in BA for s in SP]; cut=lambda d,l,s:d[(d.la>l[0])&(d.la<=l[1])&(d.ev>=s[0])&(d.ev<s[1])]; P=lambda x:' '.join('%.0f'%v for v in np.percentile(x,[10,50,90])); md=lambda d,c:' '.join('%.0f'%d[x].median() for x in c)
if '1' in WANT:
    print('1.1 medians: n | forward in, down in | t5: forward out, up out, top ft, next landing ft, s to it; at .8 1.2 1.6 2.0 s | no push: the same')
    for l,s in CE:
        d=cut(A,l,s); g=lambda q:'%.0f %.0f %.1f %.0f %.2f; %s'%(d['vo'+q].median(),d['uo'+q].median(),d['hi'+q].median(),d['nx'+q].median(),d['nt'+q].median(),md(d,[c+q for c in('a8','a12','a16','a20')]))
        print(' %-8s%-4s%5d | %.0f %.0f | %s | %s'%(l[2],s[2],len(d),d.vi.median(),d.di.median(),g(''),g('n')))
if '2' in WANT:
    print('1.2 of 100 forward speed in: kept t5 (10 50 90), kept no push, taken by the loss, given by the push | asked for (median) | feet had at .3 .5 .7 .9 1.1 | MLB')
    for l,s in CE:
        d=cut(A,l,s); x=cut(M,l,s); F=np.array([np.median(d['k%d'%k][d['k%d'%k]>0]) for k in range(1,13)]); t=x.r.median(); a='<.1' if F[0]>t else '>1.2' if F[-1]<t else '%.2f'%np.interp(t,np.maximum.accumulate(F),np.arange(1,13)/10)
        print(' %-8s%-4s %s | %.0f | %.0f | %.0f | %s | %s | %.0f'%(l[2],s[2],P(100*d.vo/d.vi),(100*d.von/d.vi).median(),(100*d.lo/d.vi).median(),(100*(d.vo-d.von)/d.vi).median(),a,' '.join('%.0f'%F[k-1] for k in(3,5,7,9,11)),t))
if '3' in WANT:
    print('1.3 who of 100 (P C 1B 2B 3B SS) MLB | ours; feet by man P C 3B MLB | ours; ours seconds 10 50 90 (x100); feet if all start .2 .4 .6 s sooner; MLB')
    for l,s in CE:
        d=cut(A,l,s); x=cut(M,l,s); o=d[d.who>=0]; w=lambda v,k:' '.join('%.0f'%(100*(v==i+k).mean()) for i in range(6)); h=lambda q,c,k:' '.join('%.0f'%q.r[q[c]==i+k].median() if (q[c]==i+k).sum()>=20 else '-' for i in(0,1,4))
        print(' %-8s%-4s %s | %s; %s | %s; %s; %.0f > %s; %.0f'%(l[2],s[2],w(x.man,1),w(o.who,0),h(x,'man',1),h(o,'who',0),P(100*o.t),o.r.median(),' '.join('%.0f'%d['r%d'%k][d['w%d'%k]>=0].median() for k in(2,4,6)),x.r.median()))
if '4' in WANT:
    print('1.4 MLB 10 50 90 | ours | explained by launch and speed, of 100: MLB, ours; left over sd ft: MLB, ours | with the man added: MLB, ours | kept share drawn: mean sd, gives, miss')
    from math import erf; K=np.arange(1,13)/10; cdf=lambda z:.5*(1+erf(z/2**.5)); GR=[(u,s) for u in np.arange(.1,1.25,.05) for s in np.arange(.02,.7,.04)]
    def wt(u,s): e=np.r_[-9,K[:-1]+.05,9]; w=np.diff([cdf((v-u)/s) for v in e]); return w/w.sum()
    def ex(d,man):
        a,b_=d.la-d.la.mean(),d.ev-d.ev.mean(); X=[np.ones(len(d)),a,b_,a*a,b_*b_,a*b_]; X+=[(d[man]==v)*1. for v in sorted(d[man].unique())[1:]] if man else []; X=np.array(X).T; e=d.r-X@np.linalg.lstsq(X,d.r,rcond=None)[0]; return 100*(1-e.var()/d.r.var()),e.std()
    tot={}
    for l,s in CE:
        d=cut(A,l,s); x=cut(M,l,s); o=d[d.who>=0]
        if len(x)<60: continue
        F=d[['k%d'%k for k in range(1,13)]].values; ok=F>0; fl=F[ok]; ix=np.argsort(fl); fs=fl[ix]; col=np.nonzero(ok)[1][ix]; T=np.percentile(x.r,[10,50,90]); r=[]
        se=np.array([max(3,1.7*x.r.std()/len(x)**.5)]*3)
        for u,q in GR:
            c=np.cumsum(wt(u,q)[col]); g=np.interp(np.array([.1,.5,.9])*c[-1],c,fs); z=(((g-T)/se)**2).sum(); r.append((z,u,q,g)); 
            if l[1]<-50: tot.setdefault((round(u,2),round(q,2)),[]).append(z)
        z,u,q,g=min(r,key=lambda v:v[0]); (a1,a2),(b1,b2)=ex(x,None),ex(o,None)
        print(' %-8s%-4s %s | %s | %.0f %.0f; %.0f %.0f | %.0f %.0f | %.2f %.2f, %s, %.0f'%(l[2],s[2],P(x.r),P(o.r),a1,b1,a2,b2,ex(x,'man')[0],ex(o,'who')[0],u,q,' '.join('%.0f'%v for v in g),z))
    k=min(tot,key=lambda v:sum(tot[v])); print(' one pair for all under -50: mean %.2f sd %.2f, miss %s'%(k[0],k[1],' '.join('%.0f'%v for v in tot[k])))
