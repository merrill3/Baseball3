# Do wild pitchers aim nearer the middle? Without catchers' targets: each pitcher's own middle (type, batter's side, count group) against the scatter round it, even games against odd. MLB and ours (state.md 526e).   python3 -I offset.py HE.pkl DIR,DIR
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H, walkspread as W
def parts(D):
    D=D.reset_index(drop=True); D['cg']=np.where(D.c>=9,3,np.where(D.c%3==2,2,np.where(D.c.isin([0,3,6,7]),0,1))); K=['u','g','t','same','cg']
    a=D.groupby(K).agg(n=('x','size'),mx=('x','mean'),mz=('z','mean'),vx=('x','var'),vz=('z','var'),b=('v','mean')).reset_index(); a=a[a.n>=12]; L=a.groupby(['t','same','cg'])[['mx','mz']].transform('mean'); a['far']=np.hypot(a.mx,a.mz-2.5); a['size']=np.sqrt(a.vx+a.vz)
    a['fx']=(a.mx-L.mx)*np.sign(L.mx); a['ball']=a.b
    for v in ('far','size','ball','mz'): a[v+'0']=a[v]-a.groupby(['t','same','cg'])[v].transform(lambda q:np.average(q,weights=a.loc[q.index,'n']))
    q=a.groupby(['u','g']).apply(lambda e:pd.Series({**{v:np.average(e[v],weights=e.n) for v in ('far0','size0','ball0','mz0')},'n':e.n.sum()})).unstack().dropna(); return q
def C(q,a,b): return (np.cov(q[a][0],q[b][1])[0,1]+np.cov(q[a][1],q[b][0])[0,1])/2
if __name__=='__main__':
    with Pool(4) as P: O=W.prep(pd.concat(P.map(H.one,[p for x in sys.argv[2].split(',') for p in sorted(glob.glob(x+'/pitches-*'))])))
    M=W.prep(pd.read_pickle(sys.argv[1])); s=lambda D:pd.cut(D.c%3,[-1,0,1,2],labels=False); rng=np.random.default_rng(1)
    ball=M.assign(b=M.description.isin(['ball','blocked_ball','hit_by_pitch'])*100.).groupby([s(M),'cell']).b.mean()
    for n,D in (('MLB',M),('ours',O)):
        D['v']=ball.reindex(pd.MultiIndex.from_arrays([D.c%3,D.cell])).values; q=parts(D[D.v.notna()]); t=q.n.sum(axis=1)
        for a,b in ((300,800),(800,1500),(1500,99999)):
            e=q[(t>=a)&(t<b)]; f=lambda e:np.array([C(e,'far0','size0')/(max(1e-9,C(e,'far0','far0'))*max(1e-9,C(e,'size0','size0')))**.5]); se=np.std([f(e.iloc[rng.integers(0,len(e),len(e))])[0] for _ in range(100)]); z=lambda v:max(0,C(e,v,v))**.5
            print('%s %d-%s pitches (%d): tie of own middle\'s distance with scatter %.2f +- %.2f | true sd: distance %.3f ft, scatter %.3f ft, height %.3f | balls by place: sd %.2f, tie with distance %.2f, with scatter %.2f'%(n,a,b if b<9e4 else 'up',len(e),f(e)[0],se,z('far0'),z('size0'),z('mz0'),z('ball0'),C(e,'ball0','far0')/z('ball0')/z('far0'),C(e,'ball0','size0')/z('ball0')/z('size0')))
