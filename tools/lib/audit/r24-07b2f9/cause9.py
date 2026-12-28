# 7b2f9 (633), 1 and 2: re-tossed balls that go foul leave our count but stay in the truth's.   run.py cause9.py CONTROL | PRICE | MLB ARM ..
import sys,numpy as np,pandas as pd; A=sys.argv[1]; Y=((2024,),(2025,),(2026,),(2024,2025,2026)); r=np.random.default_rng(5)
q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); yy=q.y.values
def world(Z,d):   # rows: reading's name, ball, foul, through again, through in truth, line in truth
    t,N,o,y=pd.read_pickle('/root/w/m%s%d.pkl'%(Z,d)); a=np.fromfile('/root/w/t/v0-m%s%d.f32'%(Z,d),'f4').reshape(-1,28); j=a[:,0].astype(int); i=t[j,1]; w=pd.Series((o.who.values>=6)*1.,o.i.values); g=pd.Series(np.degrees(np.arctan2(o.x.values,o.y.values)),o.i.values)
    return pd.DataFrame(dict(n=np.array(N)[t[j,0]],i=i,d=d,foul=a[:,15]>0,u=((a[:,2]>=6)&(a[:,2]<=8))*1.,t=w.reindex(i).values,g=g.reindex(i).values,y=yy[i]))
def two(k): f=k[~k.foul]; v=1000*(f.u-f.t); return 1000*k.t.mean(),1000*f.u.mean(),1000*f.u.mean()-1000*k.t.mean(),1000*f.t.mean(),v.mean(),v.std()/len(v)**.5,1000*k.foul.mean()
if A=='CONTROL':
    d=pd.read_pickle('/root/w/s9.pkl'); o=np.fromfile('/root/w/t/g8-s9.f32','f4').reshape(-1,28); i=o[:,0].astype(int); S=pd.DataFrame(dict(foul=o[:,15]>0,u=(o[:,2]>=6)*1.,t=(d.had.values[i]>=6)*1.,g=d.q.values[i]))
    T={'our seasons':S}; 
    for Z in 'AB': W=pd.concat([world(Z,k) for k in (0,1)]); T['world '+Z]=W[W.n.isin(['X','h='])]
    print('of 1,000, through: the truth, again, less (old count) | on the balls that stay fair: truth, less (error) | put foul')
    for n,k in T.items():
        e=k.g.abs()>38
        for m,z in (('every ball',k),('7 degrees inside the lines',k[~e]),('near or past a line',k[e])): print('  %-12s %-28s n %6d  %6.1f %6.1f  %+5.1f | %6.1f  %+5.1f (%.1f) | %.1f'%(n,m,len(z),*two(z)))
        f=k[k.foul]; print('      balls put foul: %.0f of 100 had gone through, their line 10 50 90: %s'%(100*f.t.mean(),' '.join('%.0f'%v for v in np.percentile(f.g.abs(),[10,50,90]))))
if A=='PRICE':
    for Z,O in (('A',(('exact','X','h='),('EVERYTHING TRACKED','T','hT='),('outs tracked, hits written','T','hm'),('all written, half (outs)','W.5','hm'),('all written','W1','hm'),('all written, 1.5 (outs)','W1.5','hm'),('outs tracked, hits exact','T','h='),('outs exact, hits tracked','X','hT='),('outs exact, hits written','X','hm'),('all written, hits exact','W1','h='))),('B',(('exact','X','h='),('EVERYTHING TRACKED','T','hT=')))):
        W=pd.concat([world(Z,k) for k in (0,1)]); print('world %s (%s true): today\'s legs read on their own plays, through of 1,000 over the truth, the same balls both sides: 2024 2025 2026 | all (error) | by draw | put foul'%(Z,'tracked' if Z=='A' else 'written'))
        for n,a,b in O: k=W[W.n.isin([a,b])]; print('  %-28s %s | %+5.1f (%.1f) | %s | %.1f'%(n,' '.join('%+5.1f'%two(k[k.y.isin(y)])[4] for y in Y[:3]),*two(k)[4:6],' '.join('%+.1f'%two(k[k.d==x])[4] for x in (0,1)),two(k)[6]))
if A=='MLB':
    th=(q.pos.values>=7)*1.; print('MLB\'s balls through our field, of 1,000: MLB on the balls that stay fair (all its balls), ours, ours less MLB | T everything tracked, M outs tracked and hits written, W as written')
    for a in sys.argv[2:]:
        for z in 'TMW':
            try: o=np.fromfile('/root/w/t/%s-%s.f32'%(a,z),'f4').reshape(-1,28)
            except FileNotFoundError: continue
            i=o[:,0].astype(int); f=o[:,15]==0; u=(o[:,2]>=6)&(o[:,2]<=8); R=[]
            for y in Y: k=np.isin(yy[i],y); s=k&f; R.append('%.1f (%.1f) %.1f %+.1f'%(1000*th[i[s]].mean(),1000*th[i[k]].mean(),1000*u[s].mean(),1000*(u[s]-th[i[s]]).mean()))
            print('  %-3s %s  %s | foul %.1f'%(a,z,' | '.join(R),1000*(~f).mean()))
