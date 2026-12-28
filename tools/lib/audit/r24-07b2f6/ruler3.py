# 7b2f6d (579): (a) does Savant's distance mean the same on a ball he had and on one that got by; (b) how far aside he stops half; (c) ours against ours: what the 15 ft cells alone make; (d) hits at 98 mph up the fielder table lacks, by direction.   python3 -W ignore ruler3.py ARM-3 [YEARS=2026]
from ruler import *
jj=mlbplays(); jj=put(jj,[jj.sx+7,jj.sy-6.5,jj.ix+7,jj.iy-6.5],jj.ft,jj.way,1); jj['st']=1.-jj.thru; O_={n:(lambda d:d[d.way!='Back'])(our(g,1)) for n,g in G_.items()}
for o in O_.values(): o['st']=1.-o.thru
print(YR); print('(a) feet aside by the cells (mean) less Savant\'s distance, plays it calls Lateral, 85 up, by its distance; third short second; had / got by (error)')
m=mlb(1); m=m[m.way.str.startswith('Lat')&(m.ev>=85)&m.pos.isin([4,5,6])]; m['e']=np.where(m.way=='Lateral-1B',1,-1)*m.cells-m.ft
for a,b in ((5,8),(8,11),(11,14),(14,17),(17,20),(20,25)): x=m[(m.ft>=a)&(m.ft<b)]; h,o=x[x.hit==1].e,x[x.out==1].e; print('   %2d-%2d ft: had %+.1f (%.1f) n %d | got by %+.1f (%.1f) n %d'%(a,b,o.mean(),o.std()/len(o)**.5,len(o),h.mean(),h.std()/len(h)**.5,len(h)))
print('(b) feet aside at which he stops half (a straight-line logistic in feet, 2.5 ft up; error: MLB by fielders drawn again)')
def half(x,s,w=None):
    f=s*x.own.values; k=(f>=2.5)&(f<30); f=f[k]; y=x.st.values[k]; w=np.ones(k.sum()) if w is None else x.w.values[k]; z=lambda q:np.sum(w*(np.logaddexp(0,q[0]-f*q[1])-y*(q[0]-f*q[1]))); q=minimize(z,[3.,.25],method='Nelder-Mead').x; return q[0]/q[1]
for p in (5,6,4):
    for s in (1,-1):
        for e in MP:
            c=lambda d:d[(d.pos==p)&(d.ev>=e[0])&(d.ev<e[1])]; x=c(jj); ids=x.id.unique(); by={i:g for i,g in x.groupby('id')}; B_=[half(pd.concat([by[i] for i in Rn.choice(ids,len(ids))]),s,1) for _ in range(40)]
            v=[half(x,s,1)]+[half(c(o),s) for o in O_.values()]; print('   %s to %-6s %d-%d: MLB %.1f (%.1f) | ours by direction %.1f, nearest %.1f'%(PN[p],{1:'right',-1:'left'}[s],*e,v[0],np.std(B_),v[1],v[2]))
print('(c) ours against ours, third baseman, 85 up, balls stopped of 100: exactly / by the cells; feet aside 0-5 5-10 10-15 15-20 20-27')
o=O_['by direction']; o=o[(o.pos==5)&(o.ev>=85)]; o['ds0']=np.degrees(np.arctan2(o.sx_,o.sy_)); o['deep0']=np.hypot(o.sx_,o.sy_)
for t,k0,k1 in [('all',o.st>-1,o.st>-1)]+[('v R, start %d to %d'%a,o.R&(o.ds0>=a[0])&(o.ds0<a[1]),o.R&(o.ds>=a[0])&(o.ds<a[1])) for a in ((-45,-38),(-38,-34),(-34,-28))]+[('depth %d to %d'%a,(o.deep0>=a[0])&(o.deep0<a[1]),(o.deep>=a[0])&(o.deep<a[1])) for a in ((100,114),(114,124),(124,140))]:
    for s,n in ((1,'hole'),(-1,'line')): f=lambda k,c:[100*o.st[k&(s*o[c]>=a)&(s*o[c]<b)].mean() for a,b in ((0,5),(5,10),(10,15),(15,20),(20,27))]; print('   %-22s %s %s / %s'%(t,n,s4(f(k0,'true')),s4(f(k1,'cells'))))
print('(d) hits, low balls 98 mph up: search file (not Denver, launch under 10) against the fielder table (all parks, not Back); by direction')
r=real(YR); r=r[(r.hit>0)&(r.ev>=98)&(r.how!='x' if 'how' in r else True)]; a=mlb(1); a=a[(a.hit==1)&(a.ev>=98)]; a['q']=np.degrees(np.arctan2(a.ix+7,a.iy-6.5)); E=np.arange(-45,46,5); 
r2=real(YR); r2=r2[r2.ev>=98]; a2=mlb(1); a2=a2[a2.ev>=98]; a2['q']=np.degrees(np.arctan2(a2.ix+7,a2.iy-6.5)); H=lambda d:np.histogram(d.q,E)[0]
print('   from    ',' '.join('%5d'%v for v in E[:-1])); print('   search  ',' '.join('%5d'%v for v in H(r)),len(r)); print('   table   ',' '.join('%5d'%v for v in H(a)),len(a)); print('   table of 100',' '.join('%4.0f'%v for v in 100*H(a)/H(r)),'all %.0f'%(100*len(a)/len(r)))
print('   outs, the same: search',(r2.out).sum(),'table',int(a2.out.sum()),'(search counts outs by an infielder: %d)'%((r2.out&r2.pos.between(3,6)).sum())); x=r2[r2.out&r2.pos.between(3,6)]; y=a2[a2.out==1]; print('   table of 100',' '.join('%4.0f'%v for v in 100*H(y)/np.maximum(H(x),1)))
