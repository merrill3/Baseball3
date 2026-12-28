# 7b2h (553): stop.py's stopwatch, tested on ourselves: MLB's balls through our field (toss.sh), where the ball's seconds are known. Read the same way (start spot, feet to the side, by or not; the rule set on that arm's own flat balls), a perfect method would say 0 in every cell; what it says instead is the method's own lean (steep balls let him cut in). Then MLB's answer for that arm, and MLB's less the lean: seconds the real ball takes beyond the arm's (error).
#   python3 -W ignore stop2.py COPY ARM ..
import sys,os,subprocess; HD=os.path.dirname(os.path.abspath(__file__)); C,*N=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,HD+'/../r24-07b2f-reach'); from lib43 import *
CE=((70,80,-30,-15),(70,80,-15,-5),(80,90,-60,-30),(80,90,-30,-15),(80,90,-15,-5),(80,90,5,10),(90,100,-60,-30),(90,100,-30,-20),(90,100,-20,-10),(90,100,-10,-5),(90,100,5,10),(100,125,-30,-20),(100,125,-20,-10),(100,125,-10,-5))
def when(n,d,tag): f='/root/w/t/s2-%s-%s'%(tag,n); np.c_[d.ev,d.la,d.aa,d.deep].astype('f4').tofile(f+'.in'); return f,subprocess.Popen(['node',HD+'/when.js',C,f+'.in',f+'.out',n])
def fit(M,y,w):
    b=np.zeros(M.shape[1])
    for _ in range(40):
        p=1/(1+np.exp(-np.clip(M@b,-30,30))); Hs=(M*(w*p*(1-p))[:,None]).T@M+1e-4*np.eye(len(b)); s=np.linalg.solve(Hs,M.T@(w*(y-p))-1e-4*b); b+=s
        if abs(s).max()<1e-7: break
    return b
def lean(d,t):
    P=np.stack([(d.pos==p).values*1. for p in (3,4,5,6)],1); a=d.feet.abs().values; tw=np.where(d.pos.isin([4,6]),d.feet,0)*np.where(d.pos==4,1,-1); y,w=d.by.values,d.w.values
    X=lambda t,m:(lambda u:np.c_[P[m],a[m]/10,(a[m]/10)**2,u[:,None]*P[m],u**2,u*a[m]/10,tw[m]/10])(np.clip(t[m],.5,4)); s=(d.la.between(-5,5)&(d.ev>=80)).values&(t<90); B=fit(X(t,s),y[s],w[s]); r=[]
    for c in CE:
        m=((d.ev>=c[0])&(d.ev<c[1])&(d.la>=c[2])&(d.la<c[3])).values; g=m&(t<90)
        if m.sum()<100 or g.sum()<.9*m.sum(): r.append((np.nan,)*4); continue
        S_=np.average(y[g],weights=w[g]); D=np.arange(-1,1.01,.02); v=np.array([np.average(1/(1+np.exp(-np.clip(X(t+q,g)@B,-30,30))),weights=w[g]) for q in D]); i=np.abs(v-S_).argmin(); sl=abs(v[min(i+3,100)]-v[max(i-3,0)])/.12; r.append((D[i],np.sqrt(max(S_*(1-S_),.005)/g.sum()*1.3)/max(sl,1e-3),np.median(t[g]),100*S_))
    return r
j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.y<2026)&(j.launch_angle<10)].reset_index(drop=True); j['ev']=j.launch_speed; j['la']=j.launch_angle; j['aa']=j.attack_angle.fillna(9.); j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['by']=((j.hit==1)&(j.hit_location>=7))*1.; A=sav(); K=lambda p,e,h:p*1000+np.clip(e//5,0,24)+10000*(h>0); k=K(j.pos,j.mph,j.hit); j['w']=k.map(K(A.pos,A.ev,A.hit).value_counts()/k.value_counts()).fillna(0)
Q={}; J_=[]; q=pd.read_pickle('/root/w/q.pkl')
for n in N:
    o=asked(toss(n)); o['by']=o.thru*1.; o['w']=1.; o['aa']=q.aa.values[o.i.astype(int)]; f,p=when(n,o,'o'); g,p2=when(n,j,'m'); Q[n]=(o,f,g); J_+=[p,p2]
assert not any(p.wait() for p in J_); T1=lambda f:np.fromfile(f+'.out','f4').astype(float)
print('mph, launch | arm: MLB by of 100 (ours); the arm\'s seconds; MLB says, the method\'s lean on ourselves, MLB less the lean (error)'); R={n:(lean(o,T1(f)),lean(j,T1(g))) for n,(o,f,g) in Q.items()}
for i,c in enumerate(CE):
    s=' %3d-%3d %3d to %3d'%c
    for n in N: a,b=R[n][0][i],R[n][1][i]; s+=' | %-6s %4.1f (%4.1f) %.2f %+.2f %+.2f = %+.2f (%.2f)'%(n,b[3],a[3],b[2],b[0],a[0],b[0]-a[0],np.hypot(a[1],b[1]))
    print(s)
for n in N: v=np.array([R[n][1][i][0]-R[n][0][i][0] for i in range(len(CE))]); v=v[~np.isnan(v)]; print('  %-7s root mean square %.2f s over %d cells, mean %+.2f'%(n,np.sqrt((v**2).mean()),len(v),v.mean()))
