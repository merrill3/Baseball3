# 7b2g1h: arithmetic on tables already written, no new point. 1: ours less MLB in the slope of the place by side, m6 and m7, whole and with the mean taken out. 2: the change of every pair gate's miss from 24-25 to 2026.   python3 check.py
import re,numpy as np
def side(f):
    o={}; on=False
    for l in open(f):
        if l.startswith('## slope'): on='2024' in l
        if on and 'direction, deg' in l: break
        m=re.match(r'\s+(\S+)\s+([RL]v[RL])\s+(.*?)\|(.*?)\(',l)
        if on and m: o[m[1],m[2]]=(float(m[3].split()[1]),float(m[4].split()[1]))
    return o
for p,f in (('m6','../r24-07b2g1g/out/side-m6.txt'),('m7','out/side-m7.txt')):
    s=side(f); r=np.array([v[1] for v in s.values()]); fb=np.array([k[0] in('four-seam','sinker') for k in s]); own=np.array([k[1] in('RvR','LvL') for k in s])
    print('%s place slope, middle, ours less MLB, %d cells: mean %+.2f (fastballs %+.2f, slow %+.2f; own hand %+.2f, other %+.2f), rms %.2f, rms about the mean %.2f, over in %d'%(p,len(r),r.mean(),r[fb].mean(),r[~fb].mean(),r[own].mean(),r[~own].mean(),np.sqrt((r**2).mean()),r.std(),(r>0).sum()))
def pg(f):
    o={}
    for l in open(f):
        m=re.match(r'\s+(four-seam|sinker|cutter|slider|curve|change)\s+(RvR .*)',l)
        if m:
            for c in m[2].split('|'): t=c.split(); o[m[1],t[0]]=np.array([float(x) for x in t[1:4]])
    return o
for p,d in (('m6','../r24-07b2g1g/out'),('m7','out')):
    a,b=pg(d+'/pairgates-%s.txt'%p),pg(d+'/pairgates-%s2026.txt'%p); ks=[k for k in a if k in b]; D=np.array([b[k]-a[k] for k in ks]); i=ks.index(('sinker','LvL')); oth=np.delete(np.arange(len(ks)),i)
    print(p,'the miss 2026 less 24-25, 10 50 90: mean of the other %d cells'%len(oth),D[oth].mean(0).round(2),'spread',D[oth].std(0).round(2),'| LvL sinker',D[i].round(2),'| middles that fell:',int((D[oth][:,1]<0).sum()),'| LvL sinker less the others\' mean: 24-25',(a[ks[i]]-np.mean([a[ks[j]] for j in oth],0)).round(2),'2026',(b[ks[i]]-np.mean([b[ks[j]] for j in oth],0)).round(2))
