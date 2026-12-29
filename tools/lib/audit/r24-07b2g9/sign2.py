# 7b2g9 part 2: which way Savant's attack direction counts, on the raw day files alone.   python -I -W ignore sign2.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *; import glob; from multiprocessing import Pool
def one(f):
    try: d=pd.read_csv(f,usecols=['game_date','events','stand','hc_x','hc_y','attack_direction','launch_angle','bat_speed'],low_memory=False,encoding='utf-8-sig')
    except Exception: return None
    return d[d.hc_x.notna()&d.attack_direction.notna()]
if __name__=='__main__':
    with Pool(4) as P: d=pd.concat([x for x in P.map(one,sorted(glob.glob('/root/b3-audit/raw/sc_*.csv')),chunksize=4) if x is not None and len(x)])
    d['yr']=d.game_date.str[:4].astype(int); d=d[d.bat_speed>=50]; d['w']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['pull']=d.w*np.where(d.stand=='R',-1,1); h=d[d.events=='home_run']
    print('raw attack_direction as the file has it; pull = toward third for right-handers, first for left')
    for y in Y:
        for s in 'RL':
            q=h[(h.yr==y)&(h.stand==s)]; p,o=q[q.pull>15],q[q.pull<-15]; a=d[(d.yr==y)&(d.stand==s)&d.pull.between(-45,45)]; print(y,s,'pulled homers %d: negative %.1f of 100, 10 50 90 %s | homers the other way %d: negative %.1f, 10 50 90 %s | all fair balls: r with the pull side %.2f'%(len(p),100*(p.attack_direction<0).mean(),T(p.attack_direction.quantile([.1,.5,.9])),len(o),100*(o.attack_direction<0).mean(),T(o.attack_direction.quantile([.1,.5,.9])),a.attack_direction.corr(a.pull)))
    sw=pd.read_pickle('/root/w/sw.pkl'); f=sw[(sw.r==3)&sw.p.between(-45,45)&(sw.bat_speed>=50)]; print('sw.pkl (627 and 630 read this): ad with the ball\'s pull direction, r %.3f right %.3f left; 630 cuts by ad, "+ pull"; hit3 takes ad + pull'%tuple(f[f.R==R].ad.corr(f[f.R==R].p) for R in (True,False)))
