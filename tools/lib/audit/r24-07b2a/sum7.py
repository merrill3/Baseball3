# 7b2a: a season's line: runs, homers, strikeouts, walks, fouls a ball touched, hits per 100 at each low launch (at the same exit speeds as ours: lowdir.py's way), hits by kind.   python3 sum7.py NAME=DIR,DIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
C='game_pk inning_topbot at_bat_number events description launch_speed launch_angle bat_score post_bat_score swing whiff foul inplay bunt stand hc_x hc_y spray'.split(); L=[-25,-15,-10,-6,-3,0,2,4,6,8,10,13,20,30,45]; HIT=['single','double','triple','home_run']; B=[-25,-10,-3,0,2,4,6,8,13]
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False); d['events']=d.events.fillna('').astype(str)
    for c in ('launch_speed','launch_angle','inplay','foul','bunt','bat_score','post_bat_score','spray') : d[c]=pd.to_numeric(d[c],errors='coerce') if c in d else np.nan
    return d
def go(a):
    n,x=a.split('='); 
    with Pool(4) as P: d=pd.concat(P.map(one,[p for v in x.split(',') for p in sorted(glob.glob(v+'/pitches-*'))]),keys=range(len([p for v in x.split(",") for p in glob.glob(v+"/pitches-*")])));
    d['src']=0; return n,d
def rate(d,W=None):
    b=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()].copy(); la=b.launch_angle+(np.random.default_rng(1).uniform(-.5,.5,len(b)) if (b.launch_angle%1==0).all() else 0); b['l']=pd.cut(la,B,labels=False); b['e']=pd.cut(b.launch_speed,[0,80,88,95,102,130],labels=False); b['h']=100.*b.events.isin(HIT); w=b.groupby(['l','e']).size(); w=w/w.groupby(level=0).transform('sum'); W=w if W is None else W; h=b.groupby(['l','e']).h.mean(); return (h*W).groupby(level=0).sum(),W,b
if __name__=='__main__':
    R=[go(a) for a in sys.argv[1:]]; W=rate(R[-1][1])[1]; print('hits per 100 at launch from      '+' '.join('%6d'%x for x in B[:-1]))
    for n,d in R:
        h,_,b=rate(d,W); print('%-12s at the last arm\'s speeds  '%n+' '.join('%6.1f'%x for x in h),'| to',B[-1])
    NS={a.split('=')[0]:len(a.split('=')[1].split(',')) for a in sys.argv[1:]}
    for n,d in R:
        pa=d[~d.events.isin(['','truncated_pa','intent_walk'])&~d.events.str.contains('caught_steal|pickoff|stolen|wild|other_out')]; e=pa.events; games=d.groupby([d.index.get_level_values(0),'game_pk']).ngroups if 0 else d.game_pk.nunique()*(1 if 'MLB' in n else NS[n]); tg=2*games; r=(d.post_bat_score-d.bat_score).clip(0).sum()/tg; b=d[(d.inplay==1)&(d.bunt!=1)]; f=d[(d.foul==1)&(d.bunt!=1)]; k=lambda m:100*b.events[m].isin(HIT[:3]).sum()/(m&(b.events!='home_run')).sum(); la=b.launch_angle
        print('%-8s runs %.3f homers %.3f K %.2f BB %.2f | fouls a ball touched %.2f | BABIP %.1f: ground %.1f line %.1f fly %.1f pop %.1f | doubles %.2f triples %.3f, double plays %.3f, errors %.3f, a team-game'%(n,r,e.eq('home_run').sum()/tg,100*e.str.startswith('strikeout').mean(),100*e.eq('walk').mean(),100*len(f)/(len(f)+len(b)),k(la>-99),k(la<10),k(la.between(10,24.99)),k(la.between(25,49.99)),k(la>=50),e.eq('double').sum()/tg,e.eq('triple').sum()/tg,e.str.contains('double_play').sum()/tg,e.eq('field_error').sum()/tg))
