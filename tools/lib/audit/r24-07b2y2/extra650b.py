# 7b2y2 (650b): written AFTER the verdict was read; judges nothing. Outs lost in all and by name; what the missed catches were worth (arms/err.json's own chances on the throws played); the same for wild throws to first past 135 ft, by who.   python3 -W ignore extra650b.py DIR SEED ..
import sys,json
from read650 import *
M=json.load(open(H+'/arms/err.json'))['ERR.grounder']['miss']; W=[one((a,s)) for a in ('err','hbfw2') for s in S]; ns=len(S)
for a,w in (('err',W[:ns]),('hbfw2',W[ns:])):
    n=2430/sum(x[1] for x in w); d=pd.concat([x[0] for x in w],ignore_index=True); e=d.code.eq('E'); q=np.array([(x[0].code.eq('E')&f(x[0])).sum()*2430/x[1] for f in (lambda y:True,lambda y:y.fc.ne(1),lambda y:y.fc.eq(1),lambda y:y.k0.eq('g')&(y.la<10)) for x in w]).reshape(4,ns)
    print(a,'outs lost a season: in all, by name, choices with an error, on grounders (one error; seasons)'); [print('   %.0f (%.0f; %.0f to %.0f)'%(v.mean(),v.std(ddof=1)/ns**.5,v.min(),v.max())) for v in q]
    if a=='err':
        lead=np.select([d.b==2,d.b==3,d.b==4],[d.r1.eq(0),d.r2.eq(0),d.r3.eq(0)],False); made=((d.b==1)&d.code.isin(['GO','DP'])&d.bt.eq(0))|lead; C=e&d.k0.eq('g')&d.b.notna()&(d.fl!=d.pos); t=d[d.k0.eq('g')&(d.car==0)&(d.la<10)&(made|C)].copy(); t['C']=C
        hand=t.id.map(d.dropna(subset=['id']).groupby('id').hands.mean())
        def pr(b,c): b=M[{1:'first',2:'second',3:'third',4:'home'}[int(b)]]; return b if not isinstance(b,dict) else b.get(PN.get(c),0)
        t['p']=[pr(b,c) for b,c in zip(t.b,t.cv)]; ch=d.groupby(d.id.map(str)).hands.mean()
        print('   missed catches, catcher at Hands 1: base and who | throws a season | worth, got a season')
        for (b,c),z in t.groupby(['b','cv']):
            if len(z)*n>150: print('     %d %-2s %6.0f | %5.1f %5.1f'%(b,PN.get(c),len(z)*n,z.p.sum()*n,z.C.sum()*n))
        s=(t.p*(1-t.p)).sum()**.5*n; print('     all %.0f | %.1f %.1f (chances alone spread it %.1f)'%(len(t)*n,t.p.sum()*n,t.C.sum()*n,s))
        print('     by thrower, worth and got: '+'; '.join('%s %.0f %.0f'%(PN[p],z.p.sum()*n,z.C.sum()*n) for p,z in t.groupby('pos') if p!=2))
        z=d[d.k0.eq('g')&(d.car==0)&(d.la<10)&(d.b==1)&(made|(e&d.b.notna()))&d.pos.between(4,6)&(d.d>=135)&(d.d<175)]; T=z.code.eq('E')&(z.fl==z.pos); print('   to first past 135 ft: '+'; '.join('%s %d of %d'%(PN[p],T[z.pos==p].sum(),(z.pos==p).sum()) for p in (4,5,6)))
