# 4b10g part 1: misses by the bat's direction and by the swing's own speed, on the same places; MLB and ours.   part1.py NAME=MLB[:YEAR,..] NAME=REC,REC ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from both import *; F=lambda a,f='%.0f':' '.join(f%v if np.isfinite(v) else '.' for v in a); DB=['<-40','-40','-30','-20','-10','0','10','20','30+']; ref=None
for a in sys.argv[1:]:
    n,x=a.split('=',1); D=mlb(y=[int(v) for v in x[4:].split(',')] if ':' in x else None) if x.startswith('MLB') else ours(*x.split(',')); i=grp(D); b=dirb(D); s=np.clip(np.digitize(D.dv.values,DVB)-1,0,9); print('=====',n,len(D),'sd of own speed %.2f'%D.dv.std())
    if ref is None: ref=np.bincount(D.c.values+400*D.s.values,minlength=1200).astype(float)
    D['dvc']=wslope(D,'dv'); D['mc']=100*wslope(D,'miss')
    for j,g in ((0,'FAST'),(1,'SLOW')):
        q=i==j; r,N=rates(D,q,b,9,ref); print(g,'share by direction',F(100*N/N.sum()),'| missed',F(r)); [print('   %d strikes missed'%t,F(rates(D,q&(D.s.values==t),b,9,ref)[0])) for t in range(3)]
        print('   own speed: groups',F(DV,'%d'),'| share',F([100*(s[q]==k).mean() for k in range(10)]),'| misses against usual',F([D.xm.values[q&(s==k)].mean() for k in range(10)],'%+.1f'),'| -8 to +5 a mph %+.2f'%slope(D,q))
        print('   by direction: own mph',F([D.dv.values[q&(b==k)].mean() for k in range(9)],'%+.1f'),'| sd',F([D.dv.values[q&(b==k)].std() for k in range(9)],'%.1f'))
        def ps(m): m=m&(D.dv.values>-8)&(D.dv.values<5); u=D.dvc.values[m]; u=u-u.mean(); return (u*D.mc.values[m]).sum()/(u*u).sum() if m.sum()>800 else np.nan
        print('   a harder mph at the same direction and place, points: all %+.2f | by direction'%ps(q),F([ps(q&(b==k)) for k in range(9)],'%+.2f'),'| by height (1.6 2.2 2.9 3.5)',F([ps(q&(np.digitize(D.z.values,[1.6,2.2,2.9,3.5])==k)) for k in range(5)],'%+.2f'),'| by strikes',F([ps(q&(D.s.values==k)) for k in range(3)],'%+.2f'))
        print('   missed by direction (down: soft <-5, -5 to -1, -1 to 3, over 3)'); [print('     ',F(rates(D,q&(D.dv.values>=l)&(D.dv.values<h),b,9,ref)[0])) for l,h in ((-99,-5),(-5,-1),(-1,3),(3,99))]
