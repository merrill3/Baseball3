# 7b2g1d: the bat's direction as MLB's swings have it, learned only inside the 24 cells and inside one hitter (touched balls): an inch of place, of side, of height, and the rise in steps. The bench takes these; no gate is looked at.   python3 -W ignore slope.py [2026]
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): src=open('rise.py').read().split("T0,M0=")[0]; exec(src)
RB=[-30,-12,-8,-4,0,4,8,11,14,17,30]; T0=D[D.c>0].copy(); T0=T0[T0.groupby('id').v.transform('size')>=20]; kd=np.column_stack([(T0.k*4+T0.pr==j)*1. for j in range(1,24)])
def fit1(fast,rise=True):
    f=T0.front.values-30; cols=[f*(T0.v.values/88)**fast,T0.ins.values,T0.z.values-2.4]; st=np.column_stack(steps(T0.rise.values,RB)) if rise else np.zeros((len(T0),0)); X=np.column_stack(cols+[st,kd]); g=pd.factorize(T0.id)[0]; n=np.bincount(g); dm=lambda A:A-np.column_stack([np.bincount(g,A[:,j])/n for j in range(A.shape[1])])[g]; X=dm(X); y=dm(T0.ad.values.astype(float)[:,None])[:,0]; b=np.linalg.lstsq(X,y,rcond=None)[0]; return b,((y-X@b)**2).sum()/len(y)
print('##',Y,len(T0))
for fast in (0,.3,.55,.85,1.2): b,e=fit1(fast); print('  speed power %.2f: left %.4f | an inch of place %.3f, a foot inside %.2f, a foot up %.2f'%(fast,e,*b[:3]))
b,e=fit1(.55); m=np.bincount(np.clip(np.digitize(T0.rise,RB)-1,0,9),minlength=10); v=np.r_[0,b[3:12]]; v-=(v*m).sum()/m.sum(); x=[float(T0.rise[(T0.rise>=u)&(T0.rise<w)].mean()) for u,w in zip(RB,RB[1:])]; print('  rise, in:',T(x,'%6.1f')); print('  degrees: ',T(v,'%+6.2f')); b0,e0=fit1(.55,False); print('  without the rise: left %.4f, place %.3f inside %.2f up %.2f'%(e0,*b0[:3]))
if Y[0]==2024: json.dump(dict(rx=[round(a,1) for a in x],ry=[round(float(a),2) for a in v],per=round(float(b[0]),3),foot=round(float(b[1]),2),up=round(float(b[2]),2)),open('out/slope.json','w'))
