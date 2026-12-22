import json,sys,glob,csv,numpy as np
S=sys.argv[1]; rng=np.random.default_rng(1)
def dm(M,g):
    M=np.array(M,float)
    for x in np.unique(g): M[g==x]-=M[g==x].mean(0)
    return M
def reg(M): return np.linalg.lstsq(M[:,1:],M[:,0],rcond=None)[0][0]
def go(R,x,hold,t,w=False):
    R=[r for r in R if r['t']==t and r['n']>=250 and r['sw']>=80 and r.get(x) is not None and r['aa'] is not None]
    M=np.array([[100*r['wh']/r['sw'],r[x]]+[r[h] for h in hold] for r in R]); g=np.array([str(r['y'])+('' ) for r in R]); M=dm(M,g); ids=np.array([str(r['id']) for r in R]); 
    if w:
        k=np.array([np.sum(ids==i)>1 for i in ids]); M=dm(M[k],ids[k]); ids=ids[k]
    # residual SD of x given the held ones, so the slope is per own SD
    H=M[:,2:]; e=M[:,1]-H@np.linalg.lstsq(H,M[:,1],rcond=None)[0]; sd=e.std()
    u,inv=np.unique(ids,return_inverse=True); ix=[np.where(inv==i)[0] for i in range(len(u))]; B=[reg(M[np.concatenate([ix[j] for j in rng.integers(0,len(u),len(u))])]) for _ in range(150)]
    return reg(M),*np.percentile(B,[2.5,97.5]),sd,len(M)
f=lambda r:f"{r[0]*r[3]:+.2f} [{r[1]*r[3]:+.2f}, {r[2]*r[3]:+.2f}] n{r[4]}"
mlb=json.load(open(S+'/m2.json'))+json.load(open(S+'/m3.json'))
by={(str(r['y']),str(r['id']),r['t']):r for r in mlb}
for y in range(2021,2027):
    for b in csv.DictReader(open(f'{S}/../spin/sd_{y}.csv',encoding='utf-8-sig')):
        r=by.get((str(y),b['player_id'],b['api_pitch_type']))
        if r and b['active_spin']: r['eff']=float(b['active_spin'])
print("whiff points per SD of spin (velocity, arm angle held)")
eng={}
for p in sys.argv[2:]:
    eng[p]=[u for x in glob.glob(f'{S}/out/{p}-10[456].json') for u in json.load(open(x))['units']]
for t in 'FF SI FC SL CU CH FS'.split(): print(t,'MLB',f(go(mlb,'rpm',('v','aa'),t)),'|',' | '.join(f"{p} {f(go(u,'spin',('v','aa'),t))}" for p,u in eng.items()))
g=lambda r:f"{r[0]:+.2f} [{r[1]:+.2f}, {r[2]:+.2f}]"
print("whiff points per SD of spin efficiency (velocity, arm angle, spin held)")
for t in 'FF SI FC SL CU CH FS'.split(): print(t,'MLB',f(go(mlb,'eff',('v','aa','rpm'),t)),'|',' | '.join(f"{p} {f(go(u,'eff',('v','aa','spin'),t))}" for p,u in eng.items()))
print("FF ride an inch: MLB all",g(go(mlb,'ivb',('v','aa','hb'),'FF')),"within pitcher",g(go(mlb,'ivb',('v','aa','hb'),'FF',True)))
print("FF ride an inch, rpm held too: MLB",g(go(mlb,'ivb',('v','aa','hb','rpm'),'FF')))
for p,u in eng.items(): print(p,'ride',g(go(u,'ivb',('v','aa','hb'),'FF')),'Mastery held',g(go(u,'ivb',('v','aa','hb','mz'),'FF')))
a=[r for r in mlb if r['t']=='FF'];M=dm([[r['ivb'],r['hb'],r['rpm'],r['v'],r['aa']] for r in a],np.array([r['y'] for r in a]));
for i,n in((0,'ivb'),(1,'hb')):
    c=np.linalg.lstsq(M[:,2:],M[:,i],rcond=None)[0]; print('FF',n,'SD',M[:,i].std().round(2),'an SD of rpm =',(c[0]*M[:,2].std()).round(2),'in')

print("FF whiff points per SD of spin, ivb and hb held too: MLB",f(go(mlb,'rpm',('v','aa','ivb','hb'),'FF')))
for y in('21-23','24-26'):
    q=[r for r in mlb if (int(r['y'])<2024)==(y=='21-23')]; print(' FF',y,'spin',f(go(q,'rpm',('v','aa'),'FF')),'| eff',f(go(q,'eff',('v','aa','rpm'),'FF')))
print("whiff spread less noise, FF: MLB 4.79 [4.54, 5.03] | ",end='')
for p,u in eng.items():
    R=[r for r in u if r['t']=='FF' and r['n']>=250 and r['sw']>=80]; x=dm([[100*r['wh']/r['sw']] for r in R],np.array([r['y'] for r in R]))[:,0]; q=np.array([r['wh']/r['sw'] for r in R]); print(p,round(float(np.sqrt(x.var()-np.mean(1e4*q*(1-q)/np.array([r['sw'] for r in R])))),2),end=' ')
print()
