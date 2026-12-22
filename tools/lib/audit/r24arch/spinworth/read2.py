import json,glob,sys,numpy as np
S='/tmp/claude-0/s/436410762147/scratchpad/'; rng=np.random.default_rng(3)
def dm(M,g):
    M=M.copy()
    for x in np.unique(g): M[g==x]-=M[g==x].mean(0)
    return M
def rd(R,mlb):
    R=[r for r in R if r['t']=='FF' and r['n']>=250 and r['sw']>=80 and r['aa'] is not None and r.get('rpm')]
    k=['ivb','hb','v','aa','rpm']+([] if mlb else ['eff']); M=np.array([[100*r['wh']/r['sw']]+[r[x] for x in k] for r in R]); g=np.array([str(r['y']) for r in R]); M=dm(M,g); i={n:j+1 for j,n in enumerate(k)}
    sd=M[:,i['rpm']].std(); q=lambda y,x,h: np.linalg.lstsq(M[:,[i[x]]+[i[z] for z in h]],M[:,y],rcond=None)[0][0]
    out={'n':len(R),'g1 ride':q(0,'ivb',['v','aa','hb']),'g8':q(0,'rpm',['v','aa'])*sd,'g8b':q(0,'rpm',['v','aa','ivb','hb'])*sd,'rise per SD rpm':q(1,'rpm',['v','aa'])*sd,'run per SD rpm':q(2,'rpm',['v','aa'])*sd,'SD ivb':M[:,1].std()}
    if not mlb: out['g9']=q(0,'eff',['v','aa','rpm'])*M[:,i['eff']].std()
    p=np.array([r['wh']/r['sw'] for r in R]); out['spread']=np.sqrt(M[:,0].var()-np.mean(1e4*p*(1-p)/np.array([r['sw'] for r in R]))); return {a:round(float(b),2) for a,b in out.items()}
m=json.load(open(S+'r2/m2.json'))+json.load(open(S+'r2/m3.json')); print('MLB',rd(m,1))
for p in sys.argv[1:]:
    f=sorted(glob.glob(S+f'r3/out/{p}-*.json')); print(p,len(f),rd([u for x in f for u in json.load(open(x))['units']],0))
