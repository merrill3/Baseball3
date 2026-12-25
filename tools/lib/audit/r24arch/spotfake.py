# Spot the fake: can a classifier tell our player-seasons from MLB's once every average, spread and shape is taken out? What gives us away is a missing or extra tie between traits (state.md 496d).
# SKL=folder with scikit-learn python3 -I spotfake.py SEASONDIR ..   (seasons from node tools/audit.js engine-cache); MLB: cache v1 in ~/b3-audit/cache
import sys,os; sys.path.append(os.environ['SKL'])
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
num='game_pk batter pitcher release_speed plate_x plate_z sz_top sz_bot launch_speed launch_angle bat_speed swing whiff contact foul inplay bunt strikes balls'.split(); FB=['FF','SI','FC']; SL=['SL','ST','CU','KC','SV','CH','FS','FO','CS']
def feats(d,who):
    ev=d.events.fillna('').astype(str); pa=ev.ne('')&~ev.isin(['truncated_pa','caught_stealing_2b','pickoff_1b','pickoff_2b']); ip=d.inplay==1; sw=d.swing==1; w=100.*(d.whiff==1); h=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot); zn=(d.plate_x.abs()<=.83)&h.between(-.07,1.07); fb=d.pitch_type.isin(FB); sl=d.pitch_type.isin(SL); la=d.launch_angle.where(ip); e=d.launch_speed.where(ip); hit=ev.isin(['single','double','triple','home_run']); hr=ev.eq('home_run'); bs=d.bat_speed.where(sw&(d.bat_speed>=50)); f=lambda x,k:(x*1.).where(k)
    t=pd.DataFrame({'id':d[who],'pa':pa*1.,'misses':f(w,sw),'misses, high fastballs':f(w,sw&fb&(h>.66)),'misses, low slow pitches':f(w,sw&sl&(h<.33)),'misses, middle':f(w,sw&h.between(.33,.66)),'misses, two strikes':f(w,sw&(d.strikes==2)),'chases':f(sw,~zn),'swings at strikes':f(sw,zn),'fouls':f(d.foul==1,sw&(d.whiff!=1)),'launch':la,'grounders':f(la<10,la.notna()),'pop-ups':f(la>=50,la.notna()),'exit speed':e,'exit speed, air':e.where(la.between(10,50)),'exit speed, ground':e.where(la<10),'strikeouts':f(ev.str.startswith('strikeout'),pa),'walks':f(ev.eq('walk'),pa),'homers a fly':f(hr,la.between(20,45)),'hits on grounders':f(hit,la<10),'hits on liners':f(hit,la.between(10,25)),'hits on flies in the park':f(hit,la.between(25,50)&~hr),'doubles, triples':f(ev.isin(['double','triple']),ip)})
    if who=='batter': t['bat speed']=bs; t['squared up']=f(d.launch_speed/(1.23*bs+.2116*d.release_speed)>=.8,ip&bs.notna()&e.notna())
    else: t['fastball speed']=d.release_speed.where(fb); t['strikes thrown']=f(zn,zn.notna()); t['fastball share']=f(fb,d.pitch_type.notna())
    g=t.groupby('id'); a=g.mean(); a['launch spread']=g['launch'].std(); a['pa']=g.pa.sum(); return a[a.pa>=350].dropna()
def load(a):
    p,n,src=a; use=num+['pitch_type','events']; d=pd.concat([pd.read_csv(f,sep='\t',usecols=use,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in num: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[d.bunt!=1]; return {w:feats(d,w).assign(season=n,src=src) for w in ('batter','pitcher')}
if __name__=='__main__':
    from sklearn.ensemble import HistGradientBoostingClassifier as G; from sklearn.linear_model import LogisticRegression; from sklearn.model_selection import train_test_split; from sklearn.metrics import roc_auc_score; from scipy.stats import norm
    C=os.path.expanduser('/root/b3-audit/cache'); jobs=[(f'{C}/pitches-{y}-*.tsv.gz',str(y),0) for y in (2024,2025,2026)]+[(x+'/pitches-*.tsv.gz',os.path.basename(x.rstrip('/')),1) for x in sys.argv[1:]]
    with Pool(3) as p: R=p.map(load,jobs)
    for w in ('batter','pitcher'):
        T=pd.concat([r[w] for r in R]).reset_index(); F=[c for c in T.columns if c not in ('id','pa','season','src')]
        Z=T.groupby('season')[F].transform(lambda x:norm.ppf((x.rank()-.5)/len(x))); y=T.src.values # ranks within a season: averages, spreads and shapes gone
        def auc(T,y,k=6): # players split in halves first, ranks taken inside each half, so no average leaks from one half to the other
            o=[]
            for r in range(k):
                ids=T.season.where(T.src==1,'mlb')+'_'+T.id.astype(int).astype(str); u=ids.unique(); g=dict(zip(u,np.random.default_rng(r).integers(0,2,len(u)))); h=ids.map(g).values; X=T.groupby([T.season,h])[F].transform(lambda x:norm.ppf((x.rank()-.5)/len(x))).values
                for a in (0,1): c=G(max_iter=150,learning_rate=.06,max_leaf_nodes=8,l2_regularization=5,random_state=r).fit(X[h==a],y[h==a]); o.append(roc_auc_score(y[h!=a],c.predict_proba(X[h!=a])[:,1]))
            return np.mean(o)
        m=T.src.values==0; print('\n%s: MLB %d, ours %d. Telling ours from MLB on ties alone: %.3f (0.5: cannot). MLB 2024 from 2026: %.3f'%(w,m.sum(),(~m).sum(),auc(T,y),auc(T[T.season.isin(['2024','2026'])].reset_index(drop=True),(T.season[T.season.isin(['2024','2026'])]=='2026').values)))
        A,B=Z[m].corr(),Z[~m].corr(); n1,n2=m.sum(),(~m).sum(); L=[]
        for i,a in enumerate(F):
            for b in F[i+1:]: L.append((abs(np.arctanh(A.loc[a,b])-np.arctanh(B.loc[a,b])),a,b,A.loc[a,b],B.loc[a,b]))
        L.sort(reverse=True); se=np.sqrt(1/n1+1/n2); print('pairs',len(L),'past 5 errors',sum(l[0]>5*se for l in L)); [print('  %-26s x %-26s MLB %+.2f  ours %+.2f'%(l[1],l[2],l[3],l[4])) for l in L[:26]]
