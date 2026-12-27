# 7b2e: 537a's doubles by launch, and pull by hand, on played seasons.   python3 marks.py "SEEDS" ARM ..
import sys; SE,ar=sys.argv[1].split(),sys.argv[2:]; sys.argv=['x']+['%s=%s'%(a,','.join('/root/w/r2/%s-%s'%(a,s) for s in SE)) for a in ar]
src=open('../r24-07b2d/joint.py').read(); exec(src.split("m=H(M[2025])")[0]); MM=pd.concat([M[2024],M[2025]],ignore_index=True); D=[-91,0,8,14,20,26,32,40,91]; T=lambda a:' '.join('%4.1f'%x for x in a)
for n,q in [('MLB',MM)]+list(O.items()):
    q=q.assign(xb=q.events.isin(['double','triple'])*1.); c=pd.cut(q.la,D,right=False); a=q.groupby(c,observed=False).xb.sum()/len(q)*1000
    p=lambda h,lo,hi,s:100*(q.p[(q.stand==h)&(q.la>=lo)&(q.la<hi)]*s>15).mean()
    print('%-4s doubles and triples of 1,000 fair: all %.1f | by launch %s | pulled past 15, right less left handed: grounders %.1f %.1f, liners %.1f %.1f, flies %.1f %.1f'%(n,1000*q.xb.mean(),T(a),p('R',-91,10,1),p('L',-91,10,1),p('R',10,25,1),p('L',10,25,1),p('R',25,50,1),p('L',25,50,1)))
