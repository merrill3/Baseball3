# A second look at report 499's main claim with other code: are there high-ball and low-ball hitters, do they stay so, and in ours?  python3 -I highlow.py SEASONDIR ..   (MLB: cache v1, 2024 to 2026)
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
def one(p):
    c='game_pk batter p_throws stand balls strikes pitch_type release_speed plate_x plate_z sz_top sz_bot swing whiff bunt'.split(); d=pd.concat([pd.read_csv(f,sep='\t',usecols=c,low_memory=False) for f in sorted(glob.glob(p))]); d=d[(d.swing==1)&(d.bunt!=1)].dropna(subset=['plate_z','sz_top','sz_bot','release_speed'])
    h=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot); d['b']=np.where(h>.667,'hi',np.where(h<.333,'lo','mid')); side=np.where(d.stand=='R',-d.plate_x,d.plate_x)
    k=[d.pitch_type.astype(str),pd.cut(h,[-9,-.3,0,.2,.4,.6,.8,1,1.3,9],labels=False),pd.cut(side,[-9,-1,-.5,0,.5,1,9],labels=False),d.strikes,d.stand==d.p_throws]; e=d.whiff.groupby(k).transform('mean'); d['r']=(100*(d.whiff-e)).astype(float); d['odd']=d.game_pk%2
    n=d.groupby('batter').size(); d=d[d.batter.isin(n[n>=400].index)]; f=lambda x:(lambda t:t.hi-t.lo)(x.groupby(['batter','b']).r.mean().unstack()); a=f(d); o,v=f(d[d.odd==1]),f(d[d.odd==0]); q=pd.concat([o,v],axis=1).dropna(); g=d.groupby('batter').r.mean(); j=pd.concat([a,g],axis=1).dropna()
    return a,np.sqrt(max(0,np.cov(q.values.astype(float).T)[0,1])),q.corr().iloc[0,1],len(a),j.corr().iloc[0,1]
if __name__=='__main__':
    J=[f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz' for y in (2024,2025,2026)]+[x+'/pitches-*.tsv.gz' for x in sys.argv[1:]]
    with Pool(3) as p: Z=p.map(one,J,chunksize=1)
    for j,z in zip(J,Z): print('%-34s high less low, true spread %.1f points, halves r %.2f, hitters %d, with general misses r %.2f'%(j[-34:],*z[1:]))
    for i in (0,1): q=pd.concat([Z[i][0],Z[i+1][0]],axis=1).dropna(); r=q.corr().iloc[0,1]; s=[2*z[2]/(1+z[2]) for z in Z[i:i+2]]; print('a year apart: r %.2f, noise out %.2f (%d hitters)'%(r,r/np.sqrt(s[0]*s[1]),len(q)))
