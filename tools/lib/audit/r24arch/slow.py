# When a hitter swings slower than usual, and what comes of it, ours beside MLB (state.md 500a).  python3 -I slow.py SEASONDIR ..   MLB: r24-rule2/ruler.py cache, 2024-26
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
N='batter plate_x plate_z sz_top sz_bot bat_speed strikes launch_speed launch_angle swing whiff foul inplay contact bunt attack_angle'.split()
def load(a):
    f,m=a; d=pd.read_csv(f,sep='\t',usecols=N+['pitch_type'],low_memory=False)
    for c in N: d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[(d.swing==1)&(d.bunt!=1)&d.bat_speed.notna()]; return d.assign(m=m,k=f.split('/')[-2]+f.split('pitches-')[1][:4])
if __name__=='__main__':
    J=[(f,1) for y in (2024,2025,2026) for f in glob.glob(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz')]+[(f,0) for x in sys.argv[1:] for f in glob.glob(x+'/pitches-*.tsv.gz')]
    with Pool(4) as P: d=pd.concat(P.map(load,J),ignore_index=True)
    d['b']=d.bat_speed-d.groupby(['k','batter']).bat_speed.transform('median'); n=d.groupby(['k','batter']).b.transform('size'); d=d[n>=200]; h=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot); d['off']=np.maximum(d.plate_x.abs()-.83,np.maximum(-h*2,(h-1)*2)).clip(lower=0); d['g']=np.where(d.pitch_type.isin(['FF','SI','FC']),'fast','slow'); d['two']=d.strikes==2; d['sl']=d.b<-8; d['vs']=d.b<-16
    for m,t in d.groupby('m'):
        print('\nMLB' if m else '\nours',len(t)); print(' own-speed percentiles 1 5 10 25 50 75 90 99:',np.percentile(t.b,[1,5,10,25,50,75,90,99]).round(1),' 8+ under %.2f %%, 16+ under %.2f %%'%(100*t.sl.mean(),100*t.vs.mean()))
        for nm,k in (('off the zone, ft',pd.cut(t.off,[-1,0,.25,.5,1,9])),('two strikes',t.two),('type',t.g)): print('  8+ under by',nm,(100*t.groupby(k,observed=True).sl.mean()).round(1).to_dict(),'  mean',t.groupby(k,observed=True).b.mean().round(1).to_dict())
        q=pd.cut(t.b,[-99,-16,-12,-8,-4,0,4,99]); G=t.groupby(q,observed=True); L=t[t.inplay==1]; Q=pd.cut(L.b,[-99,-16,-12,-8,-4,0,4,99]); print(pd.DataFrame(dict(share=100*G.size()/len(t),miss=100*G.whiff.mean(),foul=100*G.foul.mean(),ev=L.groupby(Q,observed=True).launch_speed.mean(),la=L.groupby(Q,observed=True).launch_angle.mean())).round(1).T.to_string())
        r=t.groupby(['k','batter']).b.agg(lambda v:100*(v<-8).mean()); print('  hitters, share of swings 8+ under: 10th %.1f 50th %.1f 90th %.1f'%tuple(np.percentile(r,[10,50,90])))
