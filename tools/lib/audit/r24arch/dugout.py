# What the dugout's choices are worth, ours beside MLB's: same or opposite hand, a starter's times through the order, a four-seamer's speed (state.md 501b).  python3 -I dugout.py SEASONDIR ..   MLB: cache v1, 2024-26
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
V={'walk':.69,'hit_by_pitch':.72,'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}; NO={'intent_walk','sac_bunt','truncated_pa','caught_stealing_2b','pickoff_1b','','nan'}
def load(f):
    c=pd.read_csv(f,sep='\t',nrows=0).columns; u=[x for x in 'game_pk inning inning_topbot at_bat_number pitch_number batter pitcher stand p_throws events pitch_type release_speed swing whiff bunt'.split() if x in c]; d=pd.read_csv(f,sep='\t',usecols=u,low_memory=False)
    for x in ('swing','whiff','release_speed'): d[x]=pd.to_numeric(d[x],errors='coerce')
    return d
def read(a):
    n,fs=a; d=pd.concat([load(f) for f in fs],ignore_index=True); s=d[d.swing==1]; o={}
    same=s.stand==s.p_throws; o['misses same less opposite, points']=100*(s.whiff[same]==1).mean()-100*(s.whiff[~same]==1).mean()
    ff=s[s.pitch_type=='FF']; lo,hi=ff[ff.release_speed<92],ff[ff.release_speed>=98]; o['four-seamers 98+ less under 92, misses']=100*((hi.whiff==1).mean()-(lo.whiff==1).mean())
    e=d.events.fillna('').astype(str); p=d[~e.isin(NO)&(e!='')].copy(); p['w']=p.events.map(V).fillna(0.); sm=p.stand==p.p_throws; o['opposite less same hand, wOBA points']=1000*(p.w[~sm].mean()-p.w[sm].mean())
    for h in 'LR': q=p[p.stand==h]; k=q.p_throws!=h; o[f'  {h} hitters']=1000*(q.w[k].mean()-q.w[~k].mean())
    p=p.sort_values(['game_pk','at_bat_number']); first=p.groupby(['game_pk','inning_topbot']).pitcher.transform('first'); q=p[p.pitcher==first].copy(); q['t']=q.groupby(['game_pk','pitcher','batter']).cumcount()+1
    q['pw']=q.groupby('pitcher').w.transform('mean'); q['bw']=q.groupby('batter').w.transform('mean'); r=q.w-q.bw*.6-q.pw*.4; m=[1000*r[q.t==i].mean() for i in (1,2,3)]; o['starter 2nd less 1st time, own quality out']=m[1]-m[0]; o['starter 3rd less 2nd time, own quality out']=m[2]-m[1]; o['starter 3rd time, share of batters %']=100*(q.t==3).mean()
    return n,o
if __name__=='__main__':
    J=[(str(y),glob.glob(f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz')) for y in (2024,2025,2026)]+[(x[-3:],glob.glob(x+'/pitches-*.tsv.gz')) for x in sys.argv[1:]]
    with Pool(4) as P: R=P.map(read,J,1)
    print('%-46s'%''+''.join('%8s'%n for n,_ in R)+'     MLB    ours')
    for k in R[0][1]: v=[o[k] for _,o in R]; print('%-46s'%k+''.join('%8.1f'%x for x in v)+'%8.1f%8.1f'%(np.mean(v[:3]),np.mean(v[3:])))
