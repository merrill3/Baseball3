# 7b2f22 (691): where and when a -65 to -51 chop comes down from its first hop, beside the pitcher (rec22.js's .d); the share within 15 degrees of the mound's line; each cell's count.   python3 -I -W ignore down22.py
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H+'/../r24-07b2f19'); from lib19 import *
d=np.concatenate([np.fromfile('/root/w/s22/t5-%d.f32.d'%s,'f4').reshape(-1,8).astype(float) for s in SEEDS]); P=lambda v,f='%.1f':' '.join(f%x for x in np.percentile(v,[10,50,90])); M=mlb(); a=np.abs(np.degrees(np.arctan2(M.x,M.yy)))
for lo in (40,50,60):
    m=(M.la>-65.5)&(M.la<=-50.5)&(M.ev>=lo)&(M.ev<lo+10)&(M.man>0); print(lo,'within 15 deg: MLB %.0f (%s)'%(100*(a[m]<=15).mean(),' '.join('%.0f'%(100*(a[m&(M.y==y)]<=15).mean()) for y in YRS)),'n %d'%m.sum())
    for s,n in ((0,'today'),(1,'slowed')):
        q=d[(d[:,0]==s)&(d[:,1]>=lo)&(d[:,1]<lo+10)]; print('  %-6s n %d: down at s %s, feet from home %s, from his spot %s; he needs s %s; short by s %s; there in time %.0f; within 15 deg %.0f; he has %.0f'%(n,len(q),P(q[:,3],'%.2f'),P(q[:,4],'%.0f'),P(q[:,5],'%.0f'),P(q[:,6],'%.2f'),P(q[:,6]-q[:,3],'%.2f'),100*(q[:,6]<=q[:,3]).mean(),100*(q[:,7]<=15).mean(),100*(q[:,2]==0).mean()))
o=ours('t5'); print('counts, ours, -66 -65 -50 by 40 50 60 70-85:',[[int(((o.la>l)&(o.la<=h)&(o.ev>=u)&(o.ev<v)).sum()) for u,v in ((40,50),(50,60),(60,70),(70,85))] for l,h in ((-91,-65.5),(-65.5,-50.5),(-50.5,-35.5))])
