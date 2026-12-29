# 7b2x part 2, finer: what goes with being doubled off on a liner at an infielder, all at once (logistic); the spread between runners beside chance; whether tries leave a mark.   python3 -I -W ignore part2b.py > out/part2b.txt
import pandas as pd,numpy as np,re,json
a=pd.read_pickle('/root/w/d644.pkl'); a['g']=a.kind+np.where(a.of,' OF',' INF')
def leads(b):
    o={}
    for y in (2024,2025,2026):
        t=open('/root/w/lead/lead-%d-%s-Hold.html'%(y,{1:'2B',2:'3B'}[b])).read(); i=t.find('[{"entity_name"'); q=json.JSONDecoder().raw_decode(t[i:])[0]
        for r in q:
            if r['r_secondary_lead'] and r['n_init']>=20: o[(y,r['entity_id'])]=(float(r['r_primary_lead']),float(r['r_secondary_lead']))
    return o
for b in (1,2): 
    l=leads(b); a['lead%d'%b]=[l.get((y,int(i)),(np.nan,)*2)[1] if i==i else np.nan for y,i in zip(a.y,a['on_%db'%b])]
def fit(X,y,r=1e-6):
    w=np.zeros(X.shape[1])
    for _ in range(60):
        p=1/(1+np.exp(-X@w)); H=(X*(p*(1-p))[:,None]).T@X+r*np.eye(len(w)); d=np.linalg.solve(H,X.T@(y-p)-r*w); w+=d
        if abs(d).max()<1e-9: break
    return w,np.sqrt(np.diag(np.linalg.inv(H))),p
a['full']=(a.balls==3)&(a.strikes==2)
def model(q,b,cols):
    q=q.copy(); q['bag']=q['bag%d'%b]; q['ahead']=(q.on2 if b==1 else q.on1)*1.; q['own']=(q.who=={1:'1B',2:'x',3:'3B'}[b])*1.; q['near2']=q.who.isin(['2B','SS'])*1.; q['P']=(q.who=='P')*1.; q['v']=q['v%d'%b]; q['one']=(q.outs_when_up==1)*1.; q['la']=q.launch_angle; q['full1']=q.full*1.
    if b<3: q['lead']=q['lead%d'%b]
    q=q.dropna(subset=cols); X=np.c_[np.ones(len(q)),q[cols].values.astype(float)]; y=q['d%d'%b].values*1.
    w,s,p=fit(X,y); print('  n %d, out %d:'%(len(q),y.sum()),'; '.join('%s %+.3f (%.3f)'%(c,w[i+1],s[i+1]) for i,c in enumerate(cols))); return q.assign(p=p)
I=a[a.g=='liner INF']; q1=I[I.on1]; q2=I[I.on2]; q3=I[I.on3]
if __name__=='__main__':
    print('logistic, log odds a unit (error). bag: feet from the bag he left; air: seconds; v: ft/s; lead: feet at release (Savant, runner-season, held); own: caught by the bag\'s own man')
    print('off first'); m1=model(q1,1,['air','bag','own','P','ahead','full1','v','lead']); model(q1,1,['air','la','bag','own','P','ahead','full1','v','lead']); m0=model(q1,1,['air','bag','own','P','ahead','full1'])
    print('off first, not the first baseman\'s catch'); model(q1[q1.who!='1B'],1,['air','bag','P','ahead','full1','v','lead']); print('the first baseman\'s catch'); model(q1[q1.who=='1B'],1,['air','bag','ahead','full1','v','lead'])
    print('off second'); m2=model(q2,2,['air','bag','near2','ahead','full1','v','lead']); print('off third'); model(q3,3,['air','bag','own','v'])
    print('\nspread between runners (all three seasons), against the model above without speed or lead: chi = sum (out - expected)^2 / its chance variance, over runners')
    for b,m in ((1,m0),(2,model(q2,2,['air','bag','near2','ahead','full1']))):
        g=m.groupby('on_%db'%b).apply(lambda x:pd.Series(dict(n=len(x),o=x['d%d'%b].sum(),e=x.p.sum(),v=(x.p*(1-x.p)).sum())))
        for lo in (3,5,8):
            z=g[g.n>=lo]; r=np.random.default_rng(1); M=m[m['on_%db'%b].isin(z.index)]; code=M['on_%db'%b].astype('category').cat.codes.values; k=len(z); ev=np.bincount(code,M.p.values,k); vv=np.bincount(code,(M.p*(1-M.p)).values,k)
            f=lambda y:(((np.bincount(code,y,k)-ev)**2).sum()/vv.sum()); real=f(M['d%d'%b].values*1.); sim=[f((r.random(len(M))<M.p.values)*1.) for _ in range(2000)]
            print('  off %d, runners with %d+ chances: %d (most %d); spread/chance %.3f; chance alone gives %.3f to %.3f (middle 90)'%(b,lo,k,z.n.max(),real,*np.quantile(sim,[.05,.95])))
    print('\nthe same runner in two seasons is too few chances to pair: median chances a runner-season',q1.groupby(['y','on_1b']).size().median())
    print('\nmarks a try leaves: liners and flies and pops caught, nobody doubled off, the words\' extra sentences (names out)')
    n=a[~a.D]
    for g in ('liner INF','pop INF','fly INF','liner OF','fly OF'):
        z=n[n.g==g]; e=z[z.t.str.contains('error')&~z.t.str.contains(r'^[^.]*error')]; ch=z[z.t.str.contains('challenge|overturn|reviewed')]
        print(g,'n',len(z),'error by the thrower',len(e),e.groupby('y').size().to_dict(),'reviews',len(ch))
        c=e.t.str.extract(r'((?:throwing|fielding|missed|dropped|error)[^.]*error[^.]*)')[0].fillna(e.t.str.slice(0,120)).value_counts().head(4); print('    ',c.to_dict())
        if len(ch): print('    ',ch.t.str.slice(0,150).value_counts().head(5).to_dict())
    d=a[a.D]; ch=d[d.t.str.contains('challenge|overturn|reviewed')]; print('doubled off after a review',len(ch),ch.t.str.extract(r'^([^:]*):')[0].value_counts().head(8).to_dict())
    ch=a[a.t.str.contains('challenge|overturn|reviewed')&~a.of]; print('all reviews on infielders\' catches',ch.t.str.extract(r'^([^:]*):')[0].value_counts().head(12).to_dict())
    z=n[(n.g=='liner INF')&n.ev.str.contains(r'E\d',na=False)]; print('codes with an error after an infielder\'s caught liner',len(z),z.groupby('y').size().to_dict(),z.ev.str.replace(r'^\d+/[A-Z]*\d*[A-Z+-]*','',regex=True).head(30).tolist())
    print('of doubled off, the throw: codes with one man',int(d[d.g=='liner INF'].self.sum()),'; two men (one throw)',int((~d[d.g=='liner INF'].self&(d[d.g=='liner INF'].t.str.extract(r'^([^.]*)\.')[0].fillna('').str.count('<')==2)).sum()),'; three or more',int((d[d.g=='liner INF'].t.str.extract(r'^([^.]*)\.')[0].fillna('').str.count('<')>2).sum()))
