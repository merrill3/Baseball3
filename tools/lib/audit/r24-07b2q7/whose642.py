# 7b2q7 part 1, second question: is the spread between MLB's runners the club's, does it last, is it good baserunning?   python3 -I -W ignore whose642.py > out/whose.txt      (after runners642.py; /root/w/br2/xb.csv: Savant's baserunning run value page, split by season, every runner)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib642 import *; from mlb641 import leads
def irls(y,X):
    b=np.zeros(X.shape[1])
    for _ in range(40): p=1/(1+np.exp(-np.clip(X@b,-20,20))); W=p*(1-p)+1e-9; b=b+np.linalg.solve(X.T@(X*W[:,None])+1e-8*np.eye(X.shape[1]),X.T@(y-p))
    p=1/(1+np.exp(-X@b)); return b,np.linalg.inv(X.T@(X*(p*(1-p))[:,None])+1e-8*np.eye(X.shape[1])),p,-2*np.sum(y*np.log(p)+(1-y)*np.log(1-p))
q=plays(); q=q[q.v.notna()&habit(q).between(1e-9,1-1e-9)].copy(); G=pd.read_csv('/root/w/bip/'+sorted(os.listdir('/root/w/bip'))[0],nrows=2,encoding='utf-8-sig'); away=pd.concat([pd.read_csv('/root/w/bip/'+f,usecols=['game_pk','at_bat_number','away_team'],encoding='utf-8-sig',low_memory=False) for f in os.listdir('/root/w/bip')]).drop_duplicates(['game_pk','at_bat_number']); q=q.merge(away,on=['game_pk','at_bat_number'],how='left'); q['club']=np.where(q.inning_topbot=='Top',q.away_team,q.home_team)
X=(q.cell.values[:,None]==np.unique(q.cell))*1.; Z=np.c_[X,q.v-27]; q['e']=q.go-irls(q.go.values,Z)[2]; A=dict(w=q.who2.values,y=q.y.values,c=q.club.values,g=q.game_pk.values,s=q.side.values,e=q.e.values)
def pr(M,same,n=1000,clus='w'):
    """mean product over pairs i<j with same(i,j); error by drawing clusters again"""
    e=M['e']; k=np.unique(M[clus],return_inverse=True)[1]; I,J=np.triu_indices(len(e),1); m=same(I,J); I,J=I[m],J[m]; x=e[I]*e[J]; r=np.random.default_rng(3); num=np.bincount(k[I],x,k.max()+1); den=np.bincount(k[I],minlength=k.max()+1).astype(float); d=r.integers(0,len(num),(n,len(num))); return x.mean(),(num[d].sum(1)/den[d].sum(1)).std(),len(x)
def sh(n,z): print('  %-62s sd %5.1f of 100 | variance %+.5f (%.5f) | pairs %d'%(n,sd(z[0]),*z))
for nm,m in (('ALL',np.ones(len(q),bool)),('IN FRONT',A['s']=='front')):
    M={k:v[m] for k,v in A.items()}; w,y,c,g=M['w'],M['y'],M['c'],M['g']; print(nm)
    sh('one runner, any two of his plays',pr(M,lambda i,j:w[i]==w[j])); sh('... same season, different games',pr(M,lambda i,j:(w[i]==w[j])&(y[i]==y[j])&(g[i]!=g[j]))); sh('... different seasons',pr(M,lambda i,j:(w[i]==w[j])&(y[i]!=y[j]))); sh('... same game',pr(M,lambda i,j:(w[i]==w[j])&(g[i]==g[j])))
    M['cy']=np.array(['%s%d'%z for z in zip(c,y)]); sh('two runners of one club, one season',pr(M,lambda i,j:(w[i]!=w[j])&(M['cy'][i]==M['cy'][j])&(g[i]!=g[j]),clus='cy')); sh('... one club, different seasons',pr(M,lambda i,j:(w[i]!=w[j])&(c[i]==c[j])&(y[i]!=y[j]),clus='c'))
B=pd.read_csv('/root/w/br2/xb.csv',encoding='utf-8-sig'); B=B.rename(columns={'player_id':'who2','start_year':'y'}).groupby(['who2','y'])[['runner_runs_XB','N_runner_moved_XB','runner_runs_XB_swipe','runner_runs_XB_snipe','runner_runs_XB_freeze']].sum(); print('\nGOOD BASERUNNING: Savant\'s runs from extra bases a chance; runner-seasons',len(B),'chances, middle',B.N_runner_moved_XB.median())
q=q.join(B,on=['who2','y']); print('  plays with a figure',int(q.runner_runs_XB.notna().sum()),'of',len(q)); L=leads()[0]; q['lead2']=L.reindex(pd.MultiIndex.from_arrays([q.on_2b,q.y])).values
k0=B.N_runner_moved_XB; # shrunk toward the middle: a season's rate by its chances over chances + K, K from the seasons' own agreement
r=(B.runner_runs_XB/k0).where(k0>=10); a=r.unstack(); pa=pd.concat([a[[y,z]].dropna().set_axis(['a','b'],axis=1) for y,z in ((2024,2025),(2025,2026))]); rho=pa.corr().iloc[0,1]; n=k0[k0>=10].median(); K=n*(1-rho)/rho; print('  season to season it agrees %.2f at %d chances: shrunk by n/(n+%.0f)'%(rho,n,K))
q['xb']=(q.runner_runs_XB/(q.N_runner_moved_XB+K)); 
for nm,w in (('all',q),('in front',q[q.side=='front']),('behind',q[q.side=='behind']))+tuple((str(y)+', in front',q[(q.y==y)&(q.side=='front')]) for y in (2024,2025,2026)):
    for c,t in (('xb','extra-base runs'),('lead2','lead off second')):
        k=w[w[c].notna()]; k=k[k.groupby('cell').go.transform('mean').between(1e-9,1-1e-9)]; X=(k.cell.values[:,None]==np.unique(k.cell))*1.; v=(k.v-27).values; u=k[c].values; u=u-np.polyval(np.polyfit(v,u,1),v); u=u/u.std(); b,C,p,_=irls(k.go.values,np.c_[X,v,u]); me=100*np.mean(p*(1-p)); print('  %-16s %-16s one sd (speed out): %+.3f (%.3f) log-odds = %+.1f (%.1f) of 100 | speed beside it %+.3f a ft/s'%(nm,t,b[-1],C[-1,-1]**.5,b[-1]*me,C[-1,-1]**.5*me,b[-2]))
k=q[q.xb.notna()&(q.side=='front')]; X=(k.cell.values[:,None]==np.unique(k.cell))*1.; v=(k.v-27).values; u=k.xb.values; out=[pairs(k,k.go-irls(k.go.values,x)[2])[0] for x in (X,np.c_[X,v],np.c_[X,v,u])]; print('  between runners in front, sd: %.1f; his speed out %.1f; his baserunning out too %.1f'%tuple(sd(x) for x in out))
# is it better judgment? of those who go in front, put out (any way), goers against holders
g=q[q.side=='front']; h=g.groupby('who2').e.agg(['sum','size']); h=h[h['size']>=6]; t=(h['sum']/(h['size']+8)); f=g.who2.map(t); 
for n,m in (('runners who go more (upper third)',f>=t.quantile(2/3)),('runners who go less (lower third)',f<=t.quantile(1/3))): z=g[m]; print('  %-36s plays %4d goes %.0f, put out of 100 who go %.1f, of 100 plays %.1f'%(n,len(z),100*z.go.mean(),100*(z.r2=='out').sum()/z.go.sum(),100*(z.r2=='out').mean()))
