# Do pitchers throw a changeup more when its seams move it more? python3 -I mlb_mix.py UNITS2 UNITS3 SPINDIR [ENGINE.json ...]
import csv,json,math,sys,glob,collections,numpy as np
C={**json.load(open(sys.argv[2])),**json.load(open(sys.argv[1]))}
tot=collections.Counter()
for k,g in C.items(): y,p,t=k.split('|'); tot[y,p]+=g['n']
R=[]
for y in range(2021,2027):
    for r in csv.DictReader(open(f'{sys.argv[3]}/sd_{y}.csv',encoding='utf-8-sig')):
        t,p=r['api_pitch_type'],r['player_id']; c=C.get(f'{y}|{p}|{t}')
        if not c or c['aa'] is None: continue
        try: a=(float(r['movement_inferred'])-float(r['hawkeye_measured'])+180)%360-180; act=float(r['active_spin'])*float(r['spin_rate'])/float(r['release_speed'])
        except ValueError: continue
        if r['pitch_hand']=='L': a=-a
        R.append((t,str(y),p,c['n'],tot[str(y),p],math.hypot(c['ivb'],c['hb'])*math.sin(math.radians(a)),act,c['aa'],c['v'],c['ivb'],c['hb']))
rng=np.random.default_rng(5)
def dm(M,g):
    M=M.copy()
    for x in np.unique(g): M[g==x]-=M[g==x].mean(0)
    return M
def fit(M): return np.linalg.lstsq(M[:,1:],M[:,0],rcond=None)[0][0]
def rep(name,M,ids,sdref=None):
    b=fit(M); u,i=np.unique(ids,return_inverse=True); ix=[np.flatnonzero(i==k) for k in range(len(u))]
    B=[fit(M[np.concatenate([ix[k] for k in rng.integers(0,len(u),len(u))])]) for _ in range(400)]
    print(f'{name}: n {len(M)}, share points per inch of seam {b:+.2f} [{np.percentile(B,2.5):+.2f}, {np.percentile(B,97.5):+.2f}], share SD {M[:,0].std():.1f}')
for t in ('CH','SI','FC','SL','CU','FS','FF'):
    Q=[r for r in R if r[0]==t and r[4]>=500 and r[3]>=50]; ids=np.array([r[2] for r in Q]); y=np.array([r[1] for r in Q])
    A=np.array([[100*r[3]/r[4],r[5],r[6],r[7],r[7]**2,r[8]] for r in Q],float)
    rep('MLB '+t+' between pitchers (spin, slot, velocity held)',dm(A,y),ids)
    d={(r[2],r[1]):a for r,a in zip(Q,dm(A,y))}; W=[(k[0],d[k[0],str(int(k[1])+1)]-d[k]) for k in d if (k[0],str(int(k[1])+1)) in d]
    if len(W)>60: rep('MLB '+t+' same pitcher, year to year',np.array([w[1] for w in W]),np.array([w[0] for w in W]))
if len(sys.argv)>4:
    U=[u for f in sys.argv[4:] for u in json.load(open(f))['units']]; T=collections.Counter()
    for u in U: T[u['id']]+=u['n']
    print({k:U[0][k] for k in U[0]})
    for t in ('CH','SI','FC','SL','CU','FS','FF'):
        Q=[u for u in U if u['t']==t and T[u['id']]>=500 and u['n']>=50 and u.get('seam') is not None]
        if Q:
            A=np.array([[100*u['n']/T[u['id']],u['seam'],u['eff']*u['rpm']/u['v'],u['aa'],u['aa']**2,u['v']] for u in Q]); rep('ENGINE '+t,dm(A,np.array([str(u['y']) for u in Q])),np.array([u['id'] for u in Q]))
