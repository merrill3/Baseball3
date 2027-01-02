# 4d2 (743): the tables from out/*.json.   python3 -I -B table.py arms|who|judge
import json,os,sys,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); SE=(631,632,633,634); YR=(2024,2025,2026); MLB='MLB'; f=lambda n:os.path.join(H,'out',n+'.json')
def names(a): return [str(y) for y in YR] if a==MLB else ['%s-%d'%(a,s) for s in SE]
C={}
def val(a,r): # mean, error (the larger of the games' and the spread's), and the seasons
    if a not in C: C[a]=[json.load(open(f(n))) for n in names(a) if os.path.exists(f(n))]
    x=[j[r] for j in C[a] if r in j]; v=np.array([q[0] for q in x]); e=np.array([q[1] for q in x]); n=len(v)
    return v.mean(),max((e**2).sum()**.5/n,v.std(ddof=1)/n**.5),v
def s(a,r,n=2): m,e,v=val(a,r); return '%+.*f ±%.*f'%(n,m,n,e)
def have(a): return all(os.path.exists(f(n)) for n in names(a))
A=[a for a in ('p0','p1','p4','p8','u4','t4','q4','p1f',*sorted(x[:-5].split('-')[0] for x in os.listdir(H+'/out') if x.endswith('-631.json') and x.split('-')[0] not in('p0','p1','p4','p8','u4','t4','q4','p1f')),MLB) if have(a)]
if __name__=='__main__':
    print('balls in play a game:',' | '.join('%s %s'%(a,' '.join('%.1f'%v for v in val(a,'bip')[2])) for a in A)); k=sys.argv[1]
    GR=['K','BB','miss','foul','swing0','chase0','contact','wOBA']
    def tab(rows,AA,n=2):
        for r in rows: print('%-24s'%r,' | '.join(s(a,r,n if not('wOBA' in r or 'contact' in r) else 1) for a in AA))
    if k=='arms':
        print('arms',A); tab([t+' '+g+h for t in('12','23') for h in('',' home') for g in GR if not(t=='23' and h)],A)
        for a in A: print('by season K',a,' '.join('%+.2f'%v for v in val(a,'12 K')[2]),'miss',' '.join('%+.2f'%v for v in val(a,'12 miss')[2]),'| swap:',' '.join('%s %+.2f'%(q,val(a,'swap '+q)[0]) for q in('whole','miss','foul','swing','zone','call','hbp')))
    if k=='line': # weighted least squares on points
        X=[0,1,4,8]; ps=['p%d'%x for x in X]; L={}
        for r in [t+' '+g+h for t in('12','23') for h in('',' home') for g in GR if not(t=='23' and h)]:
            q=[val(p,r) for p in ps]; y=np.array([m for m,_,_ in q]); e=np.array([max(z,np.mean([w[1] for w in q])*.8) for _,z,_ in q])
            def fit(k): M=np.vander(np.array(X,float),k,increasing=True)/e[:,None]; V=np.linalg.inv(M.T@M); return V@M.T@(y/e),V
            b,V=fit(2); c,U=fit(3); off=(y-b[0]-b[1]*np.array(X))/e; L[r]=(b,V)
            print('%-14s %+.2f %+.3f ±%.3f a point | bend %+.3f (%.1f errors) | off the line, errors %s'%(r,b[0],b[1],V[1,1]**.5,c[2],c[2]/U[2,2]**.5,' '.join('%+.1f'%z for z in off)))
        for lab,r,T,te in (('home hitters 2.05','12 K',2.05,.24),('MLB all 2.93','12 K',2.93,.17)):
            b,V=L[r]; S=(T-b[0])/b[1]; eS=(te**2+V[0,0]+2*S*V[0,1]+S*S*V[1,1])**.5/b[1]; print('size for',lab,'%.1f ±%.1f points'%(S,eS)); print('   there:',' | '.join('%s %+.2f ±%.2f'%(q,bb[0]+S*bb[1],(VV[0,0]+2*S*VV[0,1]+S*S*VV[1,1])**.5) for q,(bb,VV) in L.items()))
    if k=='who':
        tab(['who %s %s'%(c,l) for c in('k1','b1','m1') for l in('look1','look2','look3','starters','relievers','reg look1','reg starters','rel-st','rel-look1')]+['same pitcher K rel-st','n same pitcher','all k1','all b1','all m1'],[a for a in A if a in('p1','p8',MLB) or a in sys.argv[2:]])
    if k=='judge':
        from math import erf; Ph=lambda z:.5*(1+erf(z/2**.5)); B=sys.argv[2:] or ['p1']
        for r in ['bf 1-3','bf 4-5','bf 6-9','bf 10-18','bf 19-27','23 K','inn 1 rk','inn 2-3 rk','inn 1 k1','inn 2-3 k1','rel 1-3','rel 1-3 less 4-9','all k1']:
            m,e,_=val(MLB,r); o,oe,_=val('p1',r); t=(e*e+oe*oe)**.5; z=lambda g:Ph((2*e-g)/oe)-Ph((-2*e-g)/oe)
            print('%-17s MLB %+.2f ±%.2f | %s | right model lands %.0f, today\'s %.0f of 100'%(r,m,e,' | '.join('%s %s'%(a,s(a,r)) for a in B),100*(Ph(2*e/t)-Ph(-2*e/t)),100*z(o-m)))
