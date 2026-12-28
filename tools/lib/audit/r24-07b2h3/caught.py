# 7b2h3 (563): 560's flies caught of 100, MLB's balls through our outfield (air.sh with HF=1): 14 to 28, 28 to 50.   python3 -W ignore caught.py ARM ..
import sys,numpy as np,pandas as pd
for a in sys.argv[1:]:
    o_=[]
    for b,F in (('hh',['ih-%s.f32'%a]),('hf',['hf-%s.%d'%(a,i) for i in range(4)])):
        q=pd.read_pickle('/root/w/%s.pkl'%b); o=np.concatenate([np.fromfile('/root/w/t/'+f,'f4').reshape(-1,32) for f in F]); o=o[o[:,1]>0]; j=o[:,0].astype(int); m=(q.y.values[j]<2026); o_.append('%s: MLB %.1f, ours %.1f'%(b,100*(q.h.values[j][m]==0).mean(),100*o[m,27].mean()))
    print('%-5s '%a+' | '.join(o_))
