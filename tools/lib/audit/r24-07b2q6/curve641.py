# 7b2q6 part 2: MLB's ask at third (only after ctl641.py's gate passed).   python3 -I -W ignore curve641.py > out/curve641.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mlb641 import *; from multiprocessing import Pool
H=pd.read_pickle('/root/w/H641.pkl'); M=learn(H); m=read(mlb(),M); m.to_pickle('/root/w/m641.pkl'); Y=(2024,2025,2026); G=lib639.GM; P=dict(zip(range(1,7),'pitcher catcher first second third short'.split())); a,b=m[m.occ==2],m[m.occ==6]; pc=lambda x:100*x.mean() if len(x) else float('nan')
print('rows: second alone %d (%s by year), second and third %d | no place cell %.1f of 100, no lead of his own %.1f, no sprint speed %.1f, no code %d'%(len(a),' '.join(str((a.y==y).sum()) for y in Y),len(b),pc(m.how==0),pc(m.nolead),pc(m.rv.isna()),m.ev.isna().sum()))
print('his lead at contact as given: 10 50 90 %s (ours %s)'%(np.quantile(a['lead'],[.1,.5,.9]).round(1),np.quantile(H[H.occ==2].s0,[.1,.5,.9]).round(1)))
print('\nHOW HE WAS PUT OUT AT THIRD (Retrosheet\'s code), all three years: by the infielder\'s own first play; by the throw across after the out at first; in a rundown; not told')
for n,x in (('second alone',a),('second and third',b)):
    o=x[x['all']==3]; print('  %-17s %4d | %s | by year %s'%(n,len(o),' '.join('%s %d'%(k,(o.by3==k).sum()) for k in ('fielder','relay','rundown'))+' not told %d'%o.by3.isna().sum(),' ; '.join('%d %d %d'%tuple(((o.y==y)&(o.by3==k)).sum() for k in ('fielder','relay','rundown')) for y in Y)))
    print('     by who had it (fielder, relay, rundown): '+', '.join('%s %d %d %d'%((P[p],)+tuple(((o.pos==p)&(o.by3==k)).sum() for k in ('fielder','relay','rundown'))) for p in P)); f=o[o.by3=='fielder']; print('     the fielder\'s own: tagged or carried by himself %d, thrown %d'%((f.hands.str.len()==1).sum(),(f.hands.str.len()>1).sum()))
S=lambda x:'%5.1f'%pc(x)
print('\nTHE CURVE, second alone, by the seconds the ball beats him to third by (our clock\'s, his own lead in; minus: he beats it): plays; goes; of 100 who go thrown at by the infielder; outs of those; each year\'s thrown at')
E=[-9,-.75,-.5,-.25,0,.25,.5,.75,1,9]
def curve(x,f='f'):
    for u,v in zip(E[:-1],E[1:]):
        d=x[(x[f]>=u)&(x[f]<v)]; g=d[d.k>0]; t=g[g.k>1]
        if len(d): print('  %5s to %-5s %5d %s | %s (%3d of %4d) | out %3d | %s'%('' if u<-8 else '%+.2f'%u,'' if v>8 else '%+.2f'%v,len(d),S(d.k>0),S(g.k>1),len(t),len(g),(t.k==3).sum(),' '.join('%4.1f'%pc(g[g.y==y].k>1) for y in sorted(x.y.unique()))))
curve(a)
for n,ps in (('pitcher',(1,2)),('first',(3,)),('second',(4,)),('third',(5,)),('short',(6,))): print(' '+n); curve(a[a.pos.isin(ps)])
print(' second and third (an all-safe choice isn\'t told, so outs only)'); curve(b)
X=H[H.occ==2]; S2=(X.F-X.F8).mean()/4; print(' OURS, hbfw, read the same way'); curve(X[X.arm=='hbfw']); print(' OURS, nearR (he goes at MLB\'s rate)'); curve(X[X.arm=='nearR'])
r=np.random.default_rng(9); hid=((a.k==1)&(a.events=='single')).values; J=[('all',a,True)]+[(str(y),a[a.y==y],False) for y in Y]
n639=a.copy(); n639['k']=n639['all']; J.append(('639\'s count (relays and rundowns as throws)',n639,False))
for s in (1/3,1.): z=a.copy(); w=hid&(r.random(len(a))<s); z.loc[w,'k']=2; J.append(('%d of 100 infield hits he moved up on, hiding a throw at him (%d)'%(100*s,w.sum()),z,False))
def job(j): return j[0],full(j[1],X,0.,S2,j[2])
with Pool(4) as p: Q=dict(p.map(job,J,1))
print('\nTHE FIT, start held (2 ft = %.3f s)'%S2)
for l,q in Q.items(): print('%s: ask %.3f | error over the plays %.3f, the seasons %.3f, 2 ft %+.3f %+.3f\n     %s'%(l,q['t'][0],q['plays'],q['season'],q['up'],q['dn'],say(q)))
q=Q['all']; print('how sure he must be by who has it (d0 pitcher, d1 first, d2 second, d3 third, d4 short) and his error j are the fit\'s own, above'); pd.to_pickle(Q,'/root/w/Q641.pkl')
print('\nTHE WORST CELLS of the fit: who, band, plays, what is, what the fit says (held, went, thrown at safe, out)'); n=q['n']; T=n.sum(1,keepdims=True); z=((n-T*q['q'])**2/np.maximum(T*q['q'],.5)).sum(1)
for k in np.argsort(-z)[:8]: print('  ',('pitcher','first','second','third','short')[q['U'][k]//100],q['U'][k]%100,int(T[k,0]),(100*n[k]/T[k]).round(1),(100*q['q'][k]).round(1))
