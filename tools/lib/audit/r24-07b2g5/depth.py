# fouls of 100 touched by depth, played: arms against MLB.   python -W ignore depth.py ARM ..
import sys; ARMS_=sys.argv[1:]; sys.argv=['x']; from sw3 import *
M=mlbs(); M=M[M.c>0]; b=[17,23,30,38,46]; F=lambda d:[100*(d.c[np.digitize(d.front,b)==i]==1).mean() for i in range(6)]; G=lambda d:100*(d[d.la.between(-20,0,inclusive='left')].c==2).mean()
for y in (2024,2025,2026): print('MLB %d'%y,T(F(M[M.yr==y]),'%.1f'),'low balls (-20 to 0) fair %.1f'%G(M[M.yr==y]))
for a in ARMS_:
    o=[]
    for s in (104,105,106,107): x=pd.DataFrame(np.fromfile('/root/w/ours/%s-%d.f32'%(a,s),'f4').reshape(-1,47).astype('f8'),columns=OC+['aim','usual','lands']); x['c']=np.array([0,1,1,2])[x.r.astype(int)]; x=x[x.c>0]; x['front']+=np.random.default_rng(s).normal(0,3.1,len(x)); o.append(F(x)+[G(x)])
    o=np.array(o); print('%-5s'%a,T(o.mean(0)[:6],'%.1f'),'low balls fair %.1f'%o.mean(0)[6],'| error',T(o.std(0,ddof=1)/2,'%.1f'))
