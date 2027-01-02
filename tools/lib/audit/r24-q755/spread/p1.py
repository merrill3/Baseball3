import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/spread'); from common import *
m,o=mlb(),ours()
F=lambda a:' '.join('%6.2f'%x for x in a)
def run(M,U,touched,label,subs=None,quiet=False):
    if touched: M=M[(M.res>0)&M.dep.notna()].reset_index(drop=True); U=U[(U.res>0)&U.dep.notna()].reset_index(drop=True)
    cf=c_touch if touched else c_all; cm,cu=cf(M),cf(U); w,ha,hb=mixw(cm,cu,100 if touched else 30)
    a=spread(M.d.values,cm,w); b=spread(U.d.values,cu,w)
    if not quiet: print('%-46s cells %d hold %.1f %.1f | MLB %s | ours %s | ours/MLB %+.1f'%(label,len(w),ha,hb,F(a),F(b),100*(b[0]/a[0]-1)))
    return M,U,cm,cu,w,a,b
M0=own(m); U0=own(o)
print('units MLB',M0.unit.nunique(),'ours',U0.unit.nunique(),'rows',len(M0),len(U0))
for touched in (True,False):
    print('\n====','TOUCHED' if touched else 'ALL SWINGS','(SD, 10 25 50 75 90)')
    M,U,cm,cu,w,a,b=run(M0,U0,touched,'as recorded, floor 50')
    for y in (2024,2025,2026): print('  MLB',y,'%.2f'%spread(M.d.values,cm,w,(M.y==y).values)[0])
    for y in (631,632,633,634): print('  ours',y,'%.2f'%spread(U.d.values,cu,w,(U.y==y).values)[0])
    for nz in (1.0,1.5):
        for sd in (11,12):
            Un=own(o,noise=nz,seed=sd); Un=Un[(Un.res>0)&Un.dep.notna()].reset_index(drop=True) if touched else Un; cn=(c_touch if touched else c_all)(Un)
            print('  ours + noise %.1f (seed %d): %s'%(nz,sd,F(spread(Un.d.values,cn,w))))
    run(own(m,0),own(o,0),touched,'no floor (own mix)')
    Mn,Un=own(m,0),own(o,0)
    if touched: Mn=Mn[(Mn.res>0)&Mn.dep.notna()]; Un=Un[(Un.res>0)&Un.dep.notna()]
    cf=c_touch if touched else c_all; print('  no floor, the floor-50 mix: MLB %s | ours %s'%(F(spread(Mn.d.values,cf(Mn),w)),F(spread(Un.d.values,cf(Un),w))))
    for fl in (55,60): run(own(m,fl),own(o,fl),touched,'floor %d'%fl)
    for fl in (50,55,60):
        for nz in (1.0,1.5):
            run(own(m,fl),own(o,fl,noise=nz),touched,'floor %d, ours + %.1f'%(fl,nz))
    ms=m.assign(us=m.unit*10+(m.y-2024)); run(own(ms,unit='us'),U0,touched,'MLB own mean by season')
    run(own(ms,unit='us'),own(o,noise=1.0),touched,'MLB own mean by season, ours +1.0')
    run(own(m,least=500),own(o,least=500),touched,'hitters of 500+ swings only')
    run(own(m,least=500),own(o,least=500,noise=1.0),touched,'hitters of 500+ swings, ours +1.0')
    run(own(ms,unit='us',least=500),own(o,least=500),touched,'MLB by season, 500+ swings a season both')
    if touched:
        for k,nm in enumerate(('fastballs','breaking','off-speed')):
            print('  %-10s MLB %.2f ours %.2f'%(nm,spread(M.d.values,cm,w,(M.kind==k).values)[0],spread(U.d.values,cu,w,(U.kind==k).values)[0]),end=' ')
            for nz in (1.0,1.5):
                Un=own(o,noise=nz); Un=Un[(Un.res>0)&Un.dep.notna()].reset_index(drop=True); print('+%.1f: %.2f'%(nz,spread(Un.d.values,c_touch(Un),w,(Un.kind==k).values)[0]),end=' ')
            print()
        for nm,sm,su in (('under two',(M.st<2).values,(U.st<2).values),('two',(M.st>=2).values,(U.st>=2).values)): print('  %-10s MLB %.2f ours %.2f'%(nm,spread(M.d.values,cm,w,sm)[0],spread(U.d.values,cu,w,su)[0]))
# swings a hitter
for nm,q in (('MLB',M0),('ours',U0)):
    n=q.groupby('unit').size(); nt=q[(q.res>0)&q.dep.notna()].groupby('unit').size()
    print(nm,'units',len(n),'swings a unit: 10th %.0f 25th %.0f median %.0f mean %.0f 75th %.0f 90th %.0f | swing-weighted median %.0f | touched a unit median %.0f | share of swings from units 500+: %.1f | mean of 1/n swing-weighted: %.5f'%(*np.percentile(n,[10,25,50]),n.mean(),*np.percentile(n,[75,90]),np.median(q.nu),nt.median(),100*(q.nu>=500).mean(),(1/q.nu).mean()))
ms=m.assign(us=m.unit*10+(m.y-2024)); q=own(ms,unit='us'); n=q.groupby('us').size(); print('MLB by season units',len(n),'median %.0f mean %.0f swing-weighted median %.0f'%(n.median(),n.mean(),np.median(q.nu)))
print('under 50 mph of 100: MLB misses %.1f touched %.1f ; ours misses %.1f touched %.1f'%(100*(m.bs[m.res==0]<50).sum()/m.bs[m.res==0].notna().sum(),100*(m.bs[m.res>0]<50).sum()/m.bs[m.res>0].notna().sum(),100*(o.bs[o.res==0]<50).mean(),100*(o.bs[o.res>0]<50).mean()))
