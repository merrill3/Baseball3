# attribution: why the report's 18.8 / 5.8 are smaller than the raw steps; by year; batters' mean depth; bat speed by step
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from core import *
m,o=get(); AT=(26.5,33.5,39.5); Nm,Ym=stats(m); No,Yo=stats(o); tm=Nm.sum(0)
def rform(g): # the report's form on non-overlapping bins from 12
    z=np.convolve(g,[.25,.5,.25],'same'); z[0],z[-1]=g[0],g[-1]; p=int(np.argmax(z)); x=12+3*p+1.5
    if 0<p<11: a,b,c=z[p-1:p+2]; x+=3*.5*(a-c)/(a-2*b+c) if a-2*b+c<0 else 0
    return np.array([x,12+3*p+1.5]+[z[p]-z[p+j] if 0<=p+j<12 else np.nan for j in (-4,-2,2,4)])
def rawf(g): p=int(np.argmax(g)); return np.array([12+3*p+1.5,12+3*p+1.5]+[g[p]-g[p+j] if 0<=p+j<12 else np.nan for j in (-4,-2,2,4)])
print('my held curve on the report\'s bins (12-15 ...), columns: best by parabola, centre of the bin losses are taken from, loss 12 deeper, 6 deeper, 6 farther, 12 farther')
for s in (2,1,0):
    ref=tm[s].sum(0)
    for n,N,Y in (('MLB ',Nm,Ym),('ours',No,Yo)):
        g=curve(N.sum(0)[s],Y.sum(0)[s],ref)[::3]; print('  %-8s %s report\'s form (smoothed): %s | same bins unsmoothed: %s'%(SN[s],n,' '.join('%5.1f'%x for x in rform(g)),' '.join('%5.1f'%x for x in rawf(g))))
print('\nMLB by year, held to MLB side cells, fixed reference: loss 12 deeper, 6 deeper, 6 farther, 12 farther')
for y in (2024,2025,2026):
    N,Y=stats(m,sel=m.y==y,G=Nm.shape[0]); print('  %d'%y,' | '.join('%s %s'%(SN[s],' '.join('%5.1f'%x for x in form(curve(N.sum(0)[s],Y.sum(0)[s],tm[s].sum(0)),at=AT[s])[2:])) for s in (2,1,0)))
print('ours by season:')
for i in range(4): print('  %d'%(631+i),' | '.join('%s %s'%(SN[s],' '.join('%5.1f'%x for x in form(curve(No[i][s],Yo[i][s],tm[s].sum(0)),at=AT[s])[2:])) for s in (2,1,0)))
for n,q in (('MLB',m),('ours',o)):
    c=q.who.value_counts(); k=q.who.map(c).values>=150; g=q[k].groupby('who'); mu=g.dep.mean(); w=g.dep.std(); n_=g.size()
    print('%s batters with 150+ touched: %d; SD of their mean depth %.2f in (sampling part %.2f); mean within-batter SD %.2f; SD of all %.2f'%(n,len(mu),mu.std(),np.sqrt((w**2/n_).mean()),w.mean(),q.dep.std()))
    for s in (2,1,0): print('   %-8s bat speed mean at ref-12, ref-6, ref, ref+6: %s | pitch speed %s | foul of 100 %s'%(SN[s],' '.join('%.1f'%q.bs[(q.side==s)&(np.abs(q.dep-AT[s]-d)<1.5)].mean() for d in (-12,-6,0,6)),' '.join('%.1f'%q.mph[(q.side==s)&(np.abs(q.dep-AT[s]-d)<1.5)].mean() for d in (-12,-6,0,6)),' '.join('%.0f'%(100*(~q.fair[(q.side==s)&(np.abs(q.dep-AT[s]-d)<1.5)]).mean()) for d in (-12,-6,0,6))))
