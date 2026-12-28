# 7b2r5b, the ruled try (609a): second to home as the SAME reader reads MLB's plays and each played arm's (its clock keeps wait .4, front .65, no extra ask; so a later start or a bigger ask both read as "asks more").
#   python3 -W ignore like.py b9:/root/w/r84 [b10:/root/w/r87 ..] > out/like.txt      seconds he asks more (error); seen .75 as read, unseen .34, error .23, nothing missing: why.py's hold.
import sys; AR=[a.split(':') for a in sys.argv[1:]]; sys.argv=sys.argv[:1]
from hits import *
from multiprocessing import Pool
import pickle,subprocess
r=pickle.load(open('/root/w9/r84.pkl','rb')); F_=dict(S=.75,U=.34,E=.23,d=0.); S0=dict(d=0.,S=.75,U=.34,E=.23,a=0.)
def played(arm,D):
    nm='own-'+arm; P='/root/w9/%s.pkl'%nm
    if not os.path.exists(P):
        d=both.ours(arm,[104,105,106,107],D); d=d[d.kind.isin(KD)&(d.steal==0)].copy(); d['ab']=d.seed*1000000+d.play; d['id']=np.arange(len(d)); d['far']=np.hypot(d.px,d.py); d['p']=np.degrees(np.arctan2(d.px,d.py))
        b=d.drop_duplicates('ab'); b.assign(o=b.occ.astype(float),z=27.)[['ev','la','p','L','o','far','z']].values.astype('f4').tofile('/root/w9/%s.f32'%nm); subprocess.run(['sh',Q_+'/../r24-07b2r4/toss61.sh',nm,Q_+'/../r24-07b2h4/arms/g4.json','12','/root/w9/%s.f32'%nm],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,stdin=subprocess.DEVNULL); d.to_pickle(P)
    O=pd.read_pickle(P).rename(columns={'true':'tru'}); ab=O.drop_duplicates('ab').ab.values; O=O[O.kind=='s2h']
    N=build(O[['ab','id','kind','outs','occ','pos','L','v','vb','arm','tried','out','tru','est','la','p','seed','goal','nb']].assign(occ=O.occ.astype(int),full=0),tosses(ab,nm),r); N['m']=margin(N); return N
if __name__=='__main__':
    q=pd.read_pickle('/root/w9/q-g4x.pkl'); M=q[(q.kind=='s2h')&(q.full==0)].copy(); del q; M['m']=margin(M); X={'MLB 24-25':M[M.y<2026],'MLB 2026':M[M.y==2026],**{a:played(a,D) for a,D in AR}}
    G=[('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1),('two out',lambda d:d.outs==2),('none out, in the air',lambda d:(d.outs==0)&(d.la>=10)),('one out, in the air',lambda d:(d.outs==1)&(d.la>=10)),('none out, on the ground',lambda d:(d.outs==0)&(d.la<10)),('one out, on the ground',lambda d:(d.outs==1)&(d.la<10))]
    J=[];K=[]
    for w,d in X.items():
        for n,c in G: x=D2(d[c(d)]); K+=[(w,n,s) for s in [None]+list(range(12))]; J+=[(x,F_,.2,s,S0) for s in [None]+list(range(12))]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,2)))
    x_={k[:2]:j[0] for k,j in zip(K,J)}; a={}
    print('SECOND TO HOME, asks more than the reader\'s clock has him ask, s (error) [tries of 100, outs of 100 tries]')
    for w in X:
        for n,_ in G: a[(w,n)]=(R[(w,n,None)][0]['a'],np.std([R[(w,n,s)][0]['a'] for s in range(12)],ddof=1))
        print('  %-10s '%w+' | '.join('%s %+.2f (%.2f) [%.0f %.1f]'%(n,*a[(w,n)],100*x_[(w,n)].t.mean(),100*x_[(w,n)].o.sum()/x_[(w,n)].t.sum()) for n,_ in G))
    for m in ('MLB 24-25','MLB 2026'):
        print('  how far from %s, none out and one out together (sum of squared gaps over their errors): '%m+' | '.join('%s %.1f'%(w,sum((a[(w,n)][0]-a[(m,n)][0])**2/(a[(w,n)][1]**2+a[(m,n)][1]**2) for n in ('none out','one out'))) for w,_ in AR))
