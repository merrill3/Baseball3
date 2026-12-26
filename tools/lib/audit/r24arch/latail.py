# Whose balls are the missing extremes: share of all fair balls by exit speed and launch; MLB's miss distance beside them (state.md 520k).   python3 -I latail.py DIR..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=['launch_speed','launch_angle','inplay','bunt','miss_distance','attack_angle','bat_speed','vaa'],low_memory=False).apply(pd.to_numeric,errors='coerce'); return d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()&d.launch_speed.notna()]
if __name__=='__main__':
    with Pool(4) as P: M=pd.concat(P.map(one,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])); O=pd.concat(P.map(one,[p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')]))
    M=M.reset_index(drop=True); O=O.reset_index(drop=True); O["launch_angle"]=np.floor(O.launch_angle+.5); L=[-91,-40.5,-20.5,-.5,19.5,39.5,59.5,91]; V=[0,60,75,85,95,105,130]
    for n,D in (('MLB',M),('ours',O)): t=pd.crosstab(pd.cut(D.launch_speed,V,right=False),pd.cut(D.launch_angle,L))/len(D)*100; t.columns=[str(c) for c in t.columns]; t["all"]=t.sum(axis=1); print(n,'% of all fair balls\n',t.round(2).to_string())
    a=M[M.miss_distance.notna()]; print('MLB fair balls: miss distance filled %.2f'%M.miss_distance.notna().mean(),a.miss_distance.quantile([.05,.25,.5,.75,.95]).round(2).tolist()); a=a.assign(k=pd.cut(a.launch_angle,[-91,-60,-40,-20,0,20,40,60,91])); print(a.groupby('k',observed=True).agg(n=('vaa','size'),miss=('miss_distance','median'),sd=('miss_distance','std'),aa=('attack_angle','median'),aasd=('attack_angle','std'),bat=('bat_speed','median'),ev=('launch_speed','median')).round(2).to_string())
