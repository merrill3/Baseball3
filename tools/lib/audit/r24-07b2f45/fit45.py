# 7b2f45 (714): part 2. The replay's check, then plan.md's forms fitted to its eight rows, misfit plus 2 a number, and the unfitted rows of each.   python3 -I -W ignore fit45.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib45 import *; from scipy.optimize import minimize
proof(['t14']); M=M_(); O=O_(); F4=[3,4,5,6]; U,V=(0,75),(75,200); two,go,him,q=replay(O)
R=[('2B<30 soft',4,U,(0,30)),('2B<30 hard',4,V,(0,30)),('SS<30 soft',6,U,(0,30)),('SS<30 hard',6,V,(0,30)),('2B 30-45 hard',4,V,(30,45)),('SS 30-45 hard',6,V,(30,45)),('1B 75-90',3,(75,90),(0,999)),('1B 90+',3,(90,200),(0,999))]
UN=[('2B 30-45 soft',4,U,(30,45)),('SS 30-45 soft',6,U,(30,45)),('2B 45+',4,(0,200),(45,999)),('SS 45+',6,(0,200),(45,999)),('1B soft',3,U,(0,999)),('3B',5,(0,200),(0,999)),('four',F4,(0,200),(0,999)),('four <75',F4,U,(0,999)),('four 75-90',F4,(75,90),(0,999)),('four 90+',F4,(90,200),(0,999)),('2B',4,(0,200),(0,999)),('SS',6,(0,200),(0,999))]
T=[sh(M[sel(M,*r[1:])],M[sel(M,*r[1:])].two) for r in R+UN]; I=[sel(O,*r[1:]) for r in R+UN]; PL=[sh(O[i],O[i].two) for i in I]
E=np.array([np.hypot(t[1],p[1]) for t,p in zip(T,PL)]); TT=np.array([t[0] for t in T]); val2=lambda x:np.array([100*x[i].mean() for i in I])
HS=[(p,sel(M,p,f=(0,30))&M.went.values,sel(O,p,f=(0,30))) for p in (4,6)]; HT=[sh(M[a],M[a].self) for p,a,b in HS]; HE=[np.hypot(t[1],sh(O[b&O.went.values],O.self[b&O.went.values])[1]) for t,(p,a,b) in zip(HT,HS)]
GO=[(p,e,sel(M,p,e,(0,30)),sel(O,p,e,(0,30))) for p in (4,6) for e in (U,V)]; GT=[sh(M[a],M[a].went) for p,e,a,b in GO]; PP=[(sel(M,1)&M.out2.values),(sel(O,1)&O.out2.values)]; PT=sh(M[PP[0]],M[PP[0]].two)
def rest(x): t,g,h,_=x; return [100*h[b].sum()/g[b].sum() for p,a,b in HS],[100*g[b].mean() for p,e,a,b in GO],100*t[PP[1]].mean()
b0=val2(two); print('CHECK, today\'s numbers: played, paper, MLB (MLB error, both)'); 
for r,p,b,t,e in zip(R+UN,PL,b0,T,E): print('  %-14s %5.1f (%.1f) %5.1f | %5.1f (%.1f) %.1f'%(r[0],p[0],p[1],b,t[0],t[1],e))
h,g,pp=rest((two,go,him,q)); print('  himself 2B, SS: played',[round(sh(O[b&O.went.values],O.self[b&O.went.values])[0],1) for p,a,b in HS],'paper',np.round(h,1),'MLB',[('%.1f (%.1f)'%t[:2]) for t in HT],'| went 2B soft hard, SS: played',[round(100*O.went[b].mean(),1) for p,e,a,b in GO],'paper',np.round(g,1),'MLB',[('%.1f (%.1f)'%t[:2]) for t in GT],'| pitcher relay played %.1f paper %.1f MLB %.1f (%.1f)'%(100*O.two[PP[1]].mean(),pp,PT[0],PT[1]))
FM={'0':[], 'a':['f4','f6'],'b':['near'],'b+':['near','lev'],'c':['k'],'c+':['k','lev'],'a+b':['f4','f6','near'],'a+c':['f4','f6','k'],'b+c':['near','k'],'b+c+lev':['near','k','lev']}
ker=np.zeros(len(O),bool)
for i in I[:8]: ker|=i
Z=O[ker].reset_index(drop=True); ZI=[i[ker] for i in I[:8]]
def go_(z,nmz,x): d=dict(zip(nmz,x)); return replay(z,(d.get('f4',FLIP),d.get('f6',FLIP)),d.get('near',0.),d.get('lev',0.),d.get('k',0.))
ST={'f4':[.8,1.3],'f6':[.8,1.3],'near':[-.15,.1],'lev':[.1,-.1],'k':[.3,.8]}; res=[]
def one(n):
    P=FM[n]; f=lambda x:(((np.array([100*w[i].mean() for i in ZI])-TT[:8])/E[:8])**2).sum() if (w:=go_(Z,P,x)[0]) is not None else 0
    if not P: return n,[],f([])
    b=None
    for j in range(3):
        x0=[ST[p][(j+i*(j==2))%2] for i,p in enumerate(P)]; r=minimize(f,x0,method='Nelder-Mead',options=dict(xatol=2e-3,fatol=.01,maxiter=160)); b=r if b is None or r.fun<b.fun else b
    return n,list(b.x),b.fun
from multiprocessing import Pool
with Pool(4) as pool: res=pool.map(one,list(FM),chunksize=1)
print('\nrows:',' | '.join(r[0] for r in R+UN)); print('MLB   ',np.round(TT,1))
for n,x,m in sorted(res,key=lambda r:r[2]+2*len(r[1])):
    w=go_(O,FM[n],x); v=val2(w[0]); h,g,pp=rest(w); z=(v-TT)/E; bad=max(abs(a-t[0])/e for a,t,e in zip(h,HT,HE))
    print('%-8s misfit %.1f, with numbers %.1f | %s\n    fitted %s errors %s\n    unfitted %s errors %s\n    himself %s%s went %s pitcher %.1f'%(n,m,m+2*len(x),' '.join('%s %.3f'%a for a in zip(FM[n],x)),np.round(v[:8],1),np.round(z[:8],1),np.round(v[8:],1),np.round(z[8:],1),np.round(h,1),' PAST TWO ERRORS' if bad>2 else '',np.round(g,1),pp))
