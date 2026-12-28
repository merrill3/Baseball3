# 7b2r5: did part A move double plays? Grounders under two out with a runner on first: how many a team-game, double plays of 100, arm by arm, with binomial errors.   python3 -W ignore dp75.py DIR ARM ..
import pandas as pd,numpy as np,glob,sys
for a in sys.argv[2:]:
    o=[]
    for s in (104,105,106,107):
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','launch_angle','on_1b','on_2b','on_3b','outs_when_up'],low_memory=False) for f in glob.glob('%s/%s-%d/*.gz'%(sys.argv[1],a,s))]); n=2*d.game_pk.nunique(); d=d[(d.launch_angle<10)&d.events.notna()&d.on_1b.notna()&(d.outs_when_up<2)]; y=d.events.isin(['double_play','grounded_into_double_play']); o.append((n,len(d),y.sum(),*[y[m].mean()*100 for m in (d.on_2b.isna()&d.on_3b.isna(),d.on_2b.notna()&d.on_3b.isna(),d.on_3b.notna())],*[m.sum()/n for m in (d.on_2b.isna()&d.on_3b.isna(),d.on_2b.notna()&d.on_3b.isna(),d.on_3b.notna())]))
    o=np.array(o,float); N,G,Y=o[:,:3].sum(0); p=Y/G; print('%-4s grounders a team-game %.4f (%.4f) | double plays of 100 %.2f (%.2f) | a team-game %.4f (%.4f) | by season %s | of 100 with first only, first and second, a runner on third %s | how many of each %s'%(a,G/N,G**.5/N,100*p,100*(p*(1-p)/G)**.5,Y/N,Y**.5/N,' '.join('%.3f'%(r[2]/r[0]) for r in o),o[:,3:6].mean(0).round(1),o[:,6:].mean(0).round(3)))
