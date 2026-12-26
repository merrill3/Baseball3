# Low balls (0 to 7 degrees) by where they first bounce, and by the height they're hit at: MLB beside ours.   python3 -I lowhop.py 'MLB csv glob' OURS.tsv ...
import pandas as pd, numpy as np, sys, glob
d=pd.concat([pd.read_csv(f,low_memory=False,usecols=['events','des','launch_speed','launch_angle','plate_z','stand','hit_location']) for f in glob.glob(sys.argv[1])],ignore_index=True)
d=d[d.launch_speed.notna()&~d.des.fillna('').str.contains('bunt')].rename(columns={'launch_angle':'la','launch_speed':'ev'}); d['h']=100.*d.events.isin(['single','double','triple'])
d['la']=d.la+np.random.default_rng(1).uniform(-.5,.5,len(d))
o=pd.concat([pd.read_csv(f,sep='\t',names=['la','ev','pull','res','fl','on']) for f in sys.argv[2:]],ignore_index=True); o=o[o.res.notna()].copy(); o['h']=100.*o.res.isin(['1B','2B','3B','HR'])
def land(D,z):
    v=D.ev*1.4667; vy=v*np.sin(np.radians(D.la)); t=(vy+np.sqrt(vy**2+64.4*z))/32.2; return v*np.cos(np.radians(D.la))*t*(1-.0012*v*t/2)
d['b']=land(d,3.); o['b']=land(o,3.); d['bz']=land(d,d.plate_z.clip(.5,4.5))
C=[0,60,75,90,100,110,120,130,145,165,400]
def row(D,c): g=D.groupby(pd.cut(D[c],C),observed=False).h; return g.mean(),g.size(),g.sem()
M,nm,sm=row(d,'b'); O,no,so=row(o,'b'); Z,nz,_=row(d,'bz')
print('hits by feet to the first bounce (both from 3 ft) | MLB, ours, gap +- | share MLB, ours || MLB from its own contact height, share')
for i in M.index: print('  %-14s %5.1f %5.1f %+5.1f +- %.1f | %4.1f %4.1f || %5.1f %4.1f'%(i,M[i],O[i],O[i]-M[i],np.hypot(sm[i],so[i]),100*nm[i]/len(d),100*no[i]/len(o),Z[i],100*nz[i]/len(d)))
print('MLB contact height (plate_z): mean %.2f sd %.2f'%(d.plate_z.mean(),d.plate_z.std()))
for a,z in ((60,88),(88,95),(95,102),(102,125)):
    q=d[d.ev.between(a,z)&d.plate_z.notna()]; e=o[o.ev.between(a,z)]
    print('%d-%d mph, hits by contact height <1.8, 2.3, 2.8, up: '%(a,z)+' '.join('%.1f(%d)'%(x.h.mean(),len(x)) for _,x in q.groupby(pd.cut(q.plate_z,[-2,1.8,2.3,2.8,9]))),'| ours %.1f'%e.h.mean(), '| launch in those: '+' '.join('%.2f'%x.la.mean() for _,x in q.groupby(pd.cut(q.plate_z,[-2,1.8,2.3,2.8,9]))))
