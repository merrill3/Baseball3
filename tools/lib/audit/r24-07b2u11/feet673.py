# 7b2u11, added after rows were seen: far673's question on drawn sets (its own weights rest on one set of tries). The emulator's tries thinned until their feet at the catch are spread as MLB's. On paper, NOT an arm.   python3 -W ignore feet673.py > out/feet673.txt
from emu673 import *; from mlb673 import used
def go(a):
    nm,s,n=a; c=chances(); l=copy.deepcopy(L0); e=E0.emu(c,l,1); w=np.clip(e['g0']*mult(l['when'],c,0),0,1)*.617; d=e['d']; m0=(w*d).sum()/w.sum(); M=used(mlbtries()); M=M[M.is_sba_delayed==0] if 'no delayed' in nm else M; E=np.arange(-14.5,15,1.); x=np.clip(d-m0,-14,14); b=np.histogram(x,E,weights=w)[0]/w.sum(); ix=np.clip(np.digitize(x,E)-1,0,len(E)-2)
    if 'MLB' in nm: q=(np.histogram(np.clip(M.d-M.d.mean(),-14,14),E)[0]/len(M)/np.maximum(b,1e-9))[ix]
    elif 'behind' in nm: q=np.where(d-m0<6,1.,0.)
    else: q=1.
    w=np.clip(w*q,0,1); w=w*28900/w.sum(); rng=np.random.default_rng(s); o=[]
    for r in range(n): i=np.flatnonzero(rng.random(len(w))<w); k=pd.DataFrame(dict(g=pd.factorize(c.g.values[i])[0],y=c.y.values[i],pout=e['pout'][i],pop=e['pop'][i],d=e['d'][i],sp=c.v.values[i])); k['out']=(rng.random(len(k))<k.pout)*1.; z=row(k); p=row(k,'pout'); o.append([z[0],z[2],p[0],p[2],within(k,'pout')[0],100*k.out.mean(),k.d.std()])
    return nm,o
V=['as played',"MLB's feet, no delayed","MLB's feet, every try",'none 6 ft or more behind']
with Pool(4) as p: R2=list(p.map(go,[(v,s,20) for v in V for s in range(4)]))
print('80 drawn sets of eight seasons a line; (sd of a set)')
for v in V: o=np.concatenate([x for n,x in R2 if n==v]); m,s=o.mean(0),o.std(0,ddof=1); print('%-26s row on outs %.2f (%.2f) tenth %.2f | row on the chance %.2f (%.2f) tenth %.2f; foot at a tenth of 10.2: %.2f | between tries %.2f | caught %.1f, sd of feet %.2f'%(v,m[0],s[0],m[1],m[2],s[2],m[3],m[2]*10.2/m[3],m[4],m[5],m[6]))
