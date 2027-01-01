# 7b2f41 (710): runners doubled off on a caught ball (1), counts for the code (2), the double-play rows counted alike (3). Counts only.   python3 -I -W ignore read41.py 1|2|3   (mlb41.py and play41.sh none t11 t12b first)
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f37')); from lib37 import *
PT=sys.argv[1]; AR=['none','t12b'] if PT!='3' else ['t11','t12b']; proof(AR)
Q='la ev who outs bases db1 db2 db3 go1 go2 go3 tc last'.split()
def ours41(a):
    L=[]
    for s in SE: d=pd.DataFrame(np.fromfile(W+'s31/%s-%d.f32.q'%(a,s),'f4').reshape(-1,13),columns=Q).astype(float); d['y']=s; L.append(d)
    d=pd.concat(L,ignore_index=True); d['who']=(d.who+1).astype(int); b=d.bases.astype(int)
    for k in (1,2,3): d['on%d'%k]=(b&(1<<(k-1)))>0; d['db%d'%k]=d['db%d'%k]>0
    return d
P5=(3,4,6,5,1); BD=(('under 10',-99,10),('10 to 25',10,25),('25 up',25,99))
def sh(d,c):   # of 100, error, years
    if not len(d): return 0,0,[]
    q=d[c].values*1.; p=q.mean(); ys=sorted(d.y.unique()); v=[q[(d.y==y).values].mean() for y in ys]; return 100*p,100*max(np.sqrt(p*(1-p)/len(d)),np.std(v,ddof=1)/np.sqrt(len(v)) if len(v)>1 else 0),[100*x for x in v]
def cell(n,m,os_,c):
    x=sh(m,c); s='%-22s MLB %5.1f (%s) %.1f n %d'%(n,x[0],f0(x[2]),x[1],len(m))
    for a,o in os_: y=sh(o,c); s+=' | %s %5.1f (%s) %.1f n %d%s%s'%(a,y[0],f0(y[2]),y[1],len(o),'*' if abs(y[0]-x[0])>2*np.hypot(x[1],y[1]) else '',' few' if min(len(m),len(o))<30 else '')
    print(s)
if PT in '12':
    M=pd.read_pickle(W+'m41.pkl'); O=[(a,ours41(a)) for a in AR]
    for d in [M]+[o for _,o in O]: d['db']=d.db1|d.db2|d.db3
    M0=M[M.who.isin(P5)]; O0=[(a,o[o.who.isin(P5)]) for a,o in O]; cut=lambda d,l,h:d[(d.la>=l)&(d.la<h)]
if PT=='1':
    g=2430*28/30; print('a season of 2,268 games (high parks out), catches with a man on / with one doubled off:',' | '.join('%s %s'%(n,' ; '.join('%s %.0f / %.0f'%(b,len(cut(d,l,h))/k,cut(d,l,h).db.sum()/k) for b,l,h in BD+(('all',-99,99),))) for n,d,k in [('MLB',M0,3*2349/2268)]+[(a,o,4) for a,o in O0]))
    print('\n-- by launch and who: a man on, one or more doubled off'); 
    for b,l,h in BD+(('all',-99,99),):
        for p in (0,)+P5: f=lambda d:cut(d,l,h) if p==0 else cut(d,l,h)[lambda z:z.who==p]; cell(b+', '+('ALL FIVE' if p==0 else nm[p]),f(M0),[(a,f(o)) for a,o in O0],'db')
    print('\n-- by launch and base: that man doubled off')
    for b,l,h in BD:
        for k in (1,2,3): f=lambda d:cut(d,l,h)[lambda z:z['on%d'%k]]; cell('%s, man on %d'%(b,k),f(M0),[(a,f(o)) for a,o in O0],'db%d'%k)
    print('\n-- by who and base, under 25')
    for p in P5:
        for k in (1,2,3): f=lambda d:cut(d,-99,25)[lambda z:z['on%d'%k]&(z.who==p)]; cell('%s, man on %d'%(nm[p],k),f(M0),[(a,f(o)) for a,o in O0],'db%d'%k)
    K=lambda d:np.digitize(d.la,[10,25])*10+d.who
    for a,o in O0:
        pm,po=K(M0).value_counts(normalize=True),K(o).value_counts(normalize=True); rm,ro=M0.db.groupby(K(M0)).mean(),o.db.groupby(K(o)).mean(); ix=pm.index.sort_values(); pm,rm=pm.reindex(ix),rm.reindex(ix); po,ro=po.reindex(ix).fillna(0),ro.reindex(ix).fillna(0)
        print('\n%s less MLB, of 100 catches, all launches: %.2f = rate %.2f (MLB\'s mix) + mix %.2f'%(a,100*(o.db.mean()-M0.db.mean()),100*((ro-rm)*pm).sum(),100*((po-pm)*ro).sum()),'; rate by launch',' '.join('%s %.2f'%(b[0],100*((ro-rm)*pm)[ix//10==i].sum()) for i,b in enumerate(BD)),'; by man','; '.join('%s %.2f'%(nm[p],100*((ro-rm)*pm)[ix%10==p].sum()) for p in P5))
if PT=='2':
    for a,o in O0:
        for b,l,h in BD:
            d=cut(o,l,h); on=sum(d['on%d'%k].sum() for k in (1,2,3)); G=[(d['on%d'%k]&(d['go%d'%k]>0)) for k in (1,2,3)]; N=[(d['on%d'%k]&(d['go%d'%k]==0)) for k in (1,2,3)]
            print('%s %s: runners on %d; going %d, doubled off %d; not going %d, doubled off %d; last out by the man himself %d of %d plays; seconds to the catch, middle %.2f'%(a,b,on,sum(x.sum() for x in G),sum((x&d['db%d'%k]).sum() for k,x in enumerate(G,1)),sum(x.sum() for x in N),sum((x&d['db%d'%k]).sum() for k,x in enumerate(N,1)),(d.db&(d['last']+1==d.who)).sum(),d.db.sum(),d.tc.median()))
if PT=='3':
    m=F1(mlb36()); m6=mlb26(); print('MLB rows the old flag calls caught: %d, double plays %d'%(m.air.sum(),(m.air&m.turn).sum())); O={}
    for a in AR:
        o=ours37(m6,a); x=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.p'%(a,s),'f4').reshape(-1,2) for s in SE]); assert len(x)==len(o); o['c41'],o['d41']=x[:,0]>0,x[:,1]>0; o=F1(o); print(a,'caught by the log %d, by the old flag %d, both %d; doubled off %d, of them code DP %d'%(o.c41.sum(),o.air.sum(),(o.c41&o.air).sum(),o.d41.sum(),(o.d41&o.turn).sum())); o['all2']=o.turn|o.d41; O[a]=o
    m['all2']=m.turn; W4=(3,4,5,6)
    for p in ((3,),(4,),(5,),(6,),(1,),W4):
        n=nm[p[0]] if len(p)==1 else 'the four'; M=m[m.end.isin(p)]; o={a:O[a][O[a].end.isin(p)] for a in AR}; t={}
        for r,c,f in (('A catches out','turn',lambda d:d[~d.air]),('B in, alike','all2',lambda d:d),('C in, as printed','turn',lambda d:d)): cell(n+' '+r,f(M),[(a,f(o[a])) for a in AR],c); t[r[0]]=[sh(f(o[a]),c)[0]-sh(f(M),c)[0] for a in AR]
        print('   gaps A %s | B %s | C %s | C less B %s | of 100 balls caught: MLB %.1f, ours %s; two of 100 catches: MLB %.1f, ours %s'%(*[' '.join('%+.1f'%v for v in t[k]) for k in 'ABC'],' '.join('%+.1f'%(c-b) for b,c in zip(t['B'],t['C'])),100*M.air.mean(),' '.join('%.1f'%(100*o[a].air.mean()) for a in AR),100*M.turn[M.air].mean(),' '.join('%.1f'%(100*o[a].all2[o[a].air].mean()) for a in AR)))
