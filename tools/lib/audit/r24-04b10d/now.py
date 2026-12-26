# Our timing beside MLB's: the bat's direction by strikes, and misses by it, on the same places (MLB's two-strike mix).   now.py REC..
import sys; from ours import *
M=pd.read_pickle('/root/w/mlbsw.pkl'); O=read(*sys.argv[1:]); p=pmiss(O,O.tm.values,SH[O.s.values]); print('swings',len(O),'missed %.2f, by the formula %.2f'%(100*O.miss.mean(),100*p.mean())); O['ad']=point(O,O.tm.values); e=[-300,-40,-30,-20,-10,0,10,20,30,300]
for i in range(3):
    m=M[M.g==i]; o=O[O.g==i]; ref=np.bincount(m.c.values[m.s.values==2],minlength=400).astype(float)
    for j in range(3):
        r=[]
        for n,d in (('MLB',m[m.s==j]),('ours',o[o.s==j])):
            N=np.bincount(d.c.values,minlength=400); w=np.where(N>=5,ref/np.maximum(N,1),0)[d.c.values]; b=np.digitize(d.ad.values,e)-1; H=np.bincount(b,w,9); R=np.bincount(b,w*d.miss.values,9)/np.maximum(H,1e-9); mu=np.average(d.ad,weights=w); print(GN[i],j,n.ljust(4),'miss %.1f mean %6.1f sd %.1f'%(100*np.average(d.miss,weights=w),mu,np.sqrt(np.average((d.ad-mu)**2,weights=w))),'| share',' '.join('%4.1f'%v for v in 100*H/H.sum()),'| missed',' '.join('%3.0f'%v for v in 100*R),'| tm %.1f sd %.1f'%(np.average(d.tm,weights=w),np.sqrt(np.cov(d.tm,aweights=w))) if 'tm' in d else '')
