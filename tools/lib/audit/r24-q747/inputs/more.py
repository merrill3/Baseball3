import sys,os,math,collections
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import overfit as O
ON=['-','1','2','12','3','13','23','123']
for src,mine in ((sys.argv[1],False),(sys.argv[2],True)):
    P=O.load(src,mine); S,meta=O.score(P); base='(b) own>=30, outs pooled, chain'
    print('\n%s plays (%d): paired against the SESSION\'S FORM (own>=30, outs pooled, chain)'%('my own parse\'s' if mine else 'the session\'s',len(P)))
    for n in ('(a) chain everywhere','(c) own counts + 10 chain','(c) own counts + 30 chain','(c) own counts + 100 chain','(c2) two-level mix m=30','(d) chain, ladder outs','(f) own + 30 chain-group'):
        d=S[n]-S[base]; on=np.array([x[2]>0 for x in meta]); print('  %-30s %+.4f (%.4f)  z %+.1f | somebody on %+.4f (%.4f) | by year [%s] | by kind %s'%(n,d.mean(),d.std(ddof=1)/len(d)**.5,d.mean()/(d.std(ddof=1)/len(d)**.5),d[on].mean(),d[on].std(ddof=1)/on.sum()**.5,' '.join('%+.4f'%d[np.array([x[1]==y for x in meta])].mean() for y in (2024,2025,2026)),' '.join('%s %+.3f(%.3f)'%(k[:6],d[np.array([x[0]==k for x in meta])].mean(),d[np.array([x[0]==k for x in meta])].std(ddof=1)/sum(x[0]==k for x in meta)**.5) for k in O.K5)))
    if mine:
        print('  and against the chain everywhere, my parse:'); 
        for n in ('(b) own>=20, outs pooled, chain','(b) own>=30, outs pooled, chain','(b) own>=100, outs pooled, chain','(c) own counts + 10 chain','(c) own counts + 30 chain','(c) own counts + 100 chain','(d) chain, ladder group','(d) chain, ladder nokind'):
            d=S[n]-S['(a) chain everywhere']; print('    %-32s %+.4f (%.4f)'%(n,d.mean(),d.std(ddof=1)/len(d)**.5))
    # by the size of the state in the two training years: where does the mix win?
    if not mine:
        d=S['(c) own counts + 10 chain']-S['(a) chain everywhere']; d2=S[base]-S['(a) chain everywhere']; nt=[]
        for y in (2024,2025,2026):
            c=collections.Counter((k,occ,o2) for k,yy,occ,o2,e in P if yy!=y); nt+=[c[k,occ,o2] for k,yy,occ,o2,e in P if yy==y]
        nt=np.array(nt)
        for lo,hi in ((0,10),(10,20),(20,30),(30,60),(60,150),(150,1e9)):
            m=(nt>=lo)&(nt<hi); print('  state\'s plays in the two fitting years %3d to %4.0f: held-out plays %4d; mix m=10 less chain %+.4f (%.4f); session\'s form less chain %+.4f (%.4f)'%(lo,min(hi,999),m.sum(),d[m].mean(),d[m].std(ddof=1)/m.sum()**.5,d2[m].mean(),d2[m].std(ddof=1)/m.sum()**.5))
# worst cells of the chain everywhere, in sample
P=O.load(sys.argv[1]); t=O.Fit(P); N=collections.Counter((k,occ,o2) for k,y,occ,o2,e in P); got=collections.defaultdict(collections.Counter)
for k,y,occ,o2,e in P:
    for j in range(4):
        if j==0 or occ>>(j-1)&1: got[k,occ,o2][j,e[j]]+=1
out=[]
for (k,occ,o2),n in N.items():
    if n<30: continue
    D=t.chain(k,occ,o2)
    for j in range(4):
        if j==0 or occ>>(j-1)&1:
            for tt in range(max(1,j),5):
                x=sum(p for e,p in D.items() if e[j]==tt); cnt=got[k,occ,o2].get((j,tt),0); p=cnt/n; q=p if 0<cnt<n else (cnt+1)/(n+2); out.append(((x-p)/math.sqrt(q*(1-q)/n),k,ON[occ],o2,'B123'[j],tt,n,cnt,x))
out.sort(key=lambda r:-abs(r[0])); print('\nchain everywhere, in sample, the six worst cells in states with 30 plays (z, kind, on, two out, who, ends at, plays, MLB count, chain share):')
for r in out[:6]: print('   %+.1f %s on %s two-out %d: %s>%d  n %d MLB %d (%.1f of 100) chain %.1f'%(r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],100*r[7]/r[6],100*r[8]))
