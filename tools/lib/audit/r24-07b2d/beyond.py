# Carry read where no fence can bias it: how many feet ours must give back for as many balls to land beyond a line past nearly every fence there (homers in both games), and for the short ones the 30 % quantile. By direction and speed, ± one standard error.   python3 beyond.py [NAME=FILE.json]
from lib7d import *
Ys=((2024,2025),(2026,)) ; DD=[-45,-30,-15,0,15,30,45.01]; X0=[365,395,418,418,395,370]
for a in (sys.argv[1:] or ['today=']):
    n_,f=a.split('='); q=dict(Q0,**(json.load(open(f))[n_] if f else {})); print(n_)
    for y in Ys:
        d,N=mlb(y,la=(16,46),ev=88); d=d[~d.home_team.eq('COL')&d.dist.notna()&(d.dist>120)].reset_index(drop=True); d=aim(d,q); S=[fly(d,q,far=True,Z=draws(len(d),20+i)) for i in range(4)]; r=np.array([np.where(d.out>0,s.r5,s.r) for s in S]); D=pd.cut(d.p,DD,labels=False,right=False).values
        def row(k):
            o=[]
            for i in range(6):
                j=k&(D==i); m=d.dist.values[j]; R=r[:,j].ravel(); c=(m>X0[i]).sum()
                if c<25: o.append('     .    '); continue
                s=np.quantile(R,1-c/len(m))-X0[i]; se=np.sqrt(c)/max(1e-9,(np.abs(m-X0[i])<12).sum()/24); o.append('%+5.1f±%-4.1f'%(s,se))
            return ' '.join(o)
        e=d.ev.values; l=d.la.values; h=d.la.between(20,36).values
        print(y,'too far, ft, balls beyond',X0,'opposite to pulled'); 
        for t,k in [('all 98 up, 20-36',(e>=98)&h)]+[('%d-%d, 20-36'%(u,v),(e>=u)&(e<v)&h) for u,v in ((98,102),(102,106),(106,110),(110,125))]+[('100 up, launch %d-%d'%(u,v),(e>=100)&(l>=u)&(l<v)) for u,v in ((16,21),(21,26),(26,31),(31,36),(36,46))]: print('   %-22s'%t,row(k))
        k=(e<98)&h; print('   88-98, 30 % quantile   ',' '.join('%+5.1f     '%(np.quantile(r[:,k&(D==i)],.3)-np.quantile(d.dist.values[k&(D==i)],.3)) for i in range(6)))
