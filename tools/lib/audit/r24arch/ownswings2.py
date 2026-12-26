import sys,glob,pandas as pd,numpy as np; sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24arch'); import powerhalf as P,homeedge as H
from multiprocessing import Pool
def go(n,M):
    S=P.prep(M); S=S[S.b.notna()&S.attack_direction.notna()]; S['d']=S.attack_direction.astype(float)
    for g,q in (('fast',['FF','SI','FC']),('slow',['SL','ST','CU','KC','CH','FS','SV'])):
        T=S[S.pitch_type.isin(q)].copy()
        for v in ('b','m','d'): T[v]-=T.groupby(['batter','y'])[v].transform('mean')
        e=T.groupby(pd.cut(T.b,[-99,-8,-5,-3,-1,1,3,5,8,99])); print(n,g,'direction by own mph:',' '.join('%+.1f'%x for x in e.d.mean()),'| corr %.2f'%np.corrcoef(T.b,T.d)[0,1],end=' ')
        T['dq']=pd.cut(T.d,[-99,-15,-9,-5,-2,2,5,9,15,99],labels=False); print('| misses by direction:',' '.join('%+.1f'%x for x in T.groupby('dq').m.mean()),end=' '); c=T[T.b.between(-8,5)&T.dq.notna()].copy(); c['bb']=c.b-c.groupby('dq').b.transform('mean'); print('| a mph at the same direction %+.2f'%((c.bb*c.m).sum()/(c.bb**2).sum()))
if __name__=='__main__':
    go('MLB',pd.read_pickle(sys.argv[1]+'/he.pkl'))
    for n,ds in (('today',['w8-353','w8-354']),('W2',['w2-365','w2-366'])):
        with Pool(4) as p: go(n,pd.concat(p.map(H.one,[f for d in ds for f in sorted(glob.glob(sys.argv[1]+'/ec/'+d+'/pitches-*'))])))
