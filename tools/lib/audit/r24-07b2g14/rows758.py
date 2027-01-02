# 758: every row for MLB and the resampled draws into /root/w/*758*.npy; prints the hold, the thirds, the hitters' own SD.   python3 -I -B -W ignore rows758.py [draws]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib758 import *; import time
M=own(theirs()); A=prepare(M); S=Side(M,A); pd.to_pickle(A,W+'/hold758.pkl'); ST_=sets(S.gy,S.go)
try: E=early()
except Exception as x: E=None; print('no early years:',type(x).__name__)
if E is not None: EA={c:E[c].values for c in E}; EG=E.groupby('gm').y.first().values; EN=len(EG)
def draw(a):
    k,i=a; r=np.random.default_rng([758,SETS.index(k),i]); m=np.zeros(S.ng)
    for y in YS: g=np.flatnonzero(ST_[k]&(S.gy==y)); m+=np.bincount(r.choice(g,len(g)),minlength=S.ng) if len(g) else 0
    return S.rows(m)
def erow(m): return esix(EA['ev'],EA['la'],EA['res'],EA['gm'],m,m.sum())
def edraw(a): y,i=a; r=np.random.default_rng([758,y,i]); g=np.flatnonzero(EG==y); return erow(np.bincount(r.choice(g,len(g)),minlength=EN))
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 400; f=lambda v,fm='%.2f':' '.join(fm%x for x in v); i=touched(M,LIM); t=S.t; one=np.ones(S.ng)
    print('MLB swings',len(M),'| touched balls in the seven steps',i.sum(),'| in full cells',len(t['gm']),'| full cells %d of %d, keeping %.1f of 100 of the mix'%((A['mix']>0).sum(),(A['allmix']>0).sum(),100*A['mix'].sum()/A['allmix'].sum()),'| by kind',*('%s %.1f'%(KN[k],100*A['mix'][k*504:k*504+504].sum()/A['allmix'][k*504:k*504+504].sum()) for k in range(3)),'| F: %.1f'%(100*A['mf'].sum()/A['allmf'].sum()))
    print('cuts: height',f(A['cut'][0]),'side',f(A['cut'][1]),"| hitters' own SD of d cut at",f(A['tc']),'| balls by step',f(np.bincount(M.s[i],minlength=7),'%d')); w=S.w(np.ones(len(t['gm'])))
    for k in ('all','judged','2024','2025','2026'): v=S.kept(ST_[k][t['gm']].astype(float)).reshape(3,7); print(' of 100 of the mix with a ball inside each third (narrow; middle; wide), by step, %s:'%k,' ; '.join(f(100*x,'%.0f') for x in v))
    th2=dict(z=t['z'],ins=t['ins'],dep=t['dep'],two=100.*(t['st']>=2)); pl=M[i]
    for c in th2: print(' held mean of',c,'by step',f(np.bincount(S.ts,w*th2[c],21).reshape(3,7).mean(0)),'| as played',f([(pl[c] if c!='two' else 100.*(pl.st>=2))[pl.s==j].mean() for j in range(7)]),'| full cells, no hold',f(np.bincount(t['s'],th2[c],7)/np.bincount(t['s'])))
    q=pl; u,sd=spread(M); uu=u[i]; c=np.bincount(uu,minlength=len(sd)); y_=np.zeros(len(sd),int); y_[u]=M.y.values
    for k in (0,)+YS: z=(c>=300)&((y_==k)|(k==0)); print(" read only: hitters' own SD of d, 10th 50th 90th hitter",k or 'all',f(np.percentile(sd[z],[10,50,90])),'hitter-seasons',z.sum())
    print(' share of balls from each third by step',*(f(100*np.bincount(t['s'],t['th']==k)/np.bincount(t['s']),'%.0f') for k in range(3)),sep=' ; ')
    t0=time.time(); P=np.stack([[S.rows(v.astype(float),wy) for v in ST_.values()] for wy in (1,2)]); np.save(W+'/p758.npy',P); np.save(W+'/wt758.npy',np.bincount(M.s[i],minlength=7)/i.sum()); print('games',*('%s %d'%(k,v.sum()) for k,v in ST_.items()))
    h=S.h; gy=S.gy[h['gm']]; print('fouls with no launch or speed of 100:',*('%d %.1f'%(y,100*np.isnan(h['ev']+h['la'])[(h['res']==1)&(gy==y)].mean()) for y in YS),*('%d %.1f'%(y,100*np.isnan(EA['ev']+EA['la'])[(EA['res']==1)&(EA['y']==y)].mean()) for y in (EY if E is not None else ())))
    with Pool(4) as Q:
        for k,nn in (('judged',n),('2024',n),('2025',n),('2026',n),('input',n//2)): np.save(W+'/b758-%s.npy'%k,np.stack(Q.map(draw,[(k,j) for j in range(nn)],chunksize=5))); print(k,'drawn %.0f s'%(time.time()-t0),flush=True)
        if E is not None:
            np.save(W+'/pe758.npy',np.stack([erow((EG==y).astype(float)) for y in EY])); print('early: balls',len(E),'games a year',*((EG==y).sum() for y in EY))
            for y in EY: np.save(W+'/be758-%d.npy'%y,np.stack(Q.map(edraw,[(y,j) for j in range(n)],chunksize=5)))
