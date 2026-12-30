# 7b2f24 (693), after rows were seen: ours by the same mapped seconds as MLB (same squares, same borrowing); and MLB on tracked plays only.   python3 -I -W ignore p3b.py
import os,sys,io,contextlib; H=os.path.dirname(os.path.abspath(sys.argv[0])); s=open(H+'/p3.py').read().split("def cell")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(s)
n=len(o); r=np.random.default_rng(9); G=lambda v,a:np.round((v-a)/15)*15+a+r.uniform(-7.5,7.5,n); q=o.copy(); q['trk']=r.random(n)<.7; X,Z=G(o.x,7),G(o.z,-6.5); q['r']=np.hypot(X,Z); k=[q.man,q.hit,q.err,q.L,np.digitize(q.ev,[75,90])]
for _,g_ in q.groupby(k): a,b=g_.index[g_.trk],g_.index[~g_.trk]; q.loc[b,'r']=q.r[r.choice(a,len(b))].values if len(a) else q.r[b]
q['raw']=q.r/(q.ev*1.4667); q['t']=tm(q); ow=lambda d,w:' '.join('%.1f'%(100*d[(d.man==p)][w].mean()) for p,_ in N4)
tr=m[m.trk]
for w in ('err','he'):
    print(w,'of 100, first second third short, by time: MLB all | MLB tracked only, weighted by nothing | ours on true seconds | ours on MLB\'s blurred ones')
    for l,h in zip(T,T[1:]): b=lambda d:d[(d.t>=l)&(d.t<h)]; print('  %.2f %s | %s | %s | %s'%(l,ow(b(m),w),ow(b(tr),w),ow(b(o),w),ow(b(q),w)))
