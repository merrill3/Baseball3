# Flat, middle and steep swingers side by side, whole shapes and not averages: misses by place, launch, exit speed, hits, strikeouts (state.md 500a).  python3 -I steep.py SEASONDIR ..    MLB: r24-rule2/ruler.py's cache, 2024-26. Fifths of hitters by mean attack angle (ours: Swing Path), 300+ swings.
import pandas as pd,numpy as np,glob,sys,json,os; from multiprocessing import Pool
N='batter plate_x plate_z sz_top sz_bot attack_angle launch_angle launch_speed swing whiff inplay bunt'.split(); V={'single':.88,'double':1.25,'triple':1.58,'home_run':2.03,'walk':.69,'hit_by_pitch':.72}
def load(a):
    f,m=a; d=pd.read_csv(f,sep='\t',usecols=N+['pitch_type','events'],low_memory=False)
    for c in N: d[c]=pd.to_numeric(d[c],errors='coerce')
    if not m:   # ours has no attack angle: the hitter's own Swing Path in its place
        P=json.load(open(glob.glob(os.path.dirname(f)+'/players-*.json')[0]))['players']; W={int(k.strip('p')):v['tendencies'].get('swingPath') for k,v in P.items()}; d['attack_angle']=pd.to_numeric(d.batter.map(W),errors='coerce')
    return d.assign(m=m,k=f.split('/')[-2]+f.split('pitches-')[1][:4])
def table(d):
    s=d[(d.swing==1)&(d.bunt!=1)]; g=s.groupby(['k','batter']).agg(n=('swing','size'),aa=('attack_angle','mean')); g=g[(g.n>=300)&g.aa.notna()]; g['q']=pd.qcut(g.aa.rank(method='first'),5,labels=False); d=d.join(g.q,on=['k','batter']); d=d[d.q.notna()]; s=d[(d.swing==1)&(d.bunt!=1)]
    fb=s.pitch_type.isin(['FF','SI','FC']); h=(s.plate_z-s.sz_bot)/(s.sz_top-s.sz_bot); b=np.where(h>2/3,'high',np.where(h>1/3,'middle','low')); o={'attack angle':s.groupby('q').attack_angle.mean()}
    for t,x in (('fast',fb),('slow',~fb)):
        for z in ('high','middle','low'): o[f'misses {t} {z}, %']=100*s[x&(b==z)].groupby('q').whiff.apply(lambda v:(v==1).mean())
    p=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()]; la=p.launch_angle; G=lambda v:100*v.astype(float).groupby(p.q).mean()
    for i,j in ((-91,0),(0,10),(10,25),(25,35),(35,50),(50,91)): o[f'balls at {i} to {j}, %']=G((la>=i)&(la<j))
    o['95+ mph, %']=G(p.launch_speed>=95); o['exit speed']=p.groupby('q').launch_speed.mean(); w=p[la.between(20,40)]; o['exit speed at 20-40']=w.groupby('q').launch_speed.mean()
    e=d[d.events.notna()&(d.events.astype(str)!='')&(d.events!='intent_walk')]; E=lambda x:100*e.events.isin(x).astype(float).groupby(e.q).mean(); o['strikeouts, %']=E(['strikeout','strikeout_double_play']); o['homers, %']=E(['home_run']); o['wOBA points']=1000*e.events.map(V).fillna(0.).groupby(e.q).mean(); return pd.DataFrame(o).T
if __name__=='__main__':
    J=[(f,1) for y in (2024,2025,2026) for f in glob.glob(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz')]+[(f,0) for x in sys.argv[1:] for f in glob.glob(x+'/pitches-*.tsv.gz')]
    with Pool(4) as P: d=pd.concat(P.map(load,J),ignore_index=True)
    M,O=table(d[d.m==1]),table(d[d.m==0]); print('%-24s%28s   %28s   %s'%('','MLB: flat .. steep','ours: flat .. steep','steep less flat: MLB, ours')); [print('%-24s'%r+''.join('%7.1f'%x for x in M.loc[r])+'  |'+''.join('%7.1f'%x for x in O.loc[r])+'  |%7.1f%7.1f'%(M.loc[r].iloc[-1]-M.loc[r].iloc[0],O.loc[r].iloc[-1]-O.loc[r].iloc[0])) for r in M.index]
