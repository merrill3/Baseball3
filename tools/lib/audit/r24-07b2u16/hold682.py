# 7b2u16: why the emulator read pitchers' lasting spread in gain .97 where e2's seasons read .58. Both estimators on both sides.   python3 -W ignore hold682.py e2 SEED ..
from lib682 import *; import lib674 as Q; oursT,lists,seasons=Q.oursT,Q.lists,Q.seasons; arm=sys.argv[1]; S=[int(x) for x in sys.argv[2:]]; l0=lev5(arm); fz=lambda k:pd.factorize(k.p.astype(str)+'/'+k.y.astype(str))[0]
def nz(k): a=k.groupby(['y','p']).gain.agg(['size','mean']); return noise(a['mean'],a['size'])
def mom(k): return E0.lasting(fz(k),k.gain.values,np.ones(len(k)),5)
O=oursT(arm,S); M=lists();
def show(n,k):
    b=[nz(k[k.y!=y])[0] for y in sorted(k.y.unique())]; J=len(b); r=nz(k); print('  %-36s tries %6d | noise() %.2f (jackknife %.2f), one try %.2f | by moments %.2f'%(n,len(k),r[0],((J-1)/J*sum((x-np.mean(b))**2 for x in b))**.5,r[1],mom(k)))
print('THE SAME TRIES, TWO ESTIMATORS'); show(arm+', all tries',O); show(arm+', handed starts out',O[O.T2-OM['mean']<6])
P=seasons('pit').reset_index(drop=True); rng=np.random.default_rng(682); print("  MLB's season tables (the .94): noise() %.2f, pitcher-seasons redrawn: sd %.2f"%(noise(P.TG,P.n)[0],np.std([noise(P.TG.values[i],P.n.values[i])[0] for i in rng.integers(0,len(P),(300,len(P)))])))
a=O.groupby(['y','p']).gain.agg(['size','mean']); x,n=a['mean'].values,a['size'].values; print('  %s, pitcher-seasons redrawn: sd %.2f'%(arm,np.std([noise(x[i],n[i])[0] for i in rng.integers(0,len(x),(300,len(x)))])))
if os.environ.get('EMU')=='0': sys.exit()
c,t=load(DD,arm,S); c=c[c.base==1].reset_index(drop=True); H,A=prep(c); pk=fz(A); N=len(c)
print('FEET AT RELEASE, by moments (the lists carry no gain): pitchers\' lasting spread, handed starts in | out (jackknife by year or season)')
for a,k in (('MLB',M),(arm,O)):
    f=lambda k:E0.lasting(fz(k),k.T2.values,np.ones(len(k)),5); o=k[k.T2-OM['mean']<6]; jk=lambda k:(lambda b:((len(b)-1)/len(b)*sum((x-np.mean(b))**2 for x in b))**.5)([f(k[k.y!=y]) for y in sorted(k.y.unique())]); print('  %-4s %.2f (%.2f) | %.2f (%.2f)'%(a,f(k),jk(k),f(o),jk(o)))
print('THE EMULATOR: the weights by moments (what 680 fitted on), and tries drawn and read by noise()')
for h in (0.,.04,l0['hold'],.12,.16,.2):
    e,w=goes(c,H,A,dict(l0,hold=h)); A.attrs['pk']=pk; m=E6.erows(A,e,w,1)['hold']; o=w.copy(); o[N:]=0; q=slice(0,N)
    print('  hold.sd %.3f: weights %.2f | drawn %.2f (%.2f) | handed out: drawn %.2f (%.2f)'%(h,m,*drawn(pk,e['gain'],w),*drawn(pk[q],e['gain'][q],w[q])))
