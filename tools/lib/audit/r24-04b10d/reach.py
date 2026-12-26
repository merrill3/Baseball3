# On paper: how far a lean of the timing by strikes (the same ms for every type) and the three shares of the where error can bring our misses to MLB's, nine cells (group x strikes) on the same places and 24 (type x strikes) on all swings.   reach.py REC..
import sys; from ours import *; from scipy.optimize import least_squares
M=pd.read_pickle('/root/w/mlbsw.pkl'); O=read(*sys.argv[1:]); tm,s,g,t=O.tm.values,O.s.values,O.g.values,O.t.values; I=g*3+s; J=t*3+s
ref=[np.bincount(M.c.values[(M.s==2)&(M.g==i)],minlength=400).astype(float) for i in range(3)]; ref=sum(ref); W=np.zeros(len(O)); target=np.zeros(9); T24=np.array([100*M.miss.values[(M.t==a)&(M.s==b)].mean() for a in range(8) for b in range(3)])
for j in range(3):
    m=s==j; N=np.bincount(O.c.values[m],minlength=400); W[m]=np.where(N>=5,ref/np.maximum(N,1),0)[O.c.values[m]]; q=M.s.values==j; NM=np.bincount(M.c.values[q],minlength=400); v=np.where(N>=5,ref/np.maximum(NM,1),0)[M.c.values[q]]; h=M.miss.values[q]; k=M.g.values[q]; target[j::3]=[100*np.average(h[k==i],weights=v[k==i]) for i in range(3)]
nine=lambda p:100*np.bincount(I,W*p,9)/np.bincount(I,W,9); all24=lambda p:100*np.bincount(J,p,24)/np.bincount(J,minlength=24); con=~O.miss.values
def show(nm,p,tn):
    a=point(O,tn); q=1-p; print(nm,'| nine cells ours-MLB',' '.join('%+.1f'%v for v in nine(p)-target),'| by type',' '.join(T[i]+' '+'/'.join('%+.0f'%v for v in (all24(p)-T24)[3*i:3*i+3]) for i in range(8)),'| all by strikes',' '.join('%.1f'%(100*p[s==j].mean()) for j in range(3)))
    print('    bat\'s direction on contact, mean and sd by group:',' '.join('%s %s;'%(GN[i],' '.join('%.1f (%.1f)'%(mu,np.sqrt(np.average((a[k]-mu)**2,weights=(W*q)[k]))) for j in range(3) for k in [I==3*i+j] for mu in [np.average(a[k],weights=(W*q)[k])])) for i in range(3)))
if __name__=='__main__':
    print('MLB, same places:',' '.join('%.1f'%v for v in target),'| contact direction: fast 3.8 (13.6) 6.4 (13.8) 7.8 (14.2); break -7.4 (14.5) -6.4 (14.4) -6.0 (14.8); change -6.9 (13.8) -5.6 (13.7) -5.3 (14.1)')
    p0=pmiss(O,tm,SH[s]); show('HU2',p0,tm)
    f=lambda q,L=None:pmiss(O,tm+np.array(L if L is not None else q[3:6])[s],np.array(q[:3])[s])
    for nm,L in (('no lean',[0,0,0]),('MLB\'s own size (3.3 to 4 ms between none and two)',[-2.4,.7,1.9]),('twice that',[-4.8,1.4,3.8])):
        r=least_squares(lambda q:nine(f(q,L))-target,SH,diff_step=.01); print(np.round(r.x,3),L); show(nm,f(r.x,L),tm+np.array(L)[s])
    r=least_squares(lambda q:nine(f(q))-target,[*SH,-5,0,5],diff_step=.02,x_scale=[.1,.1,.1,5,5,5]); print('free',np.round(r.x,2)); show('free lean',f(r.x),tm+r.x[3:6][s])
