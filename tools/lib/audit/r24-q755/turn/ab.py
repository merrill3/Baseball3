import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/turn')
from lib import *
ST=np.arange(-8,9,2)
def ln(n,a,f='%6.1f'): print('  %-30s'%n,' '.join(f%x for x in a))
m,o=load('mlb'),load('ours')
M,U=prep(own(m)),prep(own(o)); print('touched, |d|<=9: MLB',len(M),'ours',len(U))
ln('step',ST,'%+6d')
for n,q in (('MLB',M),('ours',U)):
    w,cov=wts(q,M); ln(n+' mix covered',100*cov)
    foul=q.res.values==1; la=q.la.values
    ln(n+' fair',share(q,w,q.res.values==2)); ln(n+' foul 25 up',share(q,w,foul&(la>=25)))
    ln(n+' foul 25-50',share(q,w,foul&(la>=25)&(la<50))); ln(n+' foul 50 up',share(q,w,foul&(la>=50)))
    ln(n+' foul <-20',share(q,w,foul&(la<-20))); ln(n+' foul -20..25',share(q,w,foul&(la>=-20)&(la<25))); ln(n+' foul unread',share(q,w,foul&np.isnan(la)))
    fr=share(q,w,q.res.values==2)/(100-share(q,w,foul&np.isnan(la)))*100; ln(n+' fair of read',fr)
    if n=='MLB':
        for y in (2024,2025,2026):
            x=q[q.y.values==y].reset_index(drop=True); wy=wts(x,M)[0]; ln('  %d fair'%y,share(x,wy,x.res.values==2)); ln('  %d foul 25 up'%y,share(x,wy,(x.res.values==1)&(x.la.values>=25)))
print('\nslopes of the fair share, points a mph, |d|<=6')
for n,q0 in (('MLB',m),('ours',o)):
    q=prep(own(q0,lim=10)); i=np.abs(q.d.values)<=6; x=q.d.values[i]; y=100.*(q.res.values[i]==2); c=q.c.values[i]
    print('  ',n,'raw %+.2f  same depth (kind x 3in x strikes) %+.2f'%(fe_slope(x,y,c*0),fe_slope(x,y,c)), end='')
    if n=='MLB': print('  by year',' '.join('%+.2f'%fe_slope(x[q.y.values[i]==t],y[q.y.values[i]==t],c[q.y.values[i]==t]) for t in (2024,2025,2026)))
    else: print()
print('\nB. the turn, all read balls')
ln('step',ST,'%+6d')
for n,q in (('MLB',M),('ours',U)):
    w=wts(q,M)[0]; t=tstats(q,w)
    ln(n+' n',[t[j]['n'] for j in range(9)],'%6d'); ln(n+' SD',[t[j]['sd'] for j in range(9)]); ln(n+' mean',[t[j]['mean'] for j in range(9)])
    for i,p in ((0,10),(2,50),(4,90)): ln(n+' %dth'%p,[t[j]['p'][i] for j in range(9)],'%6.0f')
    print('   %s SD(+4)/SD(-4) = %.3f ; mean -4 %.1f, +4 %.1f'%(n,t[6]['sd']/t[2]['sd'],t[2]['mean'],t[6]['mean']))
    # weights made on read balls only (my variant)
    r=q[np.isfinite(q.u.values)].reset_index(drop=True); t2=tstats(r,wts(r,M[np.isfinite(M.u.values)])[0]); print('   variant, mix of read balls only: ratio %.3f (%.1f to %.1f); mean %.1f to %.1f'%(t2[6]['sd']/t2[2]['sd'],t2[2]['sd'],t2[6]['sd'],t2[2]['mean'],t2[6]['mean']))
    for y in sorted(q.y.unique()):
        x=q[q.y.values==y].reset_index(drop=True); t=tstats(x,wts(x,M)[0]); print('   %s %d ratio %.3f (%.1f to %.1f) mean %.1f to %.1f'%(n,y,t[6]['sd']/t[2]['sd'],t[2]['sd'],t[6]['sd'],t[2]['mean'],t[6]['mean']))
