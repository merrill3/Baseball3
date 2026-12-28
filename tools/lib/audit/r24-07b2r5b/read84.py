# 7b2r5b: (1) the reader against our own hits, truth known; (2) MLB's hits: one error (part B) against seen, unseen and a small error.   python3 -W ignore read84.py > out/read.txt
from frames import *
if __name__=='__main__':
    print('(1) OUR OWN HITS (b8), the reader\'s seconds less the game\'s own, where he was asked about the base in question')
    f=N.assign(e=N.w*N.m).groupby('id').agg(m=('e','sum'),tru=('tru','first'),kind=('kind','first'),outs=('outs','first'),la=('la','first'),nb=('nb','first'),goal=('goal','first'),n=('w','size')); f['mv']=(N.w*N.m**2).groupby(N.id).sum(); f['sd']=np.sqrt(np.maximum(0,f.mv-f.m**2)); f=f[f.nb==f.goal]
    for k in KD:
        for n,c in (('under two out, ground',(f.outs<2)&(f.la<10)),('under two out, air',(f.outs<2)&(f.la>=10)),('two out',f.outs==2)): x=f[(f.kind==k)&c]; e=x.m-x.tru; print('  %s %-22s %5d: mean %+.2f sd %.2f, middle half sd %.2f | a play\'s own spread over the tosses %.2f'%(k,n,len(x),e.mean(),e.std(),(e.quantile(.75)-e.quantile(.25))/1.349,x.sd.mean()))
    G=[('s13 u2',lambda d:(d.kind=='s13')&d.un2),('s13 u2 ground',lambda d:(d.kind=='s13')&d.un2&(d.la<10)),('s13 u2 air',lambda d:(d.kind=='s13')&d.un2&(d.la>=10)),('s13 two out',lambda d:(d.kind=='s13')&~d.un2),('s2h u2',lambda d:(d.kind=='s2h')&d.un2),('s2h two out',lambda d:(d.kind=='s2h')&~d.un2),('d1h u2',lambda d:(d.kind=='d1h')&d.un2),('d1h two out',lambda d:(d.kind=='d1h')&~d.un2)]
    X=dict(own=N,a=M[M.y<2026],b=M[M.y==2026]); H0=dict(E=.23); FM=[('one error (part B\'s way)',dict(S=.05,U=0.)),('seen, unseen, error .23',dict(E=.23)),('... all free',{}),('... nothing missing',dict(E=.23,d=0.))]
    J=[]; K=[]
    for g,c in G:
        for w in X:
            x=D2(X[w][c(X[w])])
            for n,h in FM: h=dict(h); J.append((x,h,.2,None,dict(d=0.,S=.5,U=.3,E=.5 if 'one' in n else .3,a=0.))); K.append((g,w,n,None))
            if w!='b': 
                for s in range(8): J.append((x,H0,.2,s,dict(d=0.,S=.5,U=.3,E=.3,a=0.))); K.append((g,w,FM[1][0],s))
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,1)))
    DX={(g,w):x for (g,w,n,s),(x,*_) in zip(K,J)}
    print('\n(2) THE FITS (asked: the table\'s price at an error of .2, and .3 of care at third under two out; a: more than that). d + : more missing than part B\'s clock has')
    for g,_ in G:
        for w in X:
            x=DX[(g,w)]; b=R[(g,w,FM[1][0],None)][1]; print('  %-14s %-5s %d plays, tries %.0f, outs of tries %.1f [%d]'%(g,dict(own='ours',a='24-25',b='2026')[w],x.n,100*x.t.mean(),100*x.o.sum()/x.t.sum(),x.o.sum()))
            for n,_ in FM:
                v,l=R[(g,w,n,None)]; e=[np.std([R[(g,w,n,s)][0][k] for s in range(8)]) for k in 'dSUa'] if (g,w,n,0) in R else None; rt=x.rate(v['d'],v['S'],v['U'],v['E'],v['a']); print('      %-26s d %+.2f seen %.2f unseen %.2f error %.2f asks %+.2f | %+.1f points | told %.0f, %.1f%s'%(n,v['d'],v['S'],v['U'],v['E'],v['a'],l-b,*rt,' | errors d %.2f seen %.2f unseen %.2f asks %.2f'%tuple(e) if e else ''))
