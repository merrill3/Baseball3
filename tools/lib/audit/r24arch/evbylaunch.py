# Exit speed by launch, whole spread, and where grounders go, ours beside MLB's (state.md 511a).   python3 -I evbylaunch.py NAME=DIR,DIR ..
import numpy as np,sys,os; from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import whole as W
def one(p): d=W.load(p); d=d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.notna()&d.launch_angle.notna()]; return d.launch_speed.values,d.launch_angle.values,d.pull.values
if __name__=='__main__':
    A=[a.split('=') for a in sys.argv[1:]]; P=[f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz' for y in(2024,2025,2026)]; n=[3]
    for _,v in A: v=v.split(','); n.append(len(v)); P+=[x+'/pitches-*.tsv.gz' for x in v]
    with Pool(3) as p: Z=p.map(one,P,chunksize=1)
    i=0; D={}
    for k,m in zip(['MLB']+[a[0] for a in A],n): D[k]=[np.concatenate([z[j] for z in Z[i:i+m]]) for j in range(3)]; i+=m
    print('exit speed at the 5 25 50 75 95th by launch, and the share of balls there')
    for a,b in((-91,-50),(-50,-30),(-30,-15),(-15,0),(0,10),(10,20),(20,30),(30,40),(40,50),(50,60),(60,70),(70,91)):
        print('%4d to %3d '%(a,b)+' | '.join('%s '%k+' '.join('%3.0f'%x for x in np.percentile(e[(l>=a)&(l<b)],(5,25,50,75,95)))+' %4.1f%%'%(100*((l>=a)&(l<b)).mean()) for k,(e,l,u) in D.items()))
    for t,lo,hi in(('all grounders',0,130),('under 80 mph',0,80),('80 to 95',80,95),('95 up',95,130)):
        print('grounders by 8 degrees, other line to pull line,',t)
        for k,(e,l,u) in D.items(): q=u[(l<10)&(e>=lo)&(e<hi)&np.isfinite(u)]; print('  %-6s'%k,' '.join('%5.1f'%(100*x/len(q)) for x in W.h1(q,W.PU)),' median %.1f, 10th %.1f, 90th %.1f'%tuple(np.percentile(q,(50,10,90))))
