# 4b10c part 0: how far sinkers' and sweepers' aim turns off the miss's axis, so that the whole oval leans as MLB's (the along and across totals of A stay). Writes arm A with it.   python3 -I turn.py MLB.pkl A.json OUT.json [TYPES] [GAIN]
import sys; sys.path.insert(0,sys.path[0] if sys.path[0].endswith('r24-04b10c') else '/home/user/Baseball3/tools/lib/audit/r24-04b10c'); sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24-04b10b'); from lib10b import *
M=armfill(fast(pd.read_pickle(sys.argv[1]))); A=json.load(open(sys.argv[2])); W=A['CPU.pitch.place']; R=resid(M); u,v=uv(R); R=R.assign(uv=u*v,uu=u*u,vv=v*v); G=dict(x.split(':') for x in (sys.argv[4] if len(sys.argv)>4 else 'SI:1,ST:1').split(','))
turn={}
for t in T:
    q=R[R.t==t]; c=q.uv.mean(); n=q.groupby('c').size().reindex(CS).fillna(0).values; s=np.array(W['spread'][t]); print(t,'MLB on arm angle + 15: along %.2f across %.2f, tie left %+.2f, covariance %+.4f; axis %+.0f degrees; aim now %.2f by %.2f'%(q.uu.mean()**.5,q.vv.mean()**.5,c/(q.uu.mean()*q.vv.mean())**.5,c,np.degrees(.5*np.arctan2(2*c,q.uu.mean()-q.vv.mean())),*np.sqrt((s**2*n).sum(1)/n.sum())))
    if t not in G: continue
    need=c*float(G[t]); cap=s[0]*s[1]; k=min(.95,need/((cap*n).sum()/n.sum()) if need>0 else max(-.95,need/((cap*n).sum()/n.sum()))); k=np.clip(need/((cap*n).sum()/n.sum()),-.95,.95); off=k*cap; a2,b2=[(x*n).sum()/n.sum() for x in (s**2)]; th=.5*np.arctan2(2*(off*n).sum()/n.sum(),a2-b2); C,S=np.cos(th),np.sin(th)
    L=np.sqrt(np.maximum(s[0]**2*C*C+s[1]**2*S*S+2*off*S*C,.0025)); X=np.sqrt(np.maximum(s[0]**2*S*S+s[1]**2*C*C-2*off*S*C,.0009)); W['spread'][t]=[[round(float(x),3) for x in y] for y in (L,X)]; turn[t]=round(float(np.degrees(th)),1); print('   turned %+.1f degrees; its tie %.2f; now'%(turn[t],k),W['spread'][t])
W['turn']=turn; json.dump(A,open(sys.argv[3],'w'))
