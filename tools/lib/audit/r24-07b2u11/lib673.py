# 7b2u11: both sides' tries of second in one shape, and the row by one code. A side is a table of tries: g (catcher-season), y, out, pop, d (feet from second at the catch), sp (his top speed), s (seconds he still needs), m (seconds to spare, ours only). No names.
import sys,os,json,glob; H=os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); sys.path[:0]=[H,H+'/../r24-07b2u9']
from rows671 import *; H=os.path.dirname(os.path.abspath(__file__)); DD='/root/w/r668'; ALL=list(range(675,683)); BUILD=ALL[:4]; JUDGE=ALL[4:]
from scipy.stats import norm
def ourtries(S=ALL,arm='c4',rows=None):
    f='/root/w/ot-%s-%s.pk'%(arm,'_'.join(map(str,S)))
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    l=lev(arm); t=E0.tries(DD,arm,S,l); k=t[t.base==1].reset_index(drop=True); a=l['after'][0]; ld=l['path']-k.lead; o=1.05-l['hold']*k.hz-k.start-l['at']*l['adapt']*(crun(ld,27.5)-crun(ld,k.v))+k.fl      # his seconds of running by the catch, the battery's answer in it
    k['sp']=k.v; k['vc']=k.v*(1-np.exp(-o/TAU)); tr=crun(ld,k.v); k['ve']=k.v*(1-np.exp(-tr/TAU)); k['m']=k.margin+l['level'][0]; k['S']=100*norm.pdf(k.m/a)/a; k['s']=k['pop']+TAG-k.margin; k['t0']=o; k['g']=pd.factorize(k.c.astype(str)+'/'+k.y.astype(str))[0]; k['p']=pd.factorize(k.p.astype(str)+'/'+k.y.astype(str))[0]; k['i']=pd.factorize(k.r.astype(str)+'/'+k.y.astype(str))[0]; pickle.dump(k,open(f,'wb')); return k
FL='start_distance_to_target distance_to_target time_to_target generic_time_to_target pop_time seasonal_sprint_speed exp_cs is_runner_cs is_runner_sb is_sba_delayed is_pitchout is_throw_tracked is_throw_held r_primary_lead'.split()
def mlbtries():             # the lists as numbers: ids become counters, names are never read
    f='/root/w/mt.pk'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    r=[]
    for q in sorted(glob.glob('/root/w/svc/*-20*.json')):
        for z in json.load(open(q))['data']: r.append([z['catcher_id'],z['pitcher_id'],z['runner_id'],z['year'],z['pitch_hand']=='L',z['throw_type']]+[z[k] for k in FL])
    d=pd.DataFrame(r,columns=['c','p','r','y','left','throw']+FL)
    for k in FL: d[k]=pd.to_numeric(d[k])
    d['g']=pd.factorize(d.c.astype(str)+'/'+d.y.astype(str))[0]; d['p']=pd.factorize(d.p.astype(str)+'/'+d.y.astype(str))[0]; d['i']=pd.factorize(d.r.astype(str)+'/'+d.y.astype(str))[0]; d['cat']=d.c; d['out']=d.is_runner_cs; d['pop']=d.pop_time; d['d']=d.distance_to_target; d['sp']=d.seasonal_sprint_speed; d['s']=d.time_to_target; pickle.dump(d,open(f,'wb')); return d
def means(k,cols,least=15,w=None):      # catcher-season means (an empty number is left out of its own mean, as Savant's table does)
    n=np.bincount(k.g.values,w); G=len(n); o={'n':n}
    for c in cols: x=k[c].values.astype(float); q=~np.isnan(x); ww=q*1. if w is None else q*w; o[c]=np.bincount(k.g.values,np.where(q,x,0)*ww,G)/np.maximum(np.bincount(k.g.values,ww,G),1e-9)
    q=n>=least; return {c:v[q] for c,v in o.items()}
def fit(y,X,n): X=np.column_stack([np.ones(len(n))]+X); return ols(X,y,n.astype(float))
def row(k,y='out',least=15,x=100.,w=None,full=False):     # the row: (a foot, its error, the tenth, its error)
    a=means(k,[y,'pop','d','sp'],least,w); b,s=fit(x*a[y],[a['pop'],a['d'],a['sp']],a['n']); r=(b[2],s[2],-b[1]/10,s[1]/10); return r+(len(a['n']),a) if full else r
def halves(k,seed,least=15,w=None):     # each catcher-season's tries in two halves at random
    rng=np.random.default_rng(seed); u=rng.random(len(k)); i=np.lexsort((u,k.g.values)); g=k.g.values[i]; first=np.r_[True,g[1:]!=g[:-1]]; at=np.arange(len(g))-np.maximum.accumulate(np.where(first,np.arange(len(g)),0)); h=np.empty(len(k),int); h[i]=at%2; return h
def split(k,seed,y='out'):              # one split: r of the halves' mean distance (pop and speed held), its reach to a whole season; the foot by the halves, luck in the distance out; the plain foot on half-seasons
    h=halves(k,seed); n=np.bincount(k.g.values); q=k[n[k.g.values]>=15]; h=h[n[k.g.values]>=15]; A,B=[means(q[h==i],[y,'pop','d','sp'],1) for i in (0,1)]; N=A['n']+B['n']; P=(A['pop']*A['n']+B['pop']*B['n'])/N; V=(A['sp']*A['n']+B['sp']*B['n'])/N; w=np.sqrt(N); X=np.column_stack([np.ones(len(N)),P,V])*w[:,None]; Q=np.linalg.qr(X)[0]; R=lambda z:z*w-Q@(Q.T@(z*w))
    a,b,oa,ob=R(A['d']),R(B['d']),R(100*A[y]),R(100*B[y]); r=(a@b)/np.sqrt((a@a)*(b@b)); return r,2*r/(1+r),(oa@b+ob@a)/(2*(a@b)),(oa@a+ob@b)/(a@a+b@b),a@b/N.sum(),(a@a+b@b)/2/N.sum()
def within(k,y='out',extra=()):         # tries of one catcher-season against each other: a foot, speed held
    c=['d','sp',y]+list(extra); m=k.groupby('g')[c].transform('mean'); z=k[c]-m; X=z[['d','sp']+list(extra)].values; Y=100*z[y].values; b=np.linalg.lstsq(X,Y,rcond=None)[0]; e=Y-X@b; return b[0],np.sqrt((e@e)/(len(Y)-k.g.nunique()-X.shape[1])*np.linalg.inv(X.T@X)[0,0])
pcs=lambda x,q=(10,25,50,75,90),f='%.2f':' '.join(f%v for v in np.nanpercentile(x,q))
