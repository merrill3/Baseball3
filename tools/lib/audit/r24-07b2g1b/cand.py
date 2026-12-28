# 7b2g1b part 1.1: what is he set for? Seven candidates, each as "mph slower than it", against the place in front (touched balls; then every swing).   python3 -I -W ignore cand.py [2026]
import sys; sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24-07b2g1b'); from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); D=mlb(Y); D=D[D.ins.notna()&D.z.notna()&D.v.notna()]
CA=dict(fb='his fastballs\' average',gday='... that day\'s',top='his fastest kind',p95='his 95th percentile',most='the kind he throws most',avg='the average of all he throws',avgc='... in this count',avgs='... to this side')
def bins(x): q=np.unique(np.quantile(x,np.linspace(0,1,25))); q[0]-=1; q[-1]+=1; return q      # 24 steps for each, so no candidate has more room than another
SP=[30,76,79,82,85,88,91,94,97,120]
for nm,C in (('touched balls',D[D.c>0]),('every swing, misses too',D)):
    C=C[C[list(CA)].notna().all(axis=1)]; y=C.front.values.astype(float); B=[C.ins.values,C.z.values,C.same.values*1.]; K=[(C.k==k)*1. for k in range(1,6)]; r2=lambda r:1-r.var()/y.var()
    b,r0=fit(y,B); print('\n## %s, %s, n %d | place, height, inside and hand alone: share of the spread %.3f'%(nm,Y,len(C),r2(r0)))
    print('  %-32s %7s | kinds less four-seamers (SI FC SL CU CH), middles, held | widest apart | the pitch\'s own speed left: slowest to fastest, middles, range | with kind on top'%('set for','share'))
    for c,l in [(None,'(the pitch\'s own speed)')]+list(CA.items()):
        x=C.v.values if c is None else (C[c]-C.v).values; b,r=fit(y,B+steps(x,bins(x))); m=[np.median(r[(C.k==k).values]) for k in range(6)]; s=[np.median(r[((C.v>=a)&(C.v<z)).values]) for a,z in zip(SP,SP[1:])]; b,rk=fit(y,B+steps(x,bins(x))+K)
        print('  %-32s %7.4f | %s | %4.1f | %s | %4.1f | %.4f'%(l,r2(r),T([v-m[0] for v in m[1:]],'%+5.1f'),max(m)-min(m),T(s,'%+5.1f'),max(s)-min(s),r2(rk)))
    b,rb=fit(y,B+steps((C.fb-C.v).values,bins((C.fb-C.v).values))); print('  what each adds to his fastballs\' average (share, more):',' | '.join('%s %+.4f'%(c,r2(fit(y,B+steps((C.fb-C.v).values,bins((C.fb-C.v).values))+steps((C[c]-C.v).values,bins((C[c]-C.v).values)))[1])-r2(rb)) for c in CA if c!='fb'),'| own speed %+.4f'%(r2(fit(y,B+steps((C.fb-C.v).values,bins((C.fb-C.v).values))+steps(C.v.values,bins(C.v.values)))[1])-r2(rb)))
print('\n## the pitchers that tell them apart (touched). Pairs: same own speed and same gap to fastballs (cells of 1.5 by 1.5 mph, height and inside held), place in the top fifth of (candidate - fastball) less the bottom fifth')
C=D[(D.c>0)&D[list(CA)].notna().all(axis=1)].copy(); b,r=fit(C.front.values.astype(float),[C.ins.values,C.z.values,C.same.values*1.]); C['e']=r; C['cell']=(C.v//1.5).astype(int)*100+(C.gap//1.5).astype(int)
for c,l in CA.items():
    if c=='fb': continue
    x=C[c]-C.fb; lo,hi=x.quantile([.2,.8]); a=C[x>=hi].groupby('cell').e.agg(['mean','var','size']); z=C[x<=lo].groupby('cell').e.agg(['mean','var','size']); j=a.join(z,lsuffix='a',rsuffix='z').dropna(); j=j[(j['sizea']>=20)&(j['sizez']>=20)]; w=1/(j.vara/j.sizea+j.varz/j.sizez); print('  %-30s apart by %4.1f mph; place moves %+5.2f in, error %.2f; if he were set for it wholly about %+.1f'%(l,x[x>=hi].mean()-x[x<=lo].mean(),((j.meana-j.meanz)*w).sum()/w.sum(),w.sum()**-.5,.85*(x[x>=hi].mean()-x[x<=lo].mean())))
print('\n## few fastballs (four-seam and sinker under 30 of 100), and four-seamer and sinker 3 mph apart or more')
for l,X in (('few fastballs',C[C.share<.3]),('the rest',C[C.share>=.3]),('two fastballs apart',C[(C.ff-C.si).abs()>=3])):
    print('  %-20s n %6d pitchers %d |'%(l,len(X),X.pitcher.nunique()),' '.join('%s %.4f'%(c,1-fit(X.e.values,steps((X[c]-X.v).values,bins((X[c]-X.v).values)))[1].var()/X.e.var()) for c in CA))
E2=C[(C.ff-C.si).abs()>=2.5]
for n,k,o in (('four-seamers of a pitcher whose sinker is slower',0,1),('sinkers of the same',1,1)): 
    X=E2[(E2.k==k)&(E2.ff>E2.si)]
    if len(X)<50: print('  %-50s n %d, too few'%(n,len(X))); continue
    Z=C[(C.k==k)&((C.ff-C.si).abs()<1)]; print('  %-50s gap to his fastballs %+.1f, place %s n %d | the same kind and speed within 1 mph, fastballs level: %s'%(n,X.gap.median(),T(q5(X.e)),len(X),T(q5(Z[Z.v.between(X.v.quantile(.25),X.v.quantile(.75))].e))))
