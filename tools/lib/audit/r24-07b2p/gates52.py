# 7b2p (552): Part 3's speed gates, every one on a pitcher's own fastball or his own step under it (547d's split.py and spread.py, same definitions).
#   python3 -W ignore gates52.py read NAME [2026]    a world's rows and their errors (pitchers drawn again with every season they have), kept in /root/w/v/g-NAME.pkl   (NAME: mlb, or an arm framed by frame.py)
#   python3 -W ignore gates52.py widths BASE         two errors for every step (MLB and the base together), to out/widths.json: written before any season with the levers
#   python3 -W ignore gates52.py judge ARM ..        the table (MLB, 2026 alone, the arms), pass or fail against out/widths.json
import sys,os,json,numpy as np,pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07d')
from split import load,table,KD
P=[10,25,50,75,90]; B=200
def wsum(x,w): return (x*w).sum()/w.sum() if w.sum() else np.nan
def rows(name,ys=None,boot=True):
    d=load(name,ys); a,gap,G=table(d); pid=lambda i:np.where(i%10000<1000,i,i//10000)   # ours: the same id in another season is the same draw (seeds are the 'years')
    who=lambda i:np.asarray(i)//10000
    q=a[a.k<2].copy(); q['r']+=q.n*gap*(q.k==1); R=q.groupby(['id','sp'])[['n','r']].sum().reset_index()
    # by pitches: every pitch of his at his own rested fastball (547d's row)
    al=a.assign(x=a.A*a.n).groupby(['id','sp'])[['n','x']].sum().reset_index()
    u=d[d.k==0].groupby(['yr','pitcher','sp']).v.agg(['mean','size']).reset_index(); u=u[u['size']>=50]; u['id']=u.pitcher.astype('int64')*10000+u.yr
    S=a.assign(st=a.r-a.n*a.A).groupby(['id','k'])[['st','n']].sum(); S=S[S.n>=50]; S['s']=S.st/S.n; S=S.reset_index(); S['A']=S.id.map(a.groupby('id').A0.first())
    y=d[d.k>=0].copy(); g=y.groupby(['yr','game_pk','pitcher','k']).v; y['w']=(y.v-g.transform('mean'))**2; y['one']=1/g.transform('size'); y['id']=y.pitcher.astype('int64')*10000+y.yr
    y=y[y.one<1]; W=y.groupby(['id','k']).agg(ss=('w','sum'),n=('w','size'),gr=('one','sum')).reset_index(); W['df']=W.n-W.gr
    sets=[al,u,S,W]; ids=[who(t.id) for t in sets]; allp=np.unique(np.concatenate(ids)); ix=[np.searchsorted(allp,i) for i in ids]
    def one(w):
        o={}; wa,wu,ws,ww=[w[i] for i in ix]; n=al.n.values*wa; x=al.x.values*wa; sp=al.sp.values.astype(bool)
        o['rest all'],o['rest SP'],o['rest RP']=x.sum()/n.sum(),x[sp].sum()/n[sp].sum(),x[~sp].sum()/n[~sp].sum(); o['RP less SP']=o['rest RP']-o['rest SP']
        pc=lambda v,c:np.percentile(np.repeat(v,c.astype(int)),P)
        for l,m in (('SP',u.sp.values),('RP',~u.sp.values)):
            m=m.astype(bool)
            for p,v in zip(P,pc(u['mean'].values[m],wu[m])): o['FF %s %d'%(l,p)]=v
        for k in range(1,8):
            m=(S.k==k).values
            for p,v in zip(P,pc(S.s.values[m],ws[m])): o['step %s %d'%(KD[k],p)]=v
            o['step %s sd'%KD[k]]=np.repeat(S.s.values[m],ws[m].astype(int)).std(); o['step %s mean'%KD[k]]=np.repeat(S.s.values[m],ws[m].astype(int)).mean()
        for k in range(8):
            m=(W.k==k).values; o['inside %s'%KD[k]]=((W.ss.values*ww)[m].sum()/(W.df.values*ww)[m].sum())**.5
        for l,ks in (('fastballs',(0,1)),('the rest',(2,3,4,5,6,7))): m=W.k.isin(ks).values; o['inside '+l]=((W.ss.values*ww)[m].sum()/(W.df.values*ww)[m].sum())**.5
        return o
    r=np.random.default_rng(1); v=pd.Series(one(np.ones(len(allp)))); N=len(allp)
    e=pd.DataFrame([one(np.bincount(r.integers(0,N,N),minlength=N)) for _ in range(B)]).std() if boot else v*0
    T=S.pivot(index='id',columns='k',values='s'); pc2=W.groupby(['id','k'])[['ss','df']].sum().reset_index(); pc2=pc2[pc2.df>=100]; pc2['sd']=(pc2.ss/pc2.df)**.5
    ex={'n':S.groupby('k').size().to_dict(),'together':{'%d-%d'%c:(T[list(c)].dropna().corr().iloc[0,1],len(T[list(c)].dropna())) for c in ((3,4),(4,5),(3,5))},'own inside':{k:np.percentile(pc2[pc2.k==k].sd,P) for k in range(8)},'S':S}
    out=dict(v=v,e=e,x=ex); pd.to_pickle(out,'/root/w/v/g-%s%s.pkl'%(name,'26' if ys else '')); return out
def width(b):
    m,o=pd.read_pickle('/root/w/v/g-mlb.pkl'),pd.read_pickle('/root/w/v/g-%s.pkl'%b); W={}
    for k in range(1,8):
        for p in P: n='step %s %d'%(KD[k],p); W[n]=round(min(.8,max(2*float(np.hypot(m['e'][n],o['e'][n])),.2)),2)   # 547d's widths: .2 to .8
    W.update({'rest all':.2,'rest SP':.3,'rest RP':.3,'RP less SP':.3,'FF SP 10':.5,'FF SP 50':.3,'FF SP 90':.5,'FF RP 10':.4,'FF RP 50':.2,'FF RP 90':.4})
    W.update({'inside '+n:.1 for n in KD+['fastballs','the rest']}); json.dump(W,open(H+'/out/widths.json','w'),indent=1); return W
if __name__=='__main__':
    c=sys.argv[1]
    if c=='read': o=rows(sys.argv[2],(2026,) if '2026' in sys.argv else None); print(sys.argv[2],o['x']['n'])
    elif c=='widths':
        W=width(sys.argv[2]); print('two errors:'); [print('  %-10s'%k,' '.join('%.2f'%W['step %s %d'%(k,p)] for p in P)) for k in KD[1:]]
    else:
        W=json.load(open(H+'/out/widths.json')); A=['mlb','mlb26']+sys.argv[2:]; G={a:pd.read_pickle('/root/w/v/g-%s.pkl'%a) for a in A}; print('%-22s %7s'%('row','within'),' '.join('%14s'%a for a in A)); bad={a:[] for a in A[2:]}
        for r in G['mlb']['v'].index:
            l='%-22s %7s'%(r,W.get(r,'read'))
            for a in A:
                v=G[a]['v'][r]; t='%.2f'%v
                if a not in('mlb','mlb26'): D=round(v-G['mlb']['v'][r],2); t+=' (%+.2f)'%D; f=r in W and abs(D)>W[r]+1e-9; t+='*' if f else ' '; bad[a]+=[r] if f else []
                l+=' %15s'%t
            print(l)
        for a in A[2:]: print(a,'fails %d of %d:'%(len(bad[a]),len(W)),', '.join(bad[a]))
        print('steps together in one pitcher, r (n): slider-sweeper, sweeper-curve, slider-curve'); [print('  %-8s'%a,' '.join('%.2f (%d)'%G[a]['x']['together'][c] for c in ('3-4','4-5','3-5'))) for a in A]
        print("a pitcher's own spread inside a game, by pitcher (10 25 50 75 90), 100 pitches of the kind up"); [print('  %-10s'%KD[k],' | '.join('%s %s'%(a,' '.join('%.2f'%x for x in G[a]['x']['own inside'][k])) for a in A)) for k in range(8)]
