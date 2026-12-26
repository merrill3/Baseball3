import sys,glob,pandas as pd,numpy as np; sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24arch'); import powerhalf as P,homeedge as H
from multiprocessing import Pool
if __name__=='__main__':
    for n,ds in (('today',['w8-353','w8-354']),('HU2',['hu-361','hu-362']),('W2',['w2-365','w2-366'])):
        with Pool(4) as p: M=pd.concat(p.map(H.one,[f for d in ds for f in sorted(glob.glob(sys.argv[1]+'/ec/'+d+'/pitches-*'))]))
        S=P.prep(M); P.within('ours, '+n,S)
        if n!='HU2':
            for g,q in (('fastballs',['FF','SI','FC']),('slow pitches',['SL','ST','CU','KC','CH','FS','SV'])): P.within('   '+g,S[S.pitch_type.isin(q)])
            print('   sd of own bat speed %.2f; has depth/timing columns:'%(S.b-S.groupby(['batter','y']).b.transform('mean')).std(),[c for c in M.columns if c in('iy','miss_distance','attack_direction')])
    M=pd.read_pickle(sys.argv[1]+'/he.pkl'); S=P.prep(M)
    for g,q in (('MLB fastballs',['FF','SI','FC']),('MLB slow pitches',['SL','ST','CU','KC','CH','FS','SV'])): P.within('   '+g,S[S.pitch_type.isin(q)])
    print('   MLB sd of own bat speed %.2f'%(S.b-S.groupby(['batter','y']).b.transform('mean')).std())
