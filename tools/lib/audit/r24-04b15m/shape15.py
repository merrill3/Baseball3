# The shape of the whole direction near and past the lines, MLB and ours (90+ mph, -10 to 35 degrees): shares in 5-degree bins, by depth (centre and spread of each inch band by a fit that knows the fouls), and depth's own spread.   SCR=.. python3 shape15.py ARM-SEED ..
from latent15 import *
M,O=data(sys.argv[1:]); 
for n,d in (('MLB',M),('ours',O)): f=d[~d.fo]; h=np.histogram(f.pull,np.arange(-45,46,5))[0]; print('%-5s fair, %% of all, -45 to 45 by 5:'%n,' '.join('%.1f'%(100*x/len(d)) for x in h),'| fouled pull side %.1f, other side %.1f (by depth 30; ours really %.1f, %.1f)'%(100*(d.fo&(d.depth>=30)).mean(),100*(d.fo&(d.depth<30)).mean(),*( (100*(d.pull>45).mean(),100*(d.pull<-45).mean()) if n=='ours' else (np.nan,np.nan))))
print('depth, all these balls: spread, 1st 5th 25th 50th 75th 95th 99th'); [print('  %-5s %.2f '%(n,d.depth.std()),np.nanpercentile(d.depth,[1,5,25,50,75,95,99]).round(1)) for n,d in (('MLB',M),('ours',O))]
q=lambda d:d.dropna(subset=['depth'])
for n,d in (('MLB',q(M)),('ours',O)):
    X=np.c_[np.ones(len(d)),d.v9,d.inn,d.z,d.la]; b,*_=np.linalg.lstsq(X.astype(float),d.depth.values.astype(float),rcond=None); r=d.depth-X@b; print('  %-5s depth on speed %.2f, feet in %.2f, height %.2f, launch %.2f; left %.2f inches, its 1st 5th 95th 99th'%(n,*b[1:],r.std()),np.percentile(r,[1,5,95,99]).round(1))
def lat(d):
    x=[]
    for a,z in [(8,14),(14,18),(18,21),(21,24),(24,27),(27,30),(30,33),(33,36),(36,39),(39,42),(42,46),(46,52)]:
        w=d[(d.depth>=a)&(d.depth<z)].copy(); w['k']=0*w.v+np.random.default_rng(1).normal(size=len(w)); b,s,_=cens(w,['k']); x.append('%d-%d: %.1f (%.1f) %.0f%%'%(a,z,b['one'],np.exp(s[0]),100*w.fo.mean()))
    return '\n    '.join(x)
print('centre (spread) fouled by depth\n  MLB\n   ',lat(M),'\n  ours\n   ',lat(O))
