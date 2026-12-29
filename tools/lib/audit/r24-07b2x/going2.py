# 7b2x part 4, item 2 again, ball by ball: the marked runner (">") by time in the air and by base; is the mark whole; and the runner who isn't marked, beside ours who isn't stealing.   python3 -I -W ignore going2.py > out/going2.txt
import pandas as pd,numpy as np
a=pd.read_pickle('/root/w/d644.pkl'); a['g']=a.kind+np.where(a.of,' OF',' INF'); a['full']=(a.balls==3)&(a.strikes==2); o=pd.read_pickle('/root/w/o644.pkl')
def s(q,b): d=int(q['d%d'%b].sum()); n=len(q); p=d/max(n,1); return '%d of %d, %.1f (%.1f)'%(d,n,100*p,100*np.sqrt(max(p*(1-p),1/max(n,1)**2)/max(n,1)))
A=a[a.on1]; print('running on caught balls, man on first, under two out: MLB %.2f of 100 (%s), ours %.2f'%(100*A.go.mean(),(100*A.groupby('y').go.mean()).round(2).to_dict(),100*o[o.b==1].going.mean()))
Z=a[a.on2&~a.on1]; print('man on second alone: MLB %.2f, ours %.2f'%(100*Z.go.mean(),100*o[(o.b==2)&(o.on1==0)].going.mean()))
print('\nmarked runner off first doubled off, of 100, by seconds in the air (MLB worked out; ours known)')
fl=~((~a.of)&(a.launch_angle<25)); G=a[a.on1&a.go&fl]; O=o[(o.b==1)&(o.going==1)&~((~o.of)&(o.la<25))]
for lo,hi in ((0,2.5),(2.5,3.5),(3.5,4.5),(4.5,5.5),(5.5,9)):
    q=O[(O.tc>=lo)&(O.tc<hi)]; print(' %.1f to %.1f s: MLB %s | ours %d of %d, %.0f'%(lo,hi,s(G[(G.air>=lo)&(G.air<hi)],1),q.out.sum(),len(q),100*q.out.mean() if len(q) else 0))
for b,m in ((1,a[a.on1]),(2,a[a.on2&~a.on1])):
    for g in ('liner INF','pop INF','liner OF','fly OF'): x=m[m.g==g]; print('off %d %-9s marked %s | not marked %s'%(b,g,s(x[x.go],b),s(x[~x.go],b)))
print('a season, MLB, off first: marked %.0f, not %.0f; ours stealing %.0f, not %.0f'%(A[A.go].d1.sum()/3,A[~A.go].d1.sum()/3,o[(o.b==1)&(o.going==1)].out.sum()/4,o[(o.b==1)&(o.going==0)].out.sum()/4))
print('\nis the mark whole? not marked, liner at an infielder, off first: full count, one out %s; other counts, one out %s'%(s(A[(A.g=='liner INF')&~A.go&A.full&(A.outs_when_up==1)],1),s(A[(A.g=='liner INF')&~A.go&~A.full&(A.outs_when_up==1)],1)))
R=pd.read_pickle('/root/w/retro.pkl'); R=R[(R.type=='regular')&R.occ.isin([1,5])]; e=R.ev.str.replace(r'[!?#]','',regex=True); R=R[e.str.match(r'S\d?(?:/|\.|$)')].copy(); R['go']=R.pit.astype(str).str.contains(r'>[*]?[XY]$'); R['full']=R.cnt=='32'; R['t']=R.ends.map(lambda d:d.get(1,1) in(3,4))
print('first to third on a single, one out: full marked, full not marked, other marked, other not:',R[R.outs==1].groupby(['full','go']).t.agg(['mean','size']).round(3).to_dict('index'))
print('\nnot running: infielders\' catches under 25 degrees, of 1,000')
mi=a[(~a.of)&(a.launch_angle<25)&~a.go]; oi=o[(~o.of)&(o.la<25)&(o.going==0)]
for b in (1,2,3):
    for z in ('<10','10-25'): m=mi[mi['on%d'%b]&(mi.z==z)]; q=oi[(oi.b==b)&(oi.z==z)]; print(' off %d %s: MLB %s | ours %d of %d, %.1f'%(b,z,s(m,b),q.out.sum(),len(q),100*q.out.mean()))
    for w in ('P','1B','2B','SS','3B'): m=mi[mi['on%d'%b]&(mi.who==w)]; q=oi[(oi.b==b)&(oi.who==w)&(oi.z=='10-25')]; print('    ',w,'MLB under 25',s(m,b),'; 10 to 25',s(m[m.z=='10-25'],b),'| ours 10 to 25 %d of %d'%(q.out.sum(),len(q)))
print('\nfaster runners, not marked, off first, liner at an infielder: under 27, 27 to 28, over 28 ft/s:',[s(A[(A.g=='liner INF')&~A.go&(A.v1>=l)&(A.v1<h)],1) for l,h in((0,27),(27,28),(28,40))])
print('by the count, not marked, off first, liner INF, second empty: 0-0 %s; two strikes not full %s; full %s; ahead %s'%tuple(s(A[(A.g=='liner INF')&~A.go&~A.on2&k],1) for k in ((A.balls==0)&(A.strikes==0),(A.strikes==2)&(A.balls<3),A.full,(A.balls>A.strikes)&(A.strikes<2))))
