# 7b2r5n: first to third as the same reader reads MLB's plays and our own. Runners going with the pitch are left IN ours, unmarked, as they are in MLB's (two out: only the share that isn't a full count, about .38 of them, since MLB's full counts are out).   python3 -W ignore first.py ARM:DIR[:SEEDS] .. > out/first.txt
import sys,os; AR=[a.split(':') for a in sys.argv[1:]]; sys.argv=sys.argv[:1]; HH=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HH+'/../r24-07b2r5b']
from hits import *
from multiprocessing import Pool
import pickle,subprocess
r=pickle.load(open('/root/w9/r84.pkl','rb')); F_=dict(S=.75,U=.34,E=.23); S0=dict(d=0.,S=.75,U=.34,E=.23,a=0.); PS=dict(P0,one=True,ramp=(30.,120.,.45),tau=.74,eff=1.,turn=.33,rel=.33)
def played(arm,D,S='104,105,106,107'):
    nm_='all-'+arm+('' if S=='104,105,106,107' else '-'+S.replace(',','_')); P='/root/w9/%s.pkl'%nm_
    if not os.path.exists(P):
        d=both.ours(arm,[int(x) for x in S.split(',')],D); rg=np.random.default_rng(7); d=d[d.kind.isin(KD)&((d.steal==0)|(d.outs<2)|(rg.random(len(d))<.38))].copy(); d['ab']=d.seed*1000000+d.play; d['id']=np.arange(len(d)); d['far']=np.hypot(d.px,d.py); d['p']=np.degrees(np.arctan2(d.px,d.py))
        b=d.drop_duplicates('ab'); b.assign(o=b.occ.astype(float),z=27.)[['ev','la','p','L','o','far','z']].values.astype('f4').tofile('/root/w9/%s.f32'%nm_); subprocess.run(['sh',HH+'/../r24-07b2r4/toss61.sh',nm_,HH+'/../r24-07b2h4/arms/g4.json','12','/root/w9/%s.f32'%nm_],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,stdin=subprocess.DEVNULL); d.to_pickle(P)
    O=pd.read_pickle(P).rename(columns={'true':'tru'}); ab=O.drop_duplicates('ab').ab.values; O=O[O.kind=='s13']
    return prep_(build(O[['ab','id','kind','outs','occ','pos','L','v','vb','arm','tried','out','tru','est','la','p','seed','goal','nb']].assign(occ=O.occ.astype(int),full=0),tosses(ab,nm_),r))
def prep_(x): x=x.copy(); x['m']=margin(x); c=start(x,PS)[3]; x['half']=(c==3)*1.; x['ph']=(x.half*x.w).groupby(x.id).transform('sum'); return x
def frames():
    q=pd.read_pickle('/root/w9/q-g4x.pkl'); M=prep_(q[(q.kind=='s13')&(q.full==0)]); return {'MLB 24-25':M[M.y<2026],'MLB 2026':M[M.y==2026],**{a[0]:played(*a) for a in AR}}
u=lambda d:d.outs<2
G=[('air, none out',lambda d:(d.la>=10)&(d.outs==0)),('air, one out',lambda d:(d.la>=10)&(d.outs==1)),('ground, none out',lambda d:(d.la<10)&(d.outs==0)),('ground, one out',lambda d:(d.la<10)&(d.outs==1)),('two out, air',lambda d:(d.la>=10)&(d.outs==2)),('two out, ground',lambda d:(d.la<10)&(d.outs==2)),('air u2',lambda d:(d.la>=10)&u(d)),('ground u2',lambda d:(d.la<10)&u(d)),('two out',lambda d:d.outs==2),('air u2, clearly drops',lambda d:(d.la>=10)&u(d)&(d.ph<.2)),('air u2, may be caught',lambda d:(d.la>=10)&u(d)&(d.ph>.8)),('10 to 20 u2',lambda d:d.la.between(10,20)&u(d)),('20 up u2',lambda d:(d.la>20)&u(d))]
if __name__=='__main__':
    X=frames(); J=[];K=[]; N=10
    for w,d in X.items():
        for n,c in G:
            x=D2(d[c(d)])
            for h,hold in (('ask',dict(F_,d=0.)),('start',dict(F_,a=0.)),('both',F_)): K+=[(w,n,h,s) for s in [None]+list(range(N))]; J+=[(x,hold,.2,s,S0) for s in [None]+list(range(N))]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,3)))
    x_={k[:2]:j[0] for k,j in zip(K,J)}; v=lambda w,n,h,k:(R[(w,n,h,None)][0][k],np.std([R[(w,n,h,s)][0][k] for s in range(N)],ddof=1))
    print('FIRST TO THIRD on a single: plays, tries, outs of 100 tries | asks more, nothing missing | or: clock off by, no more asked (+: he is there sooner) and points against the ask | both free: clock, asks')
    for n,_ in G:
        for w in X:
            if (w,n) not in x_: continue
            x=x_[(w,n)]; print('  %-22s %-10s %5d %5.1f %4.1f | %+.2f (%.2f) | %+.2f (%.2f) %+5.1f | %+.2f (%.2f) %+.2f (%.2f) %+.1f'%(n,w,x.n,100*x.t.mean(),100*x.o.sum()/max(1,x.t.sum()),*v(w,n,'ask','a'),*v(w,n,'start','d'),R[(w,n,'start',None)][1]-R[(w,n,'ask',None)][1],*v(w,n,'both','d'),*v(w,n,'both','a'),R[(w,n,'both',None)][1]-R[(w,n,'ask',None)][1]))
