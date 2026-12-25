# How far a hit goes on after it lands: where it was picked up less where it came down, ours beside MLB's (the owner's question, Dec 25, 2026; state.md 505d).   python3 -I roll.py SEASONDIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='stand events launch_speed launch_angle hc_x hc_y hit_distance_sc inplay bunt'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in W:
        if c not in('stand','events'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[(d.inplay==1)&(d.bunt!=1)&d.events.isin(['single','double','triple'])].dropna(subset=['hc_x','launch_angle','launch_speed']); x=d.hc_x-125.42; y=198.27-d.hc_y; d['far']=np.hypot(x,y)*2.495; d['dir']=np.degrees(np.arctan2(x,y))*np.where(d.stand=='R',-1,1); d['on']=d.far-d.hit_distance_sc; return d
if __name__=='__main__':
    with Pool(4) as p: A=p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:]])
    M,O=pd.concat(A[:3]),pd.concat(A[3:]); f=lambda v:'%6d %6.0f %6.0f %6.0f'%(len(v),*np.percentile(v,[20,50,80])) if len(v)>30 else '%6d      -      -      -'%len(v)
    print('feet on after landing: n, 20th, 50th, 80th   (MLB | ours)')
    for ev in('single','double','triple'):
        for n,lo,hi in(('10-20 deg',10,20),('20-35 deg',20,35)):
            for w,a,b in(('down a line, 30+',30,60),('gaps, 12 to 30',12,30),('middle',0,12)):
                q=[d[(d.events==ev)&d.launch_angle.between(lo,hi)&(d.dir.abs().between(a,b))&(d.hit_distance_sc>150)].on.dropna() for d in(M,O)]; print('%-7s %-10s %-17s %s | %s'%(ev,n,w,f(q[0]),f(q[1])))
    print('\ngrounders through for hits: how far from home they were picked up')
    for lo,hi in((60,85),(85,95),(95,105),(105,125)):
        q=[d[d.launch_angle.between(-20,5)&d.launch_speed.between(lo,hi)&(d.far>150)].far for d in(M,O)]; print('%3d to %3d mph                          %s | %s'%(lo,hi,f(q[0]),f(q[1])))
    print('\nhits on grounders (-20 to 5 deg), by line: share of them, share that are doubles or triples, picked up at (median ft), singles only (20th, 50th, 80th)')
    for w,a,b in (('down a line, 35+',35,60),('25 to 35',25,35),('12 to 25',12,25),('middle',0,12)):
        t=[]
        for d in(M,O):
            g=d[d.launch_angle.between(-20,5)&(d.far>150)&(d.launch_speed>=60)]; q=g[g.dir.abs().between(a,b,inclusive='left')]; s=q[q.events=='single'].far; t+=['%5.1f%% %5.1f%% %5.0f  %4.0f %4.0f %4.0f'%((100*len(q)/len(g),100*(q.events!='single').mean(),q.far.median())+tuple(np.percentile(s,[20,50,80])))]
        print('%-18s %s | %s'%(w,*t))
    print('\ndoubles, where and off what (% of all doubles)')
    for n,lo,hi in(('grounders',-90,10),('liners',10,25),('flies',25,90)):
        for w,a,b in (('line 35+',35,60),('25 to 35',25,35),('12 to 25',12,25),('middle',0,12)): print('%-10s %-9s'%(n,w),*['%5.1f'%(100*(d.launch_angle.between(lo,hi,inclusive='left')&d.dir.abs().between(a,b,inclusive='left'))[d.events=='double'].mean()) for d in(M,O)])
