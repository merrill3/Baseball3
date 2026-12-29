# 7b2f10 (654), part 1: cause9.py's reading (MLB's low balls through our field, everything tracked, the same balls both sides) with "through" counted alike: an outfielder ended with the ball. Beside it 633's count (MLB's by the first to touch). Errors by games drawn again.   run.py bench10.py ARM ..   (needs the tosses ARM-T, defl.pkl)
import sys,numpy as np,pandas as pd; Y=((2024,),(2025,),(2026,),(2024,2025,2026))
q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); yy=q.y.values; bb=pd.read_pickle('/root/w/bb.pkl'); of=pd.Series(pd.read_pickle('/root/w/defl.pkl').of.values,bb.ab.values)[lambda s:~s.index.duplicated()].reindex(q.ab.values).fillna(False).values.astype(bool)
old=(q.pos.values>=7)*1.; new=((q.pos.values>=7)|of)*1.; g=pd.factorize(q.ab.values//1000)[0]; ng=g.max()+1; X=np.fromfile('/root/w/qt.f32','f4').reshape(-1,7); S=np.fromfile('/root/w/st-M.f32','f4').reshape(-1,16)
off=np.stack([X[:,2]-S[:,4*m] for m in range(4)],1); near=np.abs(off).argmin(1); deg=np.abs(off).min(1); ev=X[:,0]; ft=np.take_along_axis(S[:,1::4],near[:,None],1)[:,0]*np.sin(np.radians(deg))
print('MLB\'s low balls %d; off a glove to an outfielder %.1f of 1,000 (%s); through by the first touch %.1f, by who ended with it %.1f'%(len(q),1000*of.mean(),' '.join('%.1f'%(1000*of[yy==y].mean()) for y in (2024,2025,2026)),1000*old.mean(),1000*new.mean()))
CUT=[('all',np.ones(len(q),bool))]+[('%d to %d mph'%(a,b),(ev>=a)&(ev<b)) for a,b in ((0,80),(80,90),(90,98),(98,140))]+[('%g to %g degrees from the nearest man'%(a,b),(deg>=a)&(deg<b)) for a,b in ((0,2),(2,4),(4,6),(6,8),(8,45))]+[('nearest: '+n,near==m) for m,n in ((2,'third'),(3,'short'),(1,'second'),(0,'first'))]
def rd(o,th,k):   # ours less MLB's, of 1,000, on the balls that stay fair; error by games
    i=o[:,0].astype(int); f=(o[:,15]==0)&k[i]; i=i[f]; u=(o[f,2]>=6)&(o[f,2]<=8); d=u-th[i]; s=np.bincount(g[i],d,ng); n=np.bincount(g[i],minlength=ng); m=d.mean(); return 1000*m,1000*np.sqrt(((s-m*n)**2).sum())/n.sum(),1000*th[i].mean(),1000*u.mean()
for a in sys.argv[1:]:
    o=np.fromfile('/root/w/t/%s-T.f32'%a,'f4').reshape(-1,28); print('== %s | MLB through, ours; ours less MLB, who ended with it (error): all three years; 2024 2025 2026 || 633\'s count'%a)
    for n,k in CUT:
        r=rd(o,new,k); y=[rd(o,new,k&np.isin(yy,z))[0] for z in Y[:3]]; w=rd(o,old,k); print('  %-38s %5.1f of 100 balls | %5.1f %5.1f %+6.1f (%.1f); %s || %+.1f'%(n,100*k.mean(),r[2],r[3],r[0],r[1],' '.join('%+.1f'%v for v in y),w[0]))
# Written after the rows above were seen: MLB's line carries its own error (about 2.0 degrees, 651) and ours in the toss doesn't, so MLB's share by degrees from the man is smeared and ours sharp. Here ours is smeared alike: the ball's line moved by a draw of 2.0 before it is put in its band.
r=np.random.default_rng(3); E=((0,2),(2,4),(4,6),(6,8),(8,45)); print('== by degrees from the nearest man, ours smeared as MLB\'s line is (2.0 degrees): MLB; ours less MLB (error) | sharp, as above')
for a in sys.argv[1:]:
    o=np.fromfile('/root/w/t/%s-T.f32'%a,'f4').reshape(-1,28); i=o[:,0].astype(int); f=o[:,15]==0; u=((o[:,2]>=6)&(o[:,2]<=8))*1.; L=X[i,2]+r.normal(0,2.,len(i)); D=np.stack([L-S[i,4*m] for m in range(4)],1); d2=np.abs(D).min(1); V=[]
    for l,h in E: x=f&(d2>=l)&(d2<h); m=f&(deg[i]>=l)&(deg[i]<h); q=new[i[m]]; e=1000*np.sqrt(q.mean()*(1-q.mean())/(m.sum()/4)); V.append('%d to %d: %.0f; %+.1f (%.1f) | %+.1f'%(l,h,1000*q.mean(),1000*(u[x].mean()-q.mean()),e,1000*(u[m].mean()-q.mean())))
    print('  %-3s %s'%(a,' || '.join(V)))
