# The second try: targets from every MLB swing (fit3.py's left out swings without bat tracking, 2 points of misses on slow pitches), the nine cells and types as judge10d.py reads them, heights weighed more. The middle of the where error shrinks with its spread (share by group), its evenness over places is free.   fit8.py CASE REC..   U, V, X
import sys; case=sys.argv.pop(1); from fit3 import *
AM=load('/root/b3-audit/ruled'); ref2=np.bincount(AM.c.values[AM.s==2],minlength=400).astype(float); W2=np.zeros(len(O)); tg=np.zeros(9)
for j in range(3):
    k=s==j; n=np.bincount(O.c.values[k],minlength=400); W2[k]=np.where(n>=5,ref2/np.maximum(n,1),0)[O.c.values[k]]; q=AM[AM.s==j]; nm=np.bincount(q.c.values,minlength=400); v=np.where(nm>=5,ref2/np.maximum(nm,1),0)[q.c.values]; tg[j::3]=[100*np.average(q.miss.values[q.g.values==i],weights=v[q.g.values==i]) for i in range(3)]
T2=100*np.bincount(AM.t*3+AM.s,AM.miss,24)/np.bincount(AM.t*3+AM.s,minlength=24); nin=lambda p:100*np.bincount(I,W2*p,9)/np.bincount(I,W2,9)
Z8=[.6,1.2,1.6,2.2,2.9,3.5,4.]; X4=[.4,.83,1.2]; ck=lambda d,sm:((d.t.values*3+d.s.values)*2+sm)*32+np.digitize(d.z.values,Z8)*4+np.digitize(np.abs(d.in_.values),X4)
a1=ck(AM,0); a2=ck(O,0); n=np.bincount(a1,minlength=1536); mr2=np.bincount(a1,AM.miss.values.astype(float),1536)/np.maximum(n,1); ok2=n[a2]>40; OM2=mr2[a2]; H8=I*8+np.digitize(O.z.values,Z8); N8=np.bincount(H8[ok2],minlength=72)
hgt=lambda p:np.where(N8>75,100*np.bincount(H8[ok2],(p-OM2)[ok2],72)/np.maximum(N8,1),0); hw=np.sqrt(np.minimum(N8/np.add.reduceat(N8,np.arange(0,72,8)).repeat(8),.12)/.12)
M0=O['mean'].values; S0=O.sd.values; SB=np.array([S0[g==i].mean() for i in range(3)])[g]
# q: 0-2 strikes' shares of the where error; 3 unused; 4 unused; 5,6 timing's cost fast, slow; 7,8 centre; 9-16 reach by type; 17-18 middle, inches fast, slow; 19-20 the middle's own share fast, slow; 21 evenness
def model(q,tn=tn):
    S1=1-FAST; m=np.array(q[17:19])[S1]+np.array(q[19:21])[S1]*M0; A=np.array(q[5:7])[S1]; x=(tn-np.array(q[7:9])[S1])/80; R=O.reach.values*np.exp(np.array(q[9:17])[t]-A*x*x); S=S0*np.array(q[:3])[s]*(S0/SB)**-q[21]
    return np.where(abs(tn)>80,1.,1-(ndtr((R-m)/S)-ndtr((-R-m)/S)))
x0=np.array([.72,.52,.27,1,1,2.4,3.7,-10,3.5]+[0]*8+[0,0,1,1,0.]); lo=np.array([.05]*3+[0,0,.2,.2,-20,-10]+[-1]*8+[-3,-3,0,0,-.6]); hi=np.array([2]*3+[2,2,12,12,10,float(os.environ.get('LATE','15'))]+[1]*8+[3,3,2,2,.95])
fr=np.array({'U':[0,1,2,5,6,7,8]+list(range(9,17))+[17,18,19,20],'V':[0,1,2,5,6,7,8]+list(range(9,17))+[17,18,19,20,21],'X':[0,1,2,5,6,7,8]+list(range(9,17))+[21]}[case]); sub=np.sqrt(H)
def full(v): q=x0.copy(); q[fr]=v; return q
def res(v): q=full(v); p=model(q); return np.concatenate([float(os.environ.get('N9','2.5'))*(nin(p)-tg),(all24(p)-T2)*1.5,(100*sub*(curve(p)-MR)).ravel()*.35,hgt(p)*hw*.9,q[9:17]*8])
print('where error, usual spread by group',[round(float(S0[g==i].mean()),3) for i in range(3)]); r=least_squares(res,x0[fr],bounds=(lo[fr],hi[fr]),diff_step=.01,x_scale=np.array([.1]*5+[1,1,5,5]+[.1]*8+[.3,.3,.2,.2,.2])[fr],max_nfev=22); q=full(r.x); p=model(q); np.save('/root/w/q8_%s%s.npy'%(case,os.environ.get("TAG","")),q)
F=lambda a:' '.join('%+.1f'%v for v in a); print('=====',case,'cost %.0f'%r.cost,np.round(q,3).tolist()); print('nine',F(nin(p)-tg),'| by strikes',' '.join('%.1f'%(100*p[s==j].mean()) for j in range(3)),'(MLB 25.9 25.8 24.4) | types',' '.join(T[i]+' '+F((all24(p)-T2)[3*i:3*i+3])+';' for i in range(8)))
h=hgt(p); C=curve(p)
for i in range(9): print('   ',GN[i//3],i%3,'height (0 .6 1.2 1.6 2.2 2.9 3.5 4)',' '.join('%+.0f'%v if k>75 else '.' for v,k in zip(h[i*8:i*8+8],N8[i*8:i*8+8])),'| by direction',' '.join('%.0f/%.0f'%(100*a,100*b) for a,b in zip(MR[i],C[i])))
