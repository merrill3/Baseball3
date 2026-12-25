# Fly balls (25 to 50 degrees): is the gap to MLB in which balls are hit, or in what becomes of the same ball? (state.md 496p)   python3 -I flies.py SEASONDIR ..
import sys
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
def f(p):
    d=pd.concat([pd.read_csv(x,sep='\t',usecols=['events','launch_angle','launch_speed','inplay','bunt','hit_distance_sc'],low_memory=False) for x in glob.glob(p)]); b=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.between(25,50,inclusive='left')&d.launch_speed.notna()].copy()
    b['h']=b.events.isin(['single','double','triple','home_run']); b['hr']=b.events=='home_run'; b['s']=pd.cut(b.launch_speed,[0,60,65,70,75,80,85,90,95,100,105,130],labels=False); b['a']=pd.cut(b.launch_angle,[24.9,30,35,40,45,50],labels=False,right=False); return b[['h','hr','s','a','launch_speed','launch_angle','hit_distance_sc']]
if __name__=='__main__':
    Z=Pool(3).map(f,[f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz' for y in (2024,2025,2026)]+[x+'/pitches-*.tsv.gz' for x in sys.argv[1:]],chunksize=1); M,O=pd.concat(Z[:3]),pd.concat(Z[3:])
    m,o=[x.groupby(['s','a']).agg(n=('h','size'),h=('h','mean'),hr=('hr','mean')) for x in (M,O)]; m['w']=m.n/len(M); o['w']=o.n/len(O); j=m.join(o,lsuffix='m',rsuffix='o',how='outer').fillna(0)
    print('all flies: MLB %.4f ours %.4f'%(M.h.mean(),O.h.mean())); print('from which balls %.4f, from what happens to the same ball %.4f (homers %.4f, others %.4f)'%(((j.wo-j.wm)*(j.hm+j.ho)/2).sum(),((j.ho-j.hm)*(j.wm+j.wo)/2).sum(),((j.hro-j.hrm)*(j.wm+j.wo)/2).sum(),((j.ho-j.hro-j.hm+j.hrm)*(j.wm+j.wo)/2).sum()))
    e=['<60','60','65','70','75','80','85','90','95','100','105+']
    g=lambda x:x.groupby('s').agg(share=('h',lambda v:100*len(v)/len(x)),hit=('h',lambda v:100*v.mean()),hr=('hr',lambda v:100*v.mean()),dist=('hit_distance_sc','mean')); a,b=g(M),g(O)
    print('mph   share MLB/ours   hits%        homers%      distance')
    for i in a.index: print('%-5s %5.1f %5.1f   %5.1f %5.1f   %5.1f %5.1f   %4.0f %4.0f'%(e[int(i)],a.share[i],b.share[i],a.hit[i],b.hit[i],a.hr[i],b.hr[i],a.dist[i],b.dist[i] if b.dist[i]==b.dist[i] else 0))
