import pandas as pd,glob,numpy as np
from concurrent.futures import ProcessPoolExecutor as P
C=['pitcher','p_throws','pitch_type','release_pos_x','release_pos_z','release_extension','arm_angle','release_speed','game_type']
def f(p):
    h=pd.read_csv(p,sep='\t',nrows=0).columns; d=pd.read_csv(p,sep='\t',usecols=[c for c in C if c in h]); d['y']=p.split('pitches-')[1][:4]
    for c in C[3:8]: d[c]=pd.to_numeric(d[c],errors='coerce')
    return d.dropna(subset=['arm_angle','release_extension','release_pos_x'])
if __name__=='__main__':
    with P(4) as e: d=pd.concat(e.map(f,glob.glob('/root/b3-audit/cache/pitches-*.tsv.gz')))
    d['side']=np.where(d.p_throws=='R',-d.release_pos_x,d.release_pos_x)
    g=d.groupby(['pitcher','y']).agg(n=('arm_angle','size'),a=('arm_angle','mean'),e=('release_extension','mean'),z=('release_pos_z','mean'),s=('side','mean'),v=('release_speed','max')).reset_index(); g=g[g.n>=300]
    print(len(g),'pitcher-seasons; corr a-e',round(g.a.corr(g.e),2),'e pct',g.e.quantile([.05,.1,.25,.5,.75,.9,.95]).round(2).tolist())
    g.to_csv('/tmp/claude-0/s/436410762147/scratchpad/rel.csv',index=False)
    for k,a,e,z,s in [('high kick',47,6.10,5.88,1.09),('quick',35,5.65,5.60,1.68),('low arm',10,5.80,4.62,2.53),('over the top',58,6.0,6.10,.50),('long low',46,6.7,5.5,1.03),('submarine',-50,5.19,1.85,None)]:
        q=g[(g.a-a).abs()<=4]; 
        if len(q)<5: print(k,'near angle',len(q), g[g.a<-20][['a','e','z','s']].round(2).values.tolist()); continue
        r=q[(q.e-e).abs()<=.3]
        print(k,'n angle',len(q),'e mean/sd',q.e.mean().round(2),q.e.std().round(2),'pctile',round((q.e<e).mean()*100),'| both n',len(r),'z',r.z.mean().round(2),r.z.std().round(2),'pct',round((r.z<z).mean()*100),'s',r.s.mean().round(2),r.s.std().round(2),'pct',round((r.s<s).mean()*100))
        # shoulder height implied
    # model of height
    X=np.c_[np.ones(len(g)),g.a,g.e]; 
    for c in 'zs':
        b,*_=np.linalg.lstsq(X,g[c],rcond=None); print(c,b.round(3),'resid sd',(g[c]-X@b).std().round(2))
