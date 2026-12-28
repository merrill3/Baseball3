# 7b2f6j (615): the second way: the bench's answer to a ball learned on one list and read on the other's balls. If the two agree, what is left is the balls. Also with the distance it was aimed at.   python3 -W ignore gap615d.py
from gap615b import *; from gap615c import GB
DS={a:pd.read_pickle('/root/w/s6/%sS.pkl'%a) for a in ('g8','cA')}; far={'m':QX[:,6]}; C1=['R','g','ev','la','aa','b']; NF=5
def rdx(B,A,c):
    if B.i.max()>A.i.max(): pass
    o=np.zeros(len(A)); 
    for f in range(3): m=GB(max_iter=300,max_leaf_nodes=63,min_samples_leaf=200,learning_rate=.07,random_state=f).fit(B[B.i%3!=f][c],B.t[B.i%3!=f]); o+=m.predict_proba(A[c])[:,1]/3
    return 1000*o.mean()
for l,z in (('v0','O'),('v0','F'),('P0','F')):
    for nm,dd,tag in (('exact',D,''),('Savant\'s way',DS,'S')):
        if l=='P0' and tag=='' : f_='P0-g8F'
        else: f_='%s-g8%s%s'%(l,tag,z)
        B=our(f_,dd['g8']); XB=np.fromfile('/root/w/g8%s%s.f32'%(tag,z),'f4').reshape(-1,7); B['far']=XB[B.i.values,6]
        for y in ((2024,2025),(2026,)):
            A=mlb('%s-%s'%(l,z),y); A['far']=QX[A.i.values,6]; r=[]
            for c in (C1,C1+['far']): r.append('ours learned, read on MLB\'s balls %.1f; MLB\'s learned, read on ours %.1f'%(rdx(B,A,c),rdx(A,B,c)))
            print(l,'starts',z,nm,y,'tossed: ours %.1f MLB\'s %.1f |'%(av(B),av(A)),' | with the distance: '.join(r),flush=True)
