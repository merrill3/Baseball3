# 7b2f4 (560): hits of 100 balls in play that weren't homers, by launch, in seasons, MLB 2024-25 beside (Montreal out); and MLB's own balls through our outfield (toss.sh): caught of 100 by launch, with BALL.miss's drops named apart.   python3 -W ignore caught.py "SEEDS" ARM ..
import sys,glob,os,numpy as np,pandas as pd; from multiprocessing import Pool
E=[-91,0,10,14,20,28,34,40,50,91]; C='home_team inplay bunt events launch_angle'.split()
def one(j):
    a,s=j; P=glob.glob('/root/b3-audit/ruled/pitches-%s-*'%s) if a=='MLB' else glob.glob('/root/w/r8/%s-%s/pitches-*'%(a,s)); d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False) for p in P]); d=d[(d.home_team!='MTL')&(d.inplay==1)&(d.bunt!=1)&(d.events!='home_run')&d.launch_angle.notna()]; h=d.events.isin(['single','double','triple']); e=d.events.eq('field_error'); k=pd.cut(d.launch_angle,E,labels=False,right=False); return a,np.array([[ (k==i).sum(),h[k==i].sum(),e[k==i].sum()] for i in range(9)]+[[len(d),h.sum(),e.sum()]])
if __name__=='__main__':
    S=sys.argv[1].split(); A=sys.argv[2:]; R={}
    with Pool(4) as p:
        for a,m in p.map(one,[('MLB',y) for y in (2024,2025)]+[(a,s) for a in A for s in S]): R[a]=R.get(a,0)+m
    print('hits of 100 balls in play but homers, by launch from '+' '.join('%5d'%x for x in E[:-1])+'   all | errors of 1,000, 28 up')
    for a,m in R.items(): print('  %-6s '%a+' '*41+' '.join('%5.1f'%(100*x[1]/x[0]) for x in m)+' | %.1f'%(1000*m[5:9,2].sum()/m[5:9,0].sum()))
    if os.path.exists('/root/w/t/hf-%s.0'%A[0]):
        import re
        print("MLB's balls through our outfield, caught of 100 (28 up: balls that stayed in), by launch 14 17 20 24 28 34 40 to 50")
        q=pd.read_pickle('/root/w/hf.pkl'); u=pd.read_pickle('/root/w/hh.pkl'); B=[14,17,20,24,28,34,40,51]
        for a in A:
            o=np.concatenate([np.fromfile('/root/w/t/hf-%s.%d'%(a,i),'f4').reshape(-1,32) for i in range(4)]); o=o[o[:,1]>0]; x=np.fromfile('/root/w/t/ih-%s.f32'%a,'f4').reshape(-1,32); x=x[x[:,1]>0]; v=pd.concat([pd.DataFrame(dict(la=f.la.values[z[:,0].astype(int)],m=(f.h.values[z[:,0].astype(int)]==0),y=f.y.values[z[:,0].astype(int)],pc=z[:,27])) for f,z in ((u,x),(q,o))]); v=v[v.y<2026]; g=v.groupby(pd.cut(v.la,B,right=False)); 
            if a==A[0]: print('  MLB    '+' '.join('%5.1f'%(100*t) for t in g.m.mean()))
            print('  %-6s '%a+' '.join('%5.1f'%(100*t) for t in g.pc.mean()))
