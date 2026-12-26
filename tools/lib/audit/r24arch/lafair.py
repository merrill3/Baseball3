# Fair and foul by launch, for 100 swings: the missing extremes are balls ours sends foul (state.md 520k).   python3 -I lafair.py DIR..   (seasons with angles on every foul: 4b24 on)
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=['launch_speed','launch_angle','inplay','foul','bunt','swing','hc_x','hc_y','spray','stand','pitch_type'] if 'ruled' not in p else ['launch_speed','launch_angle','inplay','foul','bunt','swing','hc_x','hc_y','stand','pitch_type'],low_memory=False)
    for c in d.columns:
        if c not in('stand','pitch_type'): d[c]=pd.to_numeric(d[c],errors='coerce')
    return d[(d.swing==1)&(d.bunt!=1)]
if __name__=='__main__':
    with Pool(4) as P: M=pd.concat(P.map(one,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])).reset_index(drop=True); O=pd.concat(P.map(one,[p for x in sys.argv[1:] for p in glob.glob(x+'/pitches-*')])).reset_index(drop=True)
    O['launch_angle']=np.floor(O.launch_angle+.5); E=np.array([-91,-60,-50,-40,-30,-20,-10,0,10,20,30,40,50,60,70,80,91])-.5; f=lambda v,k=2:' '.join('%5.*f'%(k,x) for x in v); print('from',(E+.5).astype(int).tolist())
    for n,D in (('MLB ',M),('ours',O)):
        N=len(D)/100; a,b=D[D.inplay==1],D[D.foul==1]; h=lambda v:np.histogram(v.launch_angle.dropna(),E)[0]/N; x,y=h(a),h(b); print(n,'fair for 100 swings',f(x),'| all %.1f'%x.sum()); print(n,'foul               ',f(y),'| all %.1f, no angle %.1f'%(len(b)/N,b.launch_angle.isna().sum()/N)); print(n,'fair share         ',f(x/(x+y)))
        for m,q in (('fair',a),('foul',b)): k=pd.cut(q.launch_angle,E); print(n,m,'median mph        ',f(q.groupby(k,observed=False).launch_speed.median(),1))
        for lo,hi in ((0,60),(60,75),(75,130)): u=D[D.launch_speed.between(lo,hi,inclusive='left')]; c=lambda v:np.histogram(v.launch_angle.dropna(),E)[0]; s=c(u); print(n,'fair share at %3d-%3d'%(lo,hi),f(c(u[u.inplay==1])/np.maximum(s,1)),'n',(s/N).round(2).tolist())
