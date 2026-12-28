# 7b2g1 part 3: misses of 100 swings by pitch kind, played seasons and MLB, with the error over seasons.   python3 -W ignore miss46.py "SEEDS" ARM ..
import pandas as pd,numpy as np,sys,glob; from multiprocessing import Pool; KM=dict(FF=0,FA=0,SI=1,FC=2,SL=3,ST=3,SV=3,CU=4,KC=4,CS=4,CH=5,FS=5,FO=5,SC=5)
def one(a): L=[pd.read_csv(p,sep='\t',usecols=['pitch_type','whiff','foul','inplay','bunt'],low_memory=False) for p in glob.glob(a)]; d=pd.concat(L); d=d[(d.bunt!=1)&((d.whiff==1)|(d.foul==1)|(d.inplay==1))]; k=d.pitch_type.map(KM); g=(d.whiff==1).groupby(k).mean()*100; return np.r_[g.reindex(range(6)).values,100*(d.whiff==1).mean()]
S=sys.argv[1].split(); A=sys.argv[2:]; J=[('/root/w/r2/%s-%s/pitches-*'%(a,s)) for a in A for s in S]+['/root/b3-audit/ruled/pitches-2024-*','/root/b3-audit/ruled/pitches-2025-*']
if __name__=='__main__':
    with Pool(4) as P: R=np.array(P.map(one,J,chunksize=1))
    R_,M=R[:-2].reshape(len(A),len(S),7),R[-2:].mean(0); f=lambda v,k='%6.2f':' '.join(k%x for x in v); print('misses of 100 swings: four-seam sinker cutter slider curve change all\nMLB      ',f(M)); [print('%-9s'%a,f(R_[i].mean(0)),'| less',A[0],f((R_[i]-R_[0]).mean(0),'%+5.2f'),'| error',f((R_[i]-R_[0]).std(0,ddof=1)/len(S)**.5,'%5.2f') if i else '') for i,a in enumerate(A)]
