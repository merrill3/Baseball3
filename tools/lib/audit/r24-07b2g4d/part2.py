# 7b2g4d (737) part 2: the price by depth, ours beside MLB's, for each launch group; then one term at a time on the bench.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib737 import *
d=them(); o=us(); bips(o,d); c=cuts(d); o=o[~o.high].reset_index(drop=True); o['b']=band(o,c); d['b']=band(d,c); print('cuts, inches out',T(c))
# MLB less ours by depth, all touched, inch by inch (ends pooled), in bat speed and climb
kd,ko=np.clip(np.round(d.dep),5,50),np.clip(np.round(o.dep),5,50); mv=np.column_stack([ko.map(d[v].groupby(kd).mean()-o[v].groupby(ko).mean()).values for v in ('bs','aa')])
mv.astype('f4').tofile(W+'/mv737.f32'); q=o[NM].copy(); q['la']=o.la0; q.values.astype('f4').tofile(W+'/in737.f32'); subprocess.check_call(['node',HD+'/coll737.js',W+'/in737.f32',W+'/mv737.f32',W+'/out737.f32'])
N=json.load(open(W+'/out737.f32.names')); z=np.fromfile(W+'/out737.f32','f4').reshape(len(N),3,-1).astype(float); np.save(W+'/z737.npy',z)
print('MLB less ours at 15 20 25 30 35 40 45 inches: bat speed',T([mv[(ko==i).values,0][0] for i in range(15,50,5)],'%.1f'),'| climb',T([mv[(ko==i).values,1][0] for i in range(15,50,5)],'%.1f'))
def line(t): return ' | '.join('%.1f (%.1f) %.3f'%(a,b,l) for a,b,l,_ in t)
def miss(t,m): # deep (bands 2,3) and front (4,5) sides, each against its own six-band middle; ours less MLB's; share and lost
    f=lambda t,k:(np.array([x[k] for x in t])); r=[]
    for k in (0,2): a,b=f(t,k),f(m,k); a=a-a[1:5].mean(); b=b-b[1:5].mean(); g=a-b; r+=[2*g[1:3].mean(),g[0],g[5]]
    return r # slope (deep less front), deepest band, farthest band
for fo in (1,0):
    print('\n=== %s: share 95 up (error), mean lost; deepest first'%('FAIR' if fo else 'FAIR AND FOUL, tracked'))
    for lo,hi,n in LG:
        D=d[(d.la>=lo)&(d.la<hi)&(d.fair|(fo==0))]; O=o[(o.la>=lo)&(o.la<hi)&(o.fair|(fo==0))]; M=table(D.ev.values,D.lost.values,D.b.values,D.y.values); U=table(O.ev.values,O.lost.values,O.b.values,O.y.values)
        print(n); print('  MLB ',line(M)); print('  ours',line(U)); ms=miss(U,M); print('  ours less MLB, level taken out: slope %+.1f, deepest %+.1f, farthest %+.1f | lost %+.4f %+.4f %+.4f'%tuple(ms)); print('  share of balls by band, MLB',T([100*(D.b==j).mean() for j in range(6)]),'| ours',T([100*(O.b==j).mean() for j in range(6)]))
        if not fo: continue
        F=lambda x:x[(x.mph>=90)&x.ins.abs().lt(.5)]; a,b=F(D),F(O); ta,tb=[table(x.ev.values,x.lost.values,x.b.values,x.y.values) for x in (a,b)]; print('  90 mph up, within .5 foot of the middle: MLB',T([x[0] for x in ta]),'ours',T([x[0] for x in tb]),'slope %+.1f'%miss(tb,ta)[0])
        for i,v in enumerate(N):
            la,ev,lo_=z[i]; r=np.round(la); k=((r>=lo)&(r<hi)&o.fair.values&(np.abs(la)<90)); t=table(ev[k],np.clip(lo_[k],0,.7),o.b.values[k],o.y.values[k]); k2=((o.la>=lo)&(o.la<hi)&o.fair).values; t2=table(ev[k2],np.clip(lo_[k2],0,.7),o.b.values[k2],o.y.values[k2])
            s,s2=miss(t,M),miss(t2,M); print('    %-14s'%v,T([x[0] for x in t]),'| lost',T([x[2] for x in t],'%.3f'),'| slope %+.1f (%+.0f%%) deepest %+.1f far %+.1f | same balls: slope %+.1f'%(s[0],100*(s[0]-ms[0])/ms[0],s[1],s[2],s2[0]))
