# 4c: is the sideways shift the crossing angle's (feet a degree), the pitch's sideways movement's (feet an inch toward the batter), or both? Fitted together, inside each hand and over both (state.md 533b).   python3 -I handmove.py LIBDIR years
import sys; sys.path.insert(0,sys.argv[1]); from lib4c import *
def load2(ys):
    D=pd.concat([pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/hang-%s.pkl'%y) for y in ys.split(',')],ignore_index=True); D['u']=D.bat.astype('i8')*100+D.y-2000; s=D.groupby('u').L.nunique()
    D=D[~D.u.isin(s.index[s==2])&(D.t>=0)&D.z.between(.8,4.2)&D.in_.between(-1.6,1.6)&D.a.between(-8,8)&D.arm.between(-30,30)&D.sw].copy(); D['mv']=D.arm*np.where(D.same,1.,-1.); D['sq']=100*D.ev/(1.23*D.bs+.2116*D.v*.915); return D
def base(x,z,t,s):
    F=[x**i*z**j for i in range(5) for j in range(4) if i+j]
    for k in range(1,8): i=(t==k)*1.; F+=[i,i*x,i*x*x,i*z,i*z*z]
    return np.stack(F+[(s==1)*1.,(s==2)*1.],1).astype('f8')
KA=(0,.05,.1); KM=(-.02,0,.02)
def run(a):
    n,h,L=a; q=D[D.L==L]; q=q[q.miss.notna()] if n=='misses' else q[q.X&q.sq.notna()&(q.bs>50)]; q=q[q.same==(h=='same')] if h!='both' else q
    if len(q)>90000: q=q.sample(90000,random_state=1)
    v=q.miss.values*100. if n=='misses' else q.sq.values*1.; u=pd.factorize(q.u.values*2+q.same.values)[0]; c=np.bincount(u); dm1=lambda x:x-(np.bincount(u,x)/c)[u]; y=dm1(v); R=[];P=[]
    for ka in KA:
        for km in KM:
            F=np.concatenate([base(q.in_.values+ka*q.a.values+km*q.mv.values,q.z.values-2.5,q.t.values,q.s.values),q.a.values[:,None],q.mv.values[:,None]],1); F=np.stack([dm1(F[:,i]) for i in range(F.shape[1])],1); b=np.linalg.lstsq(F.T@F,F.T@y,rcond=1e-10)[0]; e=y-F@b; R.append(e@e); P.append((1,ka/.05,km/.02,(ka/.05)**2,(km/.02)**2,ka*km/.001))
    p=np.linalg.lstsq(np.array(P),np.array(R),rcond=None)[0]; H=np.array([[2*p[3],p[5]],[p[5],2*p[4]]]); x=-np.linalg.solve(H,p[1:3]); se=np.sqrt(np.diag(np.linalg.inv(H))*2*min(R)/len(q)); return a,x[0]*.05,se[0]*.05,x[1]*.02,se[1]*.02,len(q)
if __name__=='__main__':
    D=load2(sys.argv[2]); print('years',sys.argv[2])
    with Pool(4) as P:
        for (n,h,L),a,ea,m,em,k in P.imap(run,[(n,h,L) for n in ('misses','squared up') for L in (True,False) for h in ('same','opposite','both')],chunksize=1): print('%-10s %-5s pitchers %-8s crossing angle %+.3f±%.3f ft a degree | movement toward the batter %+.4f±%.4f ft an inch | n %d'%(n,'left' if L else 'right',h,a,ea,m,em,k))
    z=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/hang-%s.pkl'%sys.argv[2].split(',')[0]); z['u']=z.bat*1; s=z.groupby('u').L.nunique(); z=z[~z.u.isin(s.index[s==2])&z.sw&(z.t>=0)&z.bs.notna()]
    for L in (True,False): q=z[z.L==L]; w,_=hold(q.assign(pa=True)); print('swings under 50 mph, left' if L else 'swings under 50 mph, right','same %.2f%% opposite %.2f%%'%tuple(100*np.average((q.bs<50)[q.same==k],weights=w[(q.same==k).values]) for k in (True,False)))
