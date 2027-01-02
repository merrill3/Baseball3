import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from load import *
m=mlb(); F=['ad','aa','bs','ins','la','ev','dep','mph']; m=m[m[F].notna().all(axis=1)].reset_index(drop=True); o=ours()
SC=[-.304,.168]; SN=('outside','middle','inside')
for q in (m,o): q['side']=np.digitize(q.ins,SC)
def st(x): p=np.percentile(x,[10,50,90]); return '%6.1f %5.1f | %6.1f %6.1f %6.1f'%(x.mean(),x.std(),*p)
print('n by side  MLB',[int((m.side==s).sum()) for s in range(3)],'ours',[int((o.side==s).sum()) for s in range(3)])
print('foul share by side MLB',[round(100*(~m.fair[m.side==s]).mean(),1) for s in range(3)],'ours',[round(100*(~o.fair[o.side==s]).mean(),1) for s in range(3)])
for v in ('bs','mph','dep','la','ev','ins','aa'):
    print('==',v,'(mean sd | p10 p50 p90)')
    for s in (2,1,0):
        for n,q in (('MLB ',m),('ours',o)):
            x=q[v][q.side==s].values*(12 if v=='ins' else 1); print('  %-8s %s all %s | fair %s | foul %s'%(SN[s],n,st(x),st(x[q.fair[q.side==s].values]),st(x[~q.fair[q.side==s].values])))
print('share of balls outside 12..48 inches depth: MLB',[round(100*(~m.dep[m.side==s].between(12,48)).mean(),1) for s in range(3)],'ours',[round(100*(~o.dep[o.side==s].between(12,48)).mean(),1) for s in range(3)])
print('ours evw (as recorded) mean sd by side all:',[st(o.evw[o.side==s].values) for s in (2,1,0)])
# bs against depth: slope and mean bs by 6-inch bins
for s in (2,1,0):
    for n,q in (('MLB ',m),('ours',o)):
        g=q[(q.side==s)&q.dep.between(12,48)]; k=((g.dep-12)//6).astype(int); print('  bs mean by 6in depth bin %-8s %s'%(SN[s],n),g.bs.groupby(k).mean().round(1).values,'sd in bin',g.bs.groupby(k).std().round(1).values,'corr(bs,dep) %.2f'%np.corrcoef(g.bs,g.dep)[0,1])
print('batters MLB',m.who.nunique(),'ours',o.who.nunique(),'| MLB bs<60 share %.1f ours %.1f'%(100*(m.bs<60).mean(),100*(o.bs<60).mean()))
