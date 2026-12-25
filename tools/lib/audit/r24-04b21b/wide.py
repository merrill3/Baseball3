# Several arms side by side on the same 114 checkpoints: how many are out, how far, and which came or went (the wide look, state.md 505w).  python3 -I wide.py CHECKPOINTS.py NAME=DIR,DIR,DIR ..
import sys,os,glob,numpy as np; from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[1]))); import checkpoints as C
if __name__=='__main__':
    A=[a.split('=') for a in sys.argv[2:]]; J=[(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz',1) for y in (2024,2025,2026)]; n=[]
    for k,v in A: d=v.split(','); n.append(len(d)); J+=[(x+'/pitches-*.tsv.gz',0) for x in d]
    with Pool(3) as p: Z=p.map(C.one,J,chunksize=1)
    M=[z[0] for z in Z[:3]]; D=[z[1] for z in Z[:3]]; i=3; R={}
    for (k,_),m in zip(A,n): R[k]=C.read(M,D,[z[0] for z in Z[i:i+m]]); i+=m
    print('%-8s %6s %8s %8s %10s %12s'%('arm','out','over 2x','over 4x','typical x','far part'))
    for k in R: x=np.array([abs(v[3]) for v in R[k].values()]); print('%-8s %6d %8d %8d %10.2f %12.1f'%(k,(x>1).sum(),(x>2).sum(),(x>4).sum(),np.median(x),np.maximum(0,x-1).sum()))
    K=list(R); f,l=K[0],K[-1]
    for t,s in (('MENDED since '+f,lambda a,b:a>1.3 and b<=1),('NEW since '+f,lambda a,b:a<=1 and b>1.3),('STILL OUT, over 1.5',lambda a,b:a>1.5 and b>1.5)):
        q=[(k,[R[a][k][3] for a in K],R[l][k]) for k in R[l] if s(abs(R[f][k][3]),abs(R[l][k][3]))]; print(f'\n{t}: {len(q)}'); [print('  %-46s'%k+' '.join('%6.1f'%v for v in x)+'   MLB %.2f ours %.2f'%z[:2]) for k,x,z in sorted(q,key=lambda y:-max(abs(y[1][0]),abs(y[1][-1])))]
