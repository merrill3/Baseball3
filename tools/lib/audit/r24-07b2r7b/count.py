# 7b2r7b parts 2 and 3: the runner behind the lead, MLB by year and ours, counted as r24-07b2r7/behind.py counts.   python3 -W ignore count.py ARM .. > out/count.txt      SEEDS=627,628 DIR=.. for others
import sys,os,glob; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2r7']; import numpy as np,pandas as pd,behind
D=os.environ.get('DIR','/root/w/r636'); S=[int(x) for x in os.environ.get('SEEDS','623,624,625,626').split(',')]; OUT=eval(open('/root/w/outparks').read())
C='play frm outs occ pos far dir v off isl go end ob est ask m at leadgo leadend leadm past inning diff park code over'.split(); ST=behind.ST
NM={(6,2):ST[0],(7,2):ST[1],(7,1):ST[2],(5,1):ST[3],(3,1):ST[4]}; PR=((6,3,2),(7,3,2),(7,2,1),(5,3,1),(3,2,1))
def ours(a,S=S,D=D):
    d=pd.concat([pd.DataFrame(np.fromfile('%s/%s-%d.tag'%(D,a,s),'f4').reshape(-1,26).astype('f8'),columns=C).assign(y=s) for s in S],ignore_index=True); d=d[(d.pos>=7)&~d.park.isin(OUT)&(d.code<4)]; d['ab']=d.y*1e7+d.play; R=[]
    for occ,l,b in PR:
        x=d[(d.occ==occ)&(d.frm==b)].set_index('ab'); q=d[(d.occ==occ)&(d.frm==l)].set_index('ab').loc[x.index]; x=x.copy(); x['st']=NM[occ,b]; x['lead']=np.where(q.end>l,'made',np.where(q.end==0,'out','stayed')); x['bout']=((x.end==0)&(x.ob>b))*1.; x['go']=((x.end>b)|(x.bout>0))*1.; x['off']=(x.off>0)|(q.off>0); x['lm']=q.m; R.append(x.reset_index())
    R=pd.concat(R,ignore_index=True); return R[~R.off.astype(bool)]
def se(x,k='go'):   # error: over seasons for ours, over flies for MLB, the larger
    n=len(x); p=x[k].mean(); e=np.sqrt(max(p*(1-p),1e-9)/max(1,n)); g=x.groupby('y')[k].mean(); return 100*max(e,g.std(ddof=1)/len(g)**.5 if x.y.min()<2000 and len(g)>1 else 0)
ED=[0,260,290,320,350,999]; DN=['<260','260-','290-','320-','350 up']; F=((7,'left'),(8,'center'),(9,'right'))
if __name__=='__main__':
    M=behind.R[~behind.R.off.astype(bool)]; arms=sys.argv[1:]; X={a:ours(a) for a in arms}; Y=(2024,2025,2026)
    print('he goes, of 100 flies: MLB 2024 2025 2026 | all (error) [flies] || '+' || '.join(arms)+' (error) [flies]')
    row=lambda n,c:print('  %-24s '%n+' '.join('%5.1f'%(100*M[c(M)&(M.y==y)].go.mean()) for y in Y)+' | %5.1f (%.1f) [%d]'%(100*M[c(M)].go.mean(),se(M[c(M)]),c(M).sum())+''.join(' || %5.1f (%.1f) [%d]'%(100*x[c(x)].go.mean(),se(x[c(x)]),c(x).sum()) for x in X.values()))
    print('BY STATE AND WHAT THE LEAD DID')
    for s in ST:
        for l in ('stayed','made','out'): row(s+', '+l,lambda d:(d.st==s)&(d.lead==l))
    print('THE LEAD, of 100 flies: made it, then put out')
    for s in ST:
        for l in ('made','out'): print('  %-24s '%(s+', '+l)+' | '.join('%5.1f'%(100*(d[d.st==s].lead==l).mean()) for d in [M]+list(X.values())))
    mk=lambda d:d.lead=='made'; s2=lambda d:d.st.isin(ST[:2])&mk(d)
    for t,c in (('FROM SECOND, the lead made it',s2),('FROM FIRST, a man on third, the lead made it',lambda d:(d.st==ST[3])&mk(d)),('FROM FIRST, a man on second, the lead made it',lambda d:(d.st==ST[4])&mk(d)),('FROM FIRST, full, the man on second went',lambda d:(d.st==ST[2])&mk(d))):
        print(t); row('all',c)
        for o in (0,1): row('%s out'%('none','one')[o],lambda d:c(d)&(d.outs==o))
        for p,n in F: row(n,lambda d:c(d)&(d.pos==p))
        for a,b,n in zip(ED[:-1],ED[1:],DN): row(n+' ft',lambda d:c(d)&(d.far>=a)&(d.far<b))
        V=[0,26.2,27.1,27.8,28.6,99]
        for a,b in zip(V[:-1],V[1:]): row('speed %.1f up'%a,lambda d:c(d)&(d.v>=a)&(d.v<b))
    print('THE FIFTEEN CELLS (from second, the lead made it)'); T={a:[] for a in arms}
    for p,n in F:
        for a,b,k in zip(ED[:-1],ED[1:],DN):
            c=lambda d:s2(d)&(d.pos==p)&(d.far>=a)&(d.far<b); row(n+' '+k,c)
            for q,x in X.items(): T[q].append(100*(x[c(x)].go.mean()-M[c(M)].go.mean()))
    for q,v in T.items(): v=np.abs(v); print('  %s: within 10 of 100 in %d of 15, past 25 in %d, middle miss %.1f'%(q,(v<=10).sum(),(v>25).sum(),np.median(v)))
    print('HIS OUTS: outs of tries, of 100 | by field')
    for t,c in (('from second',lambda d:d.frm==2),('from first',lambda d:d.frm==1)):
        for q,d in [('MLB',M)]+list(X.items()):
            d=d[d.st.isin(ST[:2] if t=='from second' else ST[2:])]; g=d[d.go>0]; print('  %-12s %-5s %d of %d, %.1f | '%(t,q,g.bout.sum(),len(g),100*g.bout.mean())+', '.join('%s %d of %d'%(n,g[g.pos==p].bout.sum(),(g.pos==p).sum()) for p,n in F))
    for q,x in X.items():
        g=x[(x.lead!='stayed')&(x.over==0)]; print('%s: %d flies where the lead went, a man behind (row a man); the throw went behind him %d; thrown at first %d (out %d), sent on at him %d (out %d)'%(q,len(g),(g.past>0).sum(),(g['at']==1).sum(),g[g['at']==1].bout.sum(),(g['at']==2).sum(),g[g['at']==2].bout.sum()))
