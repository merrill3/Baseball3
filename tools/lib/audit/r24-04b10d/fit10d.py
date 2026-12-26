# Fits what a mistimed swing misses to MLB's misses by the bat's direction (nine groups x strikes, nine directions), beside the nine cells and the types; the lean by count is MLB's own size, never fitted.   fit10d.py REC..
import sys; from reach import *
E_=np.array([-300,-40,-30,-20,-10,0,10,20,30,300.]); LEAN=np.array([[-2.4,1.2,3.3],[-2.8,.6,2.6],[-4.5,-1.0,1.8],[-4.5,-4.0,-.6]])  # degrees, part1b.py (3-0 as 2-0: 500 swings)
sl=(point(O,tm+1)-point(O,tm-1))/2; DPM=np.average(sl,weights=W); print('our bat turns %.2f degrees a ms (fast %.2f, break %.2f, change %.2f)'%(DPM,*[np.average(sl[g==i],weights=W[g==i]) for i in range(3)]))
L0=LEAN[O.b.values.clip(0,3),s]/DPM; L0=L0-L0.mean(); L0=np.round(L0,2); tn=tm+L0; ad=point(O,tn); B=np.digitize(ad,E_)-1; K=I*9+B
H=np.zeros((9,9)); MR=np.zeros((9,9))
for j in range(3):
    q=(M.s.values==j); NM=np.bincount(M.c.values[q],minlength=400); v=(ref/np.maximum(NM,1))[M.c.values[q]]; kk=M.g.values[q]*3+j; b=np.digitize(M.ad.values[q],E_)-1; h=np.bincount(kk*9+b,v,81).reshape(9,9); r=np.bincount(kk*9+b,v*M.miss.values[q],81).reshape(9,9); H+=h/np.maximum(h.sum(1,keepdims=True),1e-9); MR+=r/np.maximum(h,1e-9)*(h>0)
OW=np.bincount(K,W,81)
def curve(p): return (np.bincount(K,W*p,81)/np.maximum(OW,1e-9)).reshape(9,9)
FAST=(g==0)*1
def model(q,form):
    sk=np.array(q[:3]); A=np.array(q[3:5])[1-FAST]; c=np.array(q[5:7])[1-FAST]; R=O.reach.values*np.exp(np.array(q[7:15]))[t]; x=(tn-c)/80; x2=A*x*x; R=R*(np.maximum(0,1-x2) if form=='quad' else np.exp(-x2)); S=O.sd.values*sk[s]; m=O['mean'].values
    return np.where(abs(tn)>80,1.,1-(ndtr((R-m)/S)-ndtr((-R-m)/S)))
if __name__=='__main__':
    sub=np.sqrt(H)
    for form in ('quad','exp'):
        def res(q): p=model(q,form); return np.concatenate([2*(nine(p)-target),(all24(p)-T24)*.7,(100*sub*(curve(p)-MR)).ravel()*.5,np.array(q[7:15])*20])
        r=least_squares(res,[1,.85,.65,3,3,0,5]+[0]*8,diff_step=.01,x_scale=[.1]*3+[1,1,5,5]+[.1]*8,max_nfev=25); q=r.x; print(form,'cost %.0f'%(r.cost),'skill',np.round(q[:3],3),'A fast, slow',np.round(q[3:5],2),'centre ms',np.round(q[5:7],1),'log reach by type',np.round(q[7:],3)); p=model(q,form); show(form,p,tn); C=curve(p)
        for i in range(9): print('     ',GN[i//3],i%3,'missed by direction, MLB/ours',' '.join('%.0f/%.0f'%(100*a,100*b) for a,b in zip(MR[i],C[i])))
        np.save('/root/w/q_%s.npy'%form,q)
