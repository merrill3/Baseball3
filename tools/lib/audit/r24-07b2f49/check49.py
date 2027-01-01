# 7b2f49 (718): written after the replay check was seen: old chance's expected wild throws against those played, by state, man and base, on t15 and its null pair.   python3 -I -W ignore check49.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib49 import *
M,O=load49(sys.argv[1:] or ['t15','t15n']); B={1:(FX,FX),2:(0,127.28),3:(-FX,FX),4:(0,0)}
for a,o in O.items():
    b=o.cho.astype(int); L=np.zeros(len(o))
    for k,(u,v) in B.items(): L=np.where(b==k,np.hypot(o.sx_-u,o.sy_-v),L)
    dr=o.qm.isin(PS)&(b>0)&~((b==2)&(o.bases%2==1)&(o.outs<2))&((L>=22)|((b==2)&(o.nfed==1))); p=np.where(dr,.00864*o.hd_p*L/100,0); w=((o.code==7)&(o.qE==1)&(o.el!=1)).values&o.qm.isin(PS).values
    import json; Ar=json.load(open(W+'arms/%s.json'%a)); X=Ar.get('ERR.far')
    if X:
        from scipy.stats import norm; by=Ar.get('ERR.throwBy',{}); nm_={4:'2B',5:'3B'}
        p=np.where(dr,(X['floor']+2*norm.sf(1/np.maximum(1e-6,X['q']*L/100)))*o.hd_p,0)*o.qm.map(lambda q:by.get(nm_.get(q),1)).values*np.where((o.qm==1)&(np.hypot(o.sx_,o.sy_)<45),Ar['ERR.throwIn']['by'],1)
    for t,k in [('all',b>-1),('nobody on',o.bases==0),('men on',o.bases>0),('dived',o.hd_p>1.9),('not',o.hd_p<=1.9),('to first',b==1),('to 2',b==2),('to 3, 4',b>2),('none',b==0),('no draw seen',~dr),('misplayed',o.lost_p>0),('short to first',(b==1)&(o.qm==6))]+[('to first from %d'%f,(b==1)&(L//40==f//40)) for f in (0,40,80,120)]+[('the four, 1st, 135+',(b==1)&(L>=135)&(o.qm!=1))]+[(NP[q],o.qm==q) for q in PS]:
        k=np.asarray(k); print('%-5s %-18s balls %6d expected %6.1f played %4d  %+.1f sd'%(a,t,k.sum(),p[k].sum(),w[k].sum(),(w[k].sum()-p[k].sum())/max(1,p[k].sum())**.5))
