# 7b2u5 part 3: our race, piece by piece, from the tries themselves (rec663.js), the arm `who` (r7), seeds 675 to 678.   python3 -I -W ignore part3.py > out/part3.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u3']
from lib661 import *; from scipy.stats import norm
C='base r p c left out n delivery flight xfer throw tag cover tFlat tRun arm lead jump speed velo ext'.split()
D=pd.concat([pd.read_csv('/root/w/r663/r7-%d.rc'%s,sep='\t',header=None,names=C).assign(y=s) for s in (675,676,677,678)]); D['pop']=D.xfer+D.throw
run=lambda t,v:np.where(t<=v/20,10*t*t,v*v/40+v*(t-v/20))
D['ball']=np.maximum(D.delivery+D.flight+D['pop'],D.cover); D['m']=D.ball+D.tag-D.tRun; LUCK=.088
def logit(d,c,w=None):   # one row a try
    V=np.column_stack([np.ones(len(d))]+[d[k]-d[k].mean() for k in c]); z,_,_,se=bn(d.out,np.ones(len(d)),V,.2,False); return z,se
for b in (1,2):
    d=D[D.base==b].reset_index(drop=True); m0=d.out.mean(); pt=lambda x:100*x*m0*(1-m0); d['feet']=(12,18)[b-1]+d.lead+(3,7)[b-1]+run(1.05-d.jump,d.speed); den=norm.pdf(norm.ppf(1-m0))
    print('\n==== TARGET %s: tries %d, out of 100 %.1f; by season %s'%(('2B','3B')[b-1],len(d),100*m0,' '.join('%.1f'%(100*x) for x in d.groupby('y').out.mean())))
    g=d.groupby(['c','y']).agg(t=('out','size'),n_cs=('out','sum'),pop=('pop','mean')).reset_index(); V=np.column_stack([np.ones(len(g)),g['pop']-np.average(g['pop'],weights=g.t)]); z,s,_,se=bn(g.n_cs,g.t,V,.2); print('   by catcher-season, as part 2: a tenth of a second slower %+.3f (%.3f) log odds = %+.1f points (%.1f); by season %s'%(z[1]/10,se[1]/10,pt(z[1]/10),pt(se[1]/10),' '.join('%+.1f'%pt(bn(q.n_cs,q.t,np.column_stack([np.ones(len(q)),q['pop']-q['pop'].mean()]),.2,False)[0][1]/10) for _,q in g.groupby('y'))))
    ct=(z[1],se[1]); lo=g.sort_values('pop'); i=np.minimum((lo.t.cumsum()/lo.t.sum()*5).astype(int),4); print('   fifths of his time, quick to slow: '+' | '.join('%.1f at %.2f s'%(100*lo.n_cs[i==j].sum()/lo.t[i==j].sum(),np.average(lo['pop'][i==j],weights=lo.t[i==j])) for j in range(5)))
    r=d.groupby(['r','y']).agg(t=('out','size'),n_cs=('out','sum'),f=('feet','mean'),v=('speed','mean')).reset_index(); z,s,_,se=bn(r.n_cs,r.t,np.column_stack([np.ones(len(r)),r.v-27.5,r.f-np.average(r.f,weights=r.t)]),.2); print('   a foot at release, by runner-season, speed held: %+.3f (%.3f) log odds = %+.1f points (%.1f); so a foot stands for %.3f s of the catcher\'s time'%(z[2],se[2],pt(z[2]),pt(se[2]),z[2]/ct[0]))
    print('   the race\'s whole spread as part 2 works it out: from the catcher %.2f s (%.2f to %.2f); from a foot at 28 ft/s %.2f s (%.2f to %.2f)'%tuple(den/abs(x)*100 for x in (pt(ct[0]),pt(abs(ct[0])+ct[1]),pt(abs(ct[0])-ct[1]),pt(z[2])*28,pt(abs(z[2])+se[2])*28,pt(abs(z[2])-se[2])*28)))
    print('   what it is by the numbers: the margin\'s own sd over tries %.3f s, luck %.3f and the close play\'s curve %.3f: whole %.3f s'%(d.m.std(),LUCK,.07*np.pi/3**.5,(d.m.var()+LUCK**2+(.07*np.pi/3**.5)**2)**.5))
    print('   pieces, s: 10 50 90 over tries, sd over tries | between players (seasons of 10 tries or more; 3 for third): 10 50 90, sd | within a player, sd')
    for l,k,who in (('delivery','delivery','p'),('the pitch\'s flight','flight','p'),('exchange (xfer)','xfer','c'),('the throw','throw','c'),('catcher\'s time (pop)','pop','c'),('tag','tag','c'),('runner, first move to base','tRun','r'),('the margin','m','r')):
        a=d.groupby([who,'y'])[k].agg(['mean','size','var']); a=a[a['size']>=(10 if b==1 else 3)]; print('      %-27s %s, %.3f | %s, %.3f | %.3f'%(l,pc(d[k],'%.3f'),d[k].std(),pc(a['mean'],'%.3f'),a['mean'].std(),np.average(a['var'],weights=a['size'])**.5))
    a=d.groupby(['p','y']).agg(f=('flight','mean'),v=('velo','mean'),t=('out','size')); a=a[a.t>=(5 if b==1 else 3)]; print('   what a pitcher can change today: his fastball\'s flight alone; 10th to 90th pitcher %.3f s; the cover man was later than the throw on %.1f of 100 tries'%(np.subtract(*np.percentile(a.f,[90,10])),100*(d.cover>d.delivery+d.flight+d['pop']).mean()))
