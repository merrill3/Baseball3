# 7b2f45 (714): AFTER fit45's rows were seen. The nested forms refitted from the smaller forms' best (fit45's search stuck), and form d: seconds off the turn near the bag for BOTH ways, carried or fed.   python3 -I -W ignore after45.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib45 import *; from scipy.optimize import minimize
proof(['t14']); M=M_(); O=O_(); F4=[3,4,5,6]; U,V=(0,75),(75,200); two,go,him,q=replay(O)
R=[('2B<30 soft',4,U,(0,30)),('2B<30 hard',4,V,(0,30)),('SS<30 soft',6,U,(0,30)),('SS<30 hard',6,V,(0,30)),('2B 30-45 hard',4,V,(30,45)),('SS 30-45 hard',6,V,(30,45)),('1B 75-90',3,(75,90),(0,999)),('1B 90+',3,(90,200),(0,999))]
UN=[('2B 30-45 soft',4,U,(30,45)),('SS 30-45 soft',6,U,(30,45)),('2B 45+',4,(0,200),(45,999)),('SS 45+',6,(0,200),(45,999)),('1B soft',3,U,(0,999)),('3B',5,(0,200),(0,999)),('four',F4,(0,200),(0,999)),('four <75',F4,U,(0,999)),('four 75-90',F4,(75,90),(0,999)),('four 90+',F4,(90,200),(0,999)),('2B',4,(0,200),(0,999)),('SS',6,(0,200),(0,999))]
T=[sh(M[sel(M,*r[1:])],M[sel(M,*r[1:])].two) for r in R+UN]; I=[sel(O,*r[1:]) for r in R+UN]; PL=[sh(O[i],O[i].two) for i in I]
E=np.array([np.hypot(t[1],p[1]) for t,p in zip(T,PL)]); TT=np.array([t[0] for t in T]); val2=lambda x:np.array([100*x[i].mean() for i in I])
HS=[(p,sel(M,p,f=(0,30))&M.went.values,sel(O,p,f=(0,30))) for p in (4,6)]; HT=[sh(M[a],M[a].self) for p,a,b in HS]; HE=[np.hypot(t[1],sh(O[b&O.went.values],O.self[b&O.went.values])[1]) for t,(p,a,b) in zip(HT,HS)]
GO=[(p,e,sel(M,p,e,(0,30)),sel(O,p,e,(0,30))) for p in (4,6) for e in (U,V)]; GT=[sh(M[a],M[a].went) for p,e,a,b in GO]; PP=[(sel(M,1)&M.out2.values),(sel(O,1)&O.out2.values)]; PT=sh(M[PP[0]],M[PP[0]].two)
def rest(x): t,g,h,_=x; return [100*h[b].sum()/g[b].sum() for p,a,b in HS],[100*g[b].mean() for p,e,a,b in GO],100*t[PP[1]].mean()
b0=val2(two); pass;print('CHECK, today\'s numbers: played, paper, MLB (MLB error, both)'); 
for r,p,b,t,e in zip(R+UN,PL,b0,T,E): print('  %-14s %5.1f (%.1f) %5.1f | %5.1f (%.1f) %.1f'%(r[0],p[0],p[1],b,t[0],t[1],e))
h,g,pp=rest((two,go,him,q)); print('  himself 2B, SS: played',[round(sh(O[b&O.went.values],O.self[b&O.went.values])[0],1) for p,a,b in HS],'paper',np.round(h,1),'MLB',[('%.1f (%.1f)'%t[:2]) for t in HT],'| went 2B soft hard, SS: played',[round(100*O.went[b].mean(),1) for p,e,a,b in GO],'paper',np.round(g,1),'MLB',[('%.1f (%.1f)'%t[:2]) for t in GT],'| pitcher relay played %.1f paper %.1f MLB %.1f (%.1f)'%(100*O.two[PP[1]].mean(),pp,PT[0],PT[1]))
FM={'d':['both'],'d+lev':['both','lev'],'d+c':['both','k'],'d+up':['both','bup'],'d+up+lev':['both','bup','lev'],'0':[], 'a':['f4','f6'],'b':['near'],'b+':['near','lev'],'c':['k'],'c+':['k','lev'],'a+b':['f4','f6','near'],'a+c':['f4','f6','k'],'b+c':['near','k'],'b+c+lev':['near','k','lev']}
ker=np.zeros(len(O),bool)
for i in I[:8]: ker|=i
Z=O[ker].reset_index(drop=True); ZI=[i[ker] for i in I[:8]]
def go_(z,nmz,x): d=dict(zip(nmz,x)); return replay(z,(d.get('f4',FLIP),d.get('f6',FLIP)),d.get('near',0.),d.get('lev',0.),d.get('k',0.),both=d.get('both',0.),bup=d.get('bup',0.))
ST={'f4':[.8,1.3],'f6':[.8,1.3],'near':[-.15,.1],'lev':[.1,-.1],'k':[.3,.8]}; res=[]
def one(n):
    P=FM[n]; f=lambda x:(((np.array([100*w[i].mean() for i in ZI])-TT[:8])/E[:8])**2).sum() if (w:=go_(Z,P,x)[0]) is not None else 0
    if not P: return n,[],f([])
    b=None
    for j in range(3):
        x0=[ST[p][(j+i*(j==2))%2] for i,p in enumerate(P)]; r=minimize(f,x0,method='Nelder-Mead',options=dict(xatol=2e-3,fatol=.01,maxiter=160)); b=r if b is None or r.fun<b.fun else b
    return n,list(b.x),b.fun

S0={'a':[[.755,.736]],'b+':[[-.205,.045]],'b+c':[[-.184,-.063]],'a+b':[[.755,.736,0.],[.85,.85,-.1]],'a+c':[[.692,.61,-.099],[.755,.736,.1]],'b+c+lev':[[-.205,0.,.045],[-.2,-.06,.02]],'c+':[[-.06,0.],[.1,.1]],'d':[[-.1]],'d+lev':[[-.1,.05]],'d+c':[[-.1,0.]],'d+up':[[-.1,-.1]],'d+up+lev':[[-.1,-.1,.05]]}
def one2(n):
    P=FM[n]; f=lambda x:(((np.array([100*w[i].mean() for i in ZI])-TT[:8])/E[:8])**2).sum() if (w:=go_(Z,P,x)[0]) is not None else 0; b=None
    for x0 in S0[n]:
        sx=np.array([x0]+[[v+(.08 if i==j else 0) for j,v in enumerate(x0)] for i in range(len(x0))]); r=minimize(f,x0,method='Nelder-Mead',options=dict(initial_simplex=sx,xatol=2e-3,fatol=.01,maxiter=110)); b=r if b is None or r.fun<b.fun else b
    return n,list(b.x),b.fun
from multiprocessing import Pool
with Pool(4) as pool: res=pool.map(one2,list(S0),chunksize=1)
print('\nrows:',' | '.join(r[0] for r in R+UN)); print('MLB   ',np.round(TT,1))
for n,x,m in sorted(res,key=lambda r:r[2]+2*len(r[1])):
    w=go_(O,FM[n],x); v=val2(w[0]); h,g,pp=rest(w); z=(v-TT)/E; bad=max(abs(a-t[0])/e for a,t,e in zip(h,HT,HE))
    print('%-8s misfit %.1f, with numbers %.1f | %s | himself %s%s went %s pitcher %.1f'%(n,m,m+2*len(x),' '.join('%s %.3f'%a for a in zip(FM[n],x)),np.round(h,1),' PAST' if bad>2 else '',np.round(g,1),pp))
    if n[0]=='d' or n=='a': print('    fitted',np.round(v[:8],1),np.round(z[:8],1),'\n    unfitted',np.round(v[8:],1),np.round(z[8:],1))
print('\nthe ball at second sooner instead, both ways, near the bag: went soft hard (second, short), two soft hard (second, short); MLB went',[round(t[0],1) for t in GT],'two',np.round(TT[:4],1))
for a in (0,.05,.1,.2,.3): w=replay(O,arr=a); print('  %.2f s'%a,np.round(rest(w)[1],1),np.round(val2(w[0])[:4],1))
for L in (0,1):
    a,b=sel(M,F4)&(M.L==L).values&M.h2f.notna().values,sel(O,F4)&(O.L==L).values&O.rl.values; z=O[b]; print('bat','RL'[L],'seconds to first: MLB %.2f, ours %.2f + late %.3f | speed %.1f %.1f | share of chances %.0f%% %.0f%%'%(M.h2f[a].mean(),(z.tb-z.late).mean(),z.late.mean(),M.ev[a].mean(),z.ev.mean(),100*(M.L[sel(M,F4)]==L).mean(),100*(O.L[sel(O,F4)]==L).mean()))
