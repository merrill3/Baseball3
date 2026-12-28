# 7b2g1c point 1, the main table with percentiles: place left over by the release point sideways, slow pitches, inside a hitter and one hand; rise and break held; and by hand with and without it.   python3 -W ignore side.py
from hand import *
S=[-9,-2.75,-2,-1.25,0,1.25,2,2.75,9]; NS='under -2.75|-2.75 to -2|-2 to -1.25|-1.25 to 0|0 to 1.25|1.25 to 2|2 to 2.75|2.75 up'.split('|')
for Y in ((2024,2025),(2026,)):
    d=load(Y); d=d[d.groupby('id').v.transform('size')>=100].reset_index(drop=True); s=d.gap.values>4; print('##',Y)
    M=within(d,np.column_stack([ctl(d,['rise','break_']),(d.k==5)*1.])); y=within(d,d.front.values.astype(float)); r=y-M@(np.linalg.pinv(M.T@M)@(M.T@y))
    for l,q in (('slow',s),('near',~s)):
        for i,n in enumerate(NS): w=q&d.rs.between(S[i],S[i+1]).values; print('  %-5s release %-13s n %6d | %s | right-handers %s | left-handers %s'%(l,n,w.sum(),T(q5(r[w]),'%+6.1f'),*['%+5.2f'%np.median(r[w&(d.R==R).values]) if (w&(d.R==R).values).sum()>800 else '    .' for R in (True,False)]))
