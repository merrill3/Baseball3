# 7b2u4 part 3: how often a lever that does nothing, and a model that is right, would pass the verdict's rule, from build seasons only.   python3 -W ignore null662.py DIR ARM[,ARM..] SAVED614.json[,..] SEED ..  > out/null662.txt ; the rule it settles is in rule662.json (judge662.py reads it)
#   A right model: ours is MLB's truth plus four seasons' luck (whole build seasons, each less its arm's mean, x (4/3)^.5, so rows keep their ties), and MLB's row is its truth plus its own printed error. A fitted row was set to MLB's row itself, so only our luck and the fit's are in it.
import sys; from lib662 import *; from judge662 import *
def rowsof(o,feet,S):
    c=cells(o); w=reader(o,feet); r={' '.join(map(str,k)):v for k,v in c.items()}; r.update(w); return r
if __name__=='__main__':
    D,A,SV=sys.argv[1],sys.argv[2].split(','),sys.argv[3].split(','); S=[int(x) for x in sys.argv[4:]]; M=target(); fl=json.load(open(H+'/rule662.json')); X=[]
    for a in A:
        f='%s/%s.rows.json'%(D,a)
        if not os.path.exists(f): r=rowsof(ours(D,a,S),json.load(open('%s/arms/l%s.json'%(H,a[1:])))['feet'],S); json.dump({k:[float(v[0]),float(v[1]),[float(q) for q in v[2]]] for k,v in r.items()},open(f,'w'))
        r=json.load(open(f)); X.append({k:(np.array(r[k][2]),r[k][1]) for k in NOT+FITTED})
    K=NOT+FITTED; nf=len(NOT); R=np.array([np.concatenate([x[k][0]-x[k][0].mean() for x in X]) for k in K])*(4/3)**.5; own=np.array([np.mean([x[k][1] for x in X]) for k in K]); own=np.minimum(own,R.std(1)/2); Me=np.array([M[k][1] for k in K]); fo=np.array([FLOOR.get(k,0) for k in K]); rng=np.random.default_rng(662); n=R.shape[1]; N=20000; r614=null614(SV)
    def sim(shift,name):
        c=[]; 
        for _ in range(N):
            q=R[:,rng.choice(n,4,replace=False)]; e=np.maximum(q.std(1,ddof=1)/2,own); m=np.where(np.arange(len(K))<nf,rng.normal(0,1,len(K))*Me,rng.normal(0,1,len(K))*own/2); z=np.abs(q.mean(1)+shift+m)/np.sqrt(e**2+Me**2+fo**2); c.append(((z[:nf]>2).sum(),(z[:nf]>3).sum(),(z[nf:]>2).sum(),(z[nf:]>3).sum()))
        c=np.array(c); print('\n%s (%d draws of four from %d build seasons)'%(name,N,n)); print('  the %d rows not fitted: past two errors, 0 1 2 3 4 5 or more: %s of 100; any past three %.1f, two or more past three %.1f'%(nf,' '.join('%.1f'%(100*((c[:,0]==i) if i<5 else c[:,0]>=5).mean()) for i in range(6)),100*(c[:,1]>0).mean(),100*(c[:,1]>1).mean())); print('  the %d fitted: past two, more than %d: %.1f; any past three %.1f'%(len(K)-nf,fl['fit2'],100*(c[:,2]>fl['fit2']).mean(),100*(c[:,3]>0).mean()))
        for n2 in range(1,7):
            for n3 in (0,1,2): 
                p=((c[:,0]<=n2)&(c[:,1]<=n3)&(c[:,2]<=fl['fit2'])&(c[:,3]<=fl['fit3'])).mean(); print('   not fitted: %d past two, %d past three allowed: these two parts pass %.1f, with 614\'s %.1f %s'%(n2,n3,100*p,100*p*r614,'<- the rule' if (n2,n3)==(fl['not2'],fl['not3']) else ''))
    sim(0,'A MODEL THAT IS RIGHT')
    w=np.zeros(len(K)); now={'spread':13.9,'foot':-6.19,'share':91,'out third 1':24.8,'out third 2':23.1,'out third 3':19.7,'tries 10':.38,'tries 50':1.75,'tries 90':5.05,'gain third 1':32.6,'gain third 2':19.1,'gain third 3':10.3,'habit':.49,'tries third 1':1.02,'tries third 2':1.94,'tries third 3':3.84}
    for k,v in now.items(): w[K.index(k)]=v-M[k][0]
    sim(w,'LEVERS THAT DO NOTHING (`when` as 661 read it)'); w[nf:]=0; sim(w,'THE SAME, its fitted rows forgiven')
