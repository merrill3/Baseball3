import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v35/hands")
from lib import *
a,d=load(); t=np.percentile(d.ins,[100/3,200/3]); d['side']=np.digitize(d.ins,t); L=(('low',low(d)),('10-25',mid(d)))
print('ALL POST (chosen after the first results). untracked of 100 among balls 95 up, by year:',T([100*(1-g.trk[g.ev>=95].mean()) for _,g in a.groupby('y')],'%.1f'),'| under 85:',T([100*(1-g.trk[g.ev<85].mean()) for _,g in a.groupby('y')],'%.1f'))
def s1(g,x): # slope of lost on x, cells held, batter-clustered
    b,s=fit(np.column_stack([x]),g.lost.values,[cells(g)],g.who.values); return b[0],s[0]
for nm,q in L:
    g=q[q.b.isin([1,2])]
    print(nm,'bands 2+3, lost per 3 in nearer body, cells held, by intercept_x range: '+' | '.join('%s %+.4f (%.4f) n %d'%((w,)+s1(x,-x.ix.values/3)+(len(x),)) for w,x in (('under 30',g[g.ix<30]),('30-36',g[(g.ix>=30)&(g.ix<36)]),('36-42',g[(g.ix>=36)&(g.ix<42)]),('42 up',g[g.ix>=42]))))
    print(nm,'  same on inside-tercile pitches only: %+.4f (%.4f) n %d | outside tercile only: %+.4f (%.4f)'%(s1(g[g.side==2],-g[g.side==2].ix.values/3)+(int((g.side==2).sum()),)+s1(g[g.side==0],-g[g.side==0].ix.values/3)))
    for w,x in (('ix 32-38 (the answer\'s "optimal")',q[q.ix.between(32,38)]),('ix 38-44',q[q.ix.between(38,44)]),('ix 26-32',q[q.ix.between(26,32)])):
        b,s=b23(x); bl,sl=b23(x,'lost'); print(nm,'  %-34s bands 1, 2+3, 5, 6 less 4: %s (err %s) | lost x100 2+3: %+.2f (%.2f) | n %d'%(w,T(b),T(s,'%.1f'),100*bl[1],100*sl[1],len(x)))
    # loss at each band's own best intercept_x: quadratic in ix within cells, by band
    out=[]
    for j in range(6):
        x=q[(q.b==j)&q.ix.between(27,48)]; Z=dm(np.column_stack([x.ix.values,x.ix.values**2,x.lost.values]),[cells(x)]); m=np.array([x.ix.mean(),(x.ix**2).mean(),x.lost.mean()]); bb=np.linalg.lstsq(Z[:,:2],Z[:,2],rcond=None)[0]; x0=-bb[0]/(2*bb[1]); c0=m[2]-bb[0]*m[0]-bb[1]*m[1]; out.append((x0,c0+bb[0]*x0+bb[1]*x0**2,bb[1]*9))
    print(nm,'  best intercept_x by band (quadratic, cells held, ix 27-48):',T([o[0] for o in out],'%.1f'),'| mean lost there',T([o[1] for o in out],'%.3f'),'| curvature, lost per (3 in)^2',T([o[2] for o in out],'%.4f'))
    r=[b23(g2,extra=[np.round(g2.aa/5)]) for g2 in (q,q[q.side==2],q[q.side==0])]; print(nm,'  climb held too (5 deg cells): bands 2+3 less 4: all %+.1f (%.1f) | in %+.1f (%.1f) | out %+.1f (%.1f)'%(r[0][0][1],r[0][1][1],r[1][0][1],r[1][1][1],r[2][0][1],r[2][1][1]))
    bs=q.groupby(['side','b']).bs.mean().unstack(); print(nm,'  mean bat speed by band, out | in:',T(bs.loc[0],'%.1f'),'|',T(bs.loc[2],'%.1f'))
