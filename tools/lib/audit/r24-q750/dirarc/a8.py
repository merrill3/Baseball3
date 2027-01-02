import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la)
a=m[m.ad.notna()&m.fair&~m.fterr&m.p2.notna()&m.ev.notna()&m.la.notna()&m.ad.between(-5,10)].copy(); a['sp']=a.p2; a['u']=a.la-a.aa; a['lar']=a.la
b=o[(o.route==6)&o.ad.between(-5,10)].copy(); b['sp']=b.p; b['u']=b.lar-b.aa
def med(q,ml): # median and error (MLB: batter bootstrap; ours: seasons)
    if len(q)<100: return np.nan,np.nan
    if ml:
        ids,inv=np.unique(q.who.values,return_inverse=True); r=np.random.default_rng(2); gi=[np.where(inv==i)[0] for i in range(len(ids))]; D=[]
        for _ in range(60): D.append(np.median(q.sp.values[np.concatenate([gi[j] for j in r.integers(0,len(ids),len(ids))])]))
        return q.sp.median(),np.std(D)
    return q.sp.median(),q.groupby('y').sp.median().std(ddof=1)/2
print('FAIR balls with the bat pointing -5 to +10 (few fouls there): median spray, MLB | ours | ours less MLB ; also mean bat direction (same cells)')
for t,cells in (('launch 25 up by exit speed',[((q.lar>=25)&(q.ev>=l)&(q.ev<h)) for q in (a,b) for l,h in ((60,85),(85,95),(95,100),(100,105),(105,130))]),('95 up by launch',[((q.ev>=95)&(q.lar>=l)&(q.lar<h)) for q in (a,b) for l,h in ((-10,10),(10,18),(18,25),(25,32),(32,40),(40,70))]),('95 up, launch 25 up, by undercut u',[((q.ev>=95)&(q.lar>=25)&(q.u>=l)&(q.u<h)) for q in (a,b) for l,h in ((0,12),(12,18),(18,24),(24,32),(32,70))]),('95 up, launch 25 up, by pitch side (out, mid, in)',[((q.ev>=95)&(q.lar>=25)&(np.digitize(q.ins,[-.304,.168])==s)) for q in (a,b) for s in range(3)]),('95 up, launch 25 up, by hand R, L',[((q.ev>=95)&(q.lar>=25)&(q.R==r)) for q in (a,b) for r in (True,False)]),('95 up, launch 25 up, by depth (under 28, 28-36, 36 up)',[((q.ev>=95)&(q.lar>=25)&(np.digitize(q.dep,[28,36])==s)) for q in (a,b) for s in range(3)])):
    n=len(cells)//2; print(' ',t)
    for j in range(n):
        x,y=a[cells[j]],b[cells[n+j]]; mx,my=med(x,True),med(y,False); print('    cell %d: n %6d %6d | %+5.1f (%.1f) | %+5.1f (%.1f) | %+5.1f | bat dir %.1f %.1f'%(j+1,len(x),len(y),*mx,*my,my[0]-mx[0],x.ad.mean(),y.ad.mean()))
