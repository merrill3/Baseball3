# Where hits in the air go missing: singles and extra-base hits for 100 balls by launch and by where MLB's balls of that speed, launch and direction land. MLB beside tossed or played balls.   python3 airhits.py NAME=FILE[,FILE] ..
from told import *
a=pd.read_pickle(S+'/m/air.pkl'); a=a[(a.pull.abs()<45)&a.dist.notna()&a.la.between(8,60)]
def play(f): b=np.concatenate([np.fromfile(x,'<f4') for x in f.split(',')]); b=b.reshape(-1,23)[:,1:18] if 'toss' in f else b.reshape(-1,17); return pd.DataFrame(dict(ev=b[:,0],la=b[:,1],pull=b[:,3],k=np.clip(b[:,5]-7,0,4)))
from scipy.spatial import cKDTree
key=lambda d:np.c_[d.ev,d.la*1.2,d.pull*.4]; T_=cKDTree(key(a)); A={'MLB':a}
for x in sys.argv[1:]: n,_,f=x.partition('='); d=play(f); d=d[(d.pull.abs()<45)&d.la.between(8,60)].copy(); i=T_.query(key(d),k=5)[1]; d['dist']=np.median(a.dist.values[i],axis=1); q=a.k.values[i]; d['m1']=(q==1).mean(1); d['mx']=(q>1).mean(1); A[n]=d
i=T_.query(key(a),k=6)[1][:,1:]; a['dist']=np.median(a.dist.values[i],axis=1)   # both sides by the neighbours' distance
for t,c,B in(('launch','la',(8,12,16,20,25,30,40,60)),('distance','dist',(0,120,160,200,230,260,290,320,350,500))):
    for n,d in A.items():
        g=[d[(d[c]>=p)&(d[c]<q)] for p,q in zip(B,B[1:])]; print('%-8s %-6s share'%(t,n),z([100*len(x)/len(d) for x in g]),'| singles',z([100*(x.k==1).mean() for x in g]),'| more',z([100*(x.k>1).mean() for x in g]))
        if n!='MLB': print('%-8s %-6s same balls, MLB      '%('',''),'| singles',z([100*x.m1.mean() for x in g]),'| more',z([100*x.mx.mean() for x in g]),'| all singles %.2f, MLB on them %.2f; more %.2f, %.2f'%(100*(d.k==1).mean(),100*d.m1.mean(),100*(d.k>1).mean(),100*d.mx.mean()))
