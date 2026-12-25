# Hits by class (homers in), runs, homers by launch: seasons named, then MLB 2024 to 2026.  python3 classes3.py SEASONDIR ..   (state.md 496m)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import numpy as np; from multiprocessing import Pool
import checkpoints as c
def f(p):
    d,a=c.load(p if '*' in p else p+'/pitches-*.tsv.gz'); g=d.game_pk.nunique()*2; b=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()]; h=b.ev.isin(c.HIT); la=b.launch_angle; n=[h[(la>=l)&(la<u)].mean() for l,u in ((-91,10),(10,25),(25,50),(50,91))]; w=b.launch_speed
    x=(b.ev=='home_run'); return p[-14:],[round(v,4) for v in n],'runs %.3f k%% %.2f bb%% %.2f'%(a.r.sum()/g,100*a.k.mean(),100*a.bb.mean()),'hr %.3f; by launch 20-25 %.3f 25-35 %.3f 35-50 %.3f; share 95+ %.4f 105+ %.4f'%(x.sum()/g,*[x[(la>=l)&(la<u)].sum()/g for l,u in((20,25),(25,35),(35,50))],(w>=95).mean(),(w>=105).mean())
if __name__=='__main__':
    P=sys.argv[1:]+['/root/b3-audit/cache/pitches-%d-*.tsv.gz'%y for y in(2024,2025,2026)]
    for r in Pool(3).map(f,P,chunksize=1): print(*r)
