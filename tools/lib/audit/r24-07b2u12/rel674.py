# 7b2u12 part 1: where the spread at the catch comes from. One code for both sides; counts only, no names.   python3 -W ignore rel674.py > out/rel674.txt      ; writes out/mlb674.json (the fit's aims)
import sys,os; H4=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H4+'/../r24-07b2u11']
from lib673 import *; from mlb673 import used,onto
Q=(5,10,25,50,75,90,95)
def pq(x): x=np.asarray(x,float); return 'mean %.2f sd %.2f | %s | (90th-10th)/2.563 %.2f'%(x.mean(),x.std(),pcs(x,Q,'%.1f'),np.subtract(*np.percentile(x,[90,10]))/2.563)
def lists(delayed=False):       # MLB's tries: T2 feet off the base at release (the list's own field: checked below), d at the catch, cov between
    k=used(mlbtries()); k=k if delayed else onto(k[k.is_sba_delayed==0]); k=k.assign(T2=k.r_primary_lead); k['cov']=k.start_distance_to_target-k.d; return k
def oursT(arm='c4',S=ALL): k=ourtries(S,arm); return k.assign(cov=87.75-k.T2-k.d)
def part(k):                    # the numbers of 1.1 to 1.3
    r=lambda a,b:np.corrcoef(a,b)[0,1]; b=np.polyfit(k.T2,k.d,1)[0]; X=np.column_stack([np.ones(len(k)),k.T2,k.sp]); c=np.linalg.lstsq(X,k.d,rcond=None)[0]; e=k.d-X@c; return dict(rel=k.T2.std(),catch=k.d.std(),growth=k.d.std()/k.T2.std(),r_rel_cov=r(k.T2,k['cov']),cov=k['cov'].std(),slope=-b,slope_sp=-c[1],left=e.std())
def boot(k,n=200):              # errors: catcher-seasons drawn whole
    rng=np.random.default_rng(674); ix=list(k.groupby('g').indices.values()); a=k[['T2','d','cov','sp']]; o=[part(a.iloc[np.concatenate([ix[i] for i in rng.integers(0,len(ix),len(ix))])]) for _ in range(n)]; return {x:np.std([z[x] for z in o]) for x in o[0]}
def seasons(kind):              # MLB's season tables: n tries, lead T1, gain TG, feet at release T2 on tries
    a=tab(kind,'2B'); a['n']=a.n_sb+a.n_cs; return a[(a.n>0)&a.TG.notna()][['id','y','n','T1','TG','T2']]
def ourseasons(k,c): return k.groupby(['y',c]).agg(n=('out','size'),T1=('lead','mean'),TG=('gain','mean'),T2=('T2','mean')).reset_index()
def total(a):                   # a try's whole variance from season means: between and within added; the covariance from the three
    v={c:sum(z*z for z in noise(a[c],a.n)) for c in ('T1','TG','T2')}; cv=(v['T2']-v['T1']-v['TG'])/2; return v['T1']**.5,v['TG']**.5,v['T2']**.5,cv/(v['T1']*v['TG'])**.5
def one(a): a=a[a.n==1]; return len(a),a.T1.std(),a.TG.std(),a.T2.std(),np.corrcoef(a.T1,a.TG)[0,1]
def wsum(x): return dict(sdd=float(x.std()),d10=float(np.percentile(x,10)-x.mean()),d90=float(np.percentile(x,90)-x.mean()))
if __name__=='__main__':
    M=lists(); A=lists(True); O=oursT(); L=mlbtries()
    print("tries: MLB %d without delayed steals (%d with), ours %d. Delayed: Savant's own flag on the try"%(len(M),len(A),len(O)))
    for kind,c in (('run','r'),('pit','p')):      # what the list's 'primary lead' is: each season's mean against the season table
        z=L.assign(id=L[c]) if kind=='run' else None
        if z is None: continue
        j=z.groupby(['id','y']).agg(m=('r_primary_lead','mean'),q=('out','size')).reset_index().merge(seasons(kind),on=['id','y']); j=j[j.q==j.n]; print("the list's lead field against the runner-season table, %d seasons with every try listed: less T1 (lead) median %.2f, less T2 (feet at release) median %.2f, within .1 ft in %d; field plus start distance: sd %.3f, mean %.2f"%(len(j),(j.m-j.T1).median(),(j.m-j.T2).median(),((j.m-j.T2).abs()<.1).sum(),(L.r_primary_lead+L.start_distance_to_target).std(),(L.r_primary_lead+L.start_distance_to_target).mean()))
    print('\nEVERY TRY')
    for nm,k in (('MLB',M),('MLB, delayed in',A),('ours',O)):
        print(' '+nm); [print('   %-28s %s'%(t,pq(k[c]))) for t,c in (('feet off the base at release','T2'),('feet covered, release-catch','cov'),('feet to go at the catch','d'))]
    print('   ours only: lead %s\n              gain %s\n              r of lead and gain %.2f'%(pq(O.lead),pq(O.gain),np.corrcoef(O.lead,O.gain)[0,1]))
    P={n:(part(k),boot(k)) for n,k in (('MLB',M),('MLB, delayed in',A),('ours',O))}; print('\nFROM RELEASE TO THE CATCH (error)')
    for x,t in (('rel','sd at release'),('catch','sd at the catch'),('growth','catch over release'),('cov','sd of feet covered'),('r_rel_cov','r, feet at release and covered'),('slope','feet to go lost a foot at release'),('slope_sp','  the same, speed held'),('left','feet to go left over from the two, sd')): print('  %-40s'%t+' | '.join('%s %.3f (%.3f)'%(n,p[x],e[x]) for n,(p,e) in P.items()))
    print('  ours: speed at the catch over speed at release %.3f'%(O.vc/(O.v*np.exp(0)*(1-np.exp(-(O.t0-O.fl)/TAU)))).mean())
    print("\nLEAD AND GAIN APART (season tables: MLB's lists don't split them; delayed steals can't be left out). sd of a try: lead, gain, feet at release; r of lead and gain")
    for nm,a,b in (('runner-seasons',seasons('run'),ourseasons(O,'r')),('pitcher-seasons',seasons('pit'),ourseasons(O,'p'))):
        for side,q in (('MLB',a),('ours',b)): print('  %-16s %-5s one-try seasons (%d): %.2f %.2f %.2f, r %.2f | from all season means: %.2f %.2f %.2f, r %.2f'%(nm,side,*one(q),*total(q)))
    # one-try runner-seasons tied to the list: lead, gain and the catch on the same try, delayed out
    a=seasons('run'); a=a[a.n==1]; j=M.assign(id=M.r).merge(a[['id','y','T1','TG']],on=['id','y']); b=ourseasons(O,'r'); q=O.merge(b[b.n==1][['y','r']],on=['y','r'])
    for side,x,y,g in (('MLB',j,j.T1,j.TG),('ours',q,q.lead,q.gain)): print('  the same try, delayed out, %-4s (%d): lead %.2f, gain %.2f, feet at release %.2f, feet to go %.2f; r lead-gain %.2f, gain-feet to go %.2f, lead-feet to go %.2f'%(side,len(x),y.std(),g.std(),x.T2.std(),x.d.std(),np.corrcoef(y,g)[0,1],np.corrcoef(g,x.d)[0,1],np.corrcoef(y,x.d)[0,1]))
    h={n:noise(a[a.n>=1].TG,a[a.n>=1].n)[0] for n,a in (('MLB',seasons('pit')),('ours',ourseasons(O,'p')))}; f=lambda k:lasting(pd.factorize(k.p)[0],k.T2.values,np.ones(len(k))); print("\npitchers' lasting spread: gain, season means less luck: MLB %.2f, ours %.2f; ours by lasting() %.2f | feet at release, lasting(): MLB %.2f, ours %.2f"%(h['MLB'],h['ours'],lasting(pitnum(O),O.gain.values,np.ones(len(O))),f(M),f(O)))
    json.dump(dict(wsum(M.d),hold=.95,hold_noise=float(h['MLB']),rel=float(M.T2.std())),open(H4+'/out/mlb674.json','w')); print('the fit\'s aims at the catch (from the mean): MLB %s | ours %s'%(wsum(M.d),wsum(O.d)))
