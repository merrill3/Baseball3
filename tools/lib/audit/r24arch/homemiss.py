# Do pitchers miss by less at home? Open Command's targets joined to home or away by game (gemini/home-edge.md).   python3 -I homemiss.py OC.pkl
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
def f(p): d=pd.read_csv(p,sep='\t',usecols=['game_pk','pitcher','inning_topbot','home_team'],low_memory=False); d['ph']=d.inning_topbot.str[0]=='T'; return d.groupby(['game_pk','pitcher']).agg(ph=('ph','first'),home_team=('home_team','first')).reset_index()
if __name__=='__main__':
    with Pool(4) as P: H=pd.concat(P.map(f,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])).drop_duplicates(['game_pk','pitcher'])
    M=pd.read_pickle(sys.argv[1]); M=M.merge(H,on=['game_pk','pitcher']); M['eL']=M.pL-M.fL; M['eX']=M.pX-M.fX; M=M[M.n>=15]
    print('miss ft, along / across, home pitchers | road pitchers | difference in %, same pitcher-year weighted; aim of the glove off its mean (along/across)')
    for t in ('FF','SI','SL','ST','CU','CH','all'):
        q=M if t=='all' else M[M.t==t]; g=q.groupby(['y','pitcher','t','ph'])[['eL','eX','gL','gX']].agg(lambda v:(v**2).mean()); n=q.groupby(['y','pitcher','t','ph']).size().unstack(); w=(1/(1/n[True]+1/n[False])); r=[]
        for c in ('eL','eX','gL','gX'): u=g[c].unstack(); ok=w.notna()&(w>=20); a=np.sqrt((u[True]*w)[ok].sum()/w[ok].sum()); b=np.sqrt((u[False]*w)[ok].sum()/w[ok].sum()); d=np.log(u[True]/u[False])[ok]/2; m=(d*w[ok]).sum()/w[ok].sum(); se=(1/(2*w[ok].sum()))**.5; r.append('%.3f|%.3f %+.2f%% ± %.2f'%(a,b,100*m,100*se))
        print(t,int(ok.sum()),' ; '.join(r))
