# A hitter's own harder and slower swings: misses against the usual (type, place, strikes) by mph over the own average, by pitch group. powerhalf.py's within() (the architect, 527d) for several arms.   ownspeed.py HE.pkl NAME=DIR,.. ..
import sys; import pandas as pd,numpy as np,glob; from multiprocessing import Pool; import homeedge as H
def prep(M):
    S=M[M.swing.eq(1)&~M.description.astype(str).str.contains('bunt',na=False)].copy(); S['mi']=100.*S.whiff; S['bs']=S.bat_speed.where(S.bat_speed>50); k=[S.pitch_type,S.strikes.clip(upper=2),pd.cut(S.plate_z,[-9,1,1.6,2.2,2.9,3.5,9],labels=False),pd.cut(S.plate_x.abs(),[-1,.4,.83,1.2,9],labels=False)]
    for a,b in (('m','mi'),('b','bs')): S[a]=(S[b]-S.groupby(k)[b].transform('mean')).astype(float)
    return S
def within(n,S):
    S=S[S.b.notna()]; t=S.pitch_type.replace({'KC':'CU'}); 
    for nm,m in (('all',t.notna()),('fast',t.isin(['FF','SI','FC'])),('slow',t.isin(['SL','ST','CU','CH','FS']))):
        T=S[m].copy()
        for v in 'bm': T[v]-=T.groupby(['batter','y'])[v].transform('mean')
        c=T[T.b.between(-8,5)]; g=T.groupby(pd.cut(T.b,[-99,-12,-8,-5,-3,-1,1,3,5,8,99]),observed=False); print('%-6s %-4s'%(n,nm),' '.join('%+.1f (%.0f%%)'%(e.m.mean(),100*len(e)/len(T)) for _,e in g),'| -8 to +5, a mph %+.2f'%(((c.b-c.b.mean())*c.m).sum()/((c.b-c.b.mean())**2).sum()))
if __name__=='__main__':
    print('mph over the own average: under -12, -12:-8, -8:-5, -5:-3, -3:-1, -1:1, 1:3, 3:5, 5:8, over 8; points of misses (share of swings)'); within('MLB',prep(pd.read_pickle(sys.argv[1])))
    for a in sys.argv[2:]:
        n,x=a.split('=')
        with Pool(4) as P: within(n,prep(pd.concat(P.map(H.one,[f for d in x.split(',') for f in sorted(glob.glob(d+'/pitches-*'))]))))
