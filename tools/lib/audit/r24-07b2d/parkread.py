# Read, not mended: homers and runs by park beside MLB's spread (all its games, both teams, against the average park; runs by the usual worth of each event, so MLB and ours read alike; ± the noise's own spread taken out by odd and even games), and hits on MLB's hard flies by how far they fall from our nearest outfielder (toss.sh's balls, plain parks).   python3 parkread.py NAME=DIR,DIR ..
import sys,glob,os,numpy as np,pandas as pd; from multiprocessing import Pool
W={'single':.47,'double':.77,'triple':1.05,'home_run':1.4,'walk':.33,'hit_by_pitch':.33,'intent_walk':.2}
def one(p): d=pd.read_csv(p,sep='\t',usecols=['game_pk','home_team','inning_topbot','events','inplay'],low_memory=False); d=d[d.events.notna()&(d.events!='')]; d['s']=os.path.dirname(p) if '/rec/' in p else os.path.basename(p)[8:12]; d['r']=d.events.map(W).fillna(-.27); d['h']=(d.events=='home_run')*1.; return d.groupby(['s','game_pk','home_team'])[['r','h']].sum().reset_index()
def go(n,ps):
    with Pool(4) as P: d=pd.concat(P.map(one,ps)).groupby(['s','game_pk','home_team']).sum().reset_index()
    d['r']+=0; d['r']=d.r-d.r.mean()+8.9; d['g']=d.game_pk.rank(method='dense').astype(int)%2; o=[]
    for v in ('h','r'):
        f=lambda q:q.groupby('home_team')[v].mean()/q[v].mean(); a=f(d); b=pd.concat([f(d[d.g==0]),f(d[d.g==1])],axis=1).dropna(); b=b[b.index.isin(a[d.groupby('home_team').size()>60].index)]; a=a[b.index]; o.append((a,100*a.std(),100*np.sqrt(max(0,b.cov().iloc[0,1]))))
    for (a,s,t),v in zip(o,('homers','runs')): print('%-5s %-6s by park, %% of the average game: spread %.1f (noise out %.1f) | most and least:'%(n,v,s,t),' '.join('%s %.0f'%(k,100*x) for k,x in pd.concat([a.sort_values()[-4:][::-1],a.sort_values()[:4]]).items()))
if __name__=='__main__':
    go('MLB',sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*')))
    for a in sys.argv[1:]: n,x=a.split('='); go(n,[p for d in x.split(',') for p in sorted(glob.glob(d+'/pitches-*'))])
    T='/root/w/toss/'
    if os.path.exists(T+'g/o3.f32'):
        b=pd.read_pickle(T+'b.pkl'); b=b[b.home_team.isin(['SD','SEA','LAD','NYM','WSH','STL','ATL','PHI','CIN','MIL','TEX'])]; b['hit']=b.events.isin(['single','double','triple']); b['hr']=b.events=='home_run'; c='i code who t x y lr lt ld wt wh fence hr caught lfx lfy cfx cfy rfx rfy'.split(); Z=[0,20,40,60,80,100,120,300]
        for n in ('f','g'):
            t=pd.DataFrame(np.concatenate([np.fromfile(T+n+'/o%d.f32'%k,'<f4').reshape(-1,20) for k in range(4)]),columns=c); t=t[t.code>0]; t['i']=t.i.astype(int); a=np.radians(t.ld); x,y=t.lr*np.sin(a),t.lr*np.cos(a); t['d']=np.min([np.hypot(x-t[k+'x'],y-t[k+'y']) for k in ('lf','cf','rf')],0); t=t[t.i.isin(b.index)]
            near=pd.cut(t.groupby('i').d.mean(),Z,labels=False); m=b.loc[near.index]; r=lambda h,k,q:' '.join('%5.1f'%(100*v) for v in h[k].groupby(q[k]).mean()); o=t[t.hr==0]; oh=o.code.between(8,10)*1.; q=o.i.map(near)
            if n=='f': print('hits of 100 hard flies that stay in, by feet from our nearest outfielder (0 20 40 60 80 100 120): MLB',r(m.hit*1.,~m.hr,near),'| balls',near[~m.hr].value_counts().sort_index().tolist())
            print('   ',n,r(oh,oh==oh,q))
