# 7b2u11, added after rows were seen: our tries counted so that their distances are spread as MLB's (on paper, not an arm).   python3 -W ignore far673.py > out/far673.txt
from mlb673 import *
def wwithin(k,w,y):
    g=k.g.values; W=np.bincount(g,w); dm=lambda x:x-(np.bincount(g,w*x)/np.maximum(W,1e-9))[g]; X=np.column_stack([dm(k.d.values),dm(k.sp.values)]); return 100*np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T@dm(k[y].values*1.))[0]
if __name__=='__main__':
    k=used(mlbtries()); nd=k[k.is_sba_delayed==0]; O=ourtries(); dl=k[k.is_sba_delayed==1]
    for nm,x,y in (('MLB, every try',k.d,k.start_distance_to_target),('MLB, no delayed',nd.d,nd.start_distance_to_target),('ours',O.d,87.75-O.T2)): print('%-16s feet to go at the catch: mean %.2f sd %.2f, 5 10 25 50 75 90 95 99: %s | at release: mean %.2f sd %.2f, %s'%(nm,x.mean(),x.std(),pcs(x,(5,10,25,50,75,90,95,99),'%.1f'),y.mean(),y.std(),pcs(y,(5,10,50,90,95),'%.1f')))
    print('  delayed: %d tries, mean %.1f ft to go, caught %.0f of 100; ran between release and catch %.1f ft (the rest %.1f)'%(len(dl),dl.d.mean(),100*dl.out.mean(),(dl.start_distance_to_target-dl.d).mean(),(nd.start_distance_to_target-nd.d).mean()))
    for nm,x in (('MLB, every try',k),('MLB, no delayed',nd)): print('  %-16s sd of feet gained from the primary lead to release, by try: %.2f'%(nm,(90-x.start_distance_to_target-0).std()),'; lead read as %.1f to %.1f'%tuple(np.percentile(x.r_primary_lead,[10,90])),'; share 6 ft or more behind the mean %.1f of 100'%(100*(x.d-x.d.mean()>=6).mean()))
    print('  ours: share 6 ft or more behind the mean %.1f of 100; 6 or more ahead %.1f (MLB, no delayed %.1f)'%(100*(O.d-O.d.mean()>=6).mean(),100*(O.d-O.d.mean()<=-6).mean(),100*(nd.d-nd.d.mean()<=-6).mean()))
    m0=O.d.mean(); E=np.arange(-14.5,15,1.); one_=np.ones(len(O))
    def wt(M,shift):    # weights by one-foot steps
        a=np.histogram(np.clip(M.d-shift,-14,14),E)[0]/len(M); b=np.histogram(np.clip(O.d-m0,-14,14),E)[0]/len(O); return (a/np.maximum(b,1e-9))[np.clip(np.digitize(np.clip(O.d-m0,-14,14),E)-1,0,len(E)-2)]
    print('ours, on each try\'s chance, tries counted to MLB\'s distances:')
    lin=np.where(np.abs(O.d-m0)<6,1.,0.)
    for nm,w in (('as played',one_),("MLB's spread, no delayed, about our own mean",wt(nd,nd.d.mean())),("MLB's spread, every try, about our own mean",wt(k,k.d.mean())),('the tries 6 ft or more behind left out',np.where(O.d-m0<6,1.,0.)),('half of them',np.where(O.d-m0<6,1.,.5))):
        r=row(O,'pout',w=w); q=row(O,'out',w=w); p=np.average(O.pout,weights=w); z=np.average((O.d-np.average(O.d,weights=w))**2,weights=w)**.5; print('  %-44s caught %.1f, sd of feet %.2f | row %.2f, tenth %.2f, foot for a tenth of 10.2: %.2f | between tries %.2f | on outs: row %.2f, tenth %.2f'%(nm,100*p,z,r[0],r[2],r[0]*10.2/r[2],wwithin(O,w,'pout'),q[0],q[2]))
    print('who is it: our tries 6 ft or more behind: seconds started late by this pitch\'s own jump, against the rest; chance out %.0f of 100; top speed %.1f against %.1f; share of all outs %.0f of 100'%(100*O.pout[O.d-m0>=6].mean(),O.v[O.d-m0>=6].mean(),O.v[O.d-m0<6].mean(),100*O.pout[O.d-m0>=6].sum()/O.pout.sum()))
