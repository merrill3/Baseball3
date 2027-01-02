# how much each row by step depends on the width of the hold; and my own writing of the packet's borrowing rule (plan.md), to see whether it gives the packet's rows
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib import *
m=load(); S=Rows(m); P=packet(); t=S.t; st=t['st']; c=t['cell']
x=c%3; z=c//3%6; tw=c//18%2; dp=c//36%14; kd=c//504
LEV=[c, c//3, (c//18)*3+z//2, c//18, kd*14+dp, kd*7+dp//2, kd]; LNAME=['full cells','side let go','height in thirds','height let go','strikes let go','depth 6 in','kind only']
J=((S.gy==2026)|(S.go==1)).astype(float); A=np.ones(S.ng); rd=np.isfinite(t['la'])&np.isfinite(t['ev']); oev=S.oev
pk=lambda g,nm,col:np.array([P[(g,nm%('%+d'%s))][col] for s in ST]); f=lambda a,fm='%6.2f':' '.join(fm%v for v in a)
NM=dict(fair=('A','fair, %s'),foul25=('A','foul 25 up, %s'),turnSD=('B','turn SD, %s'),ev50=('D','speed 50th, %s'),ev90=('D','speed 90th, %s'))
def rows_w(w,mm,grp):   # rows from ball weights w (normalised by step) and, for the turn, the group whose mean is taken out
    R={}; R['fair']=100*np.bincount(st,w*(t['res']==2),9); R['foul25']=100*np.bincount(st,w*((t['res']==1)&rd&(t['la']>=25)),9)
    i=np.isfinite(t['u'])&(mm>0); g=np.unique(grp[i],return_inverse=True)[1]; u=t['u'][i]; mi=mm[i]; n=np.bincount(g,mi); mu=np.bincount(g,mi*u)/np.maximum(n,1e-9); e=(u-mu[g])*np.sqrt(n/np.maximum(n-1,1))[g]; xx=np.where(n[g]>1.5,w[i],0.)
    R['turnSD']=np.sqrt(np.bincount(st[i],xx*e*e,9)/np.maximum(np.bincount(st[i],xx,9),1e-300)); D=[]
    for j in range(9): k=oev[(rd&(st==j)&(w>0))[oev]]; D.append(wquant(t['ev'][k],w[k],(50,90)))
    D=np.array(D); R['ev50']=D[:,0]; R['ev90']=D[:,1]
    for cc in ('z','ins','dep','two'): R['held_'+cc]=np.bincount(st,w*t[cc],9)
    return R
def plain(mm,key):   # drop groups empty at a step, reweight the rest to the three years' mix of the same groups
    k=np.unique(key,return_inverse=True)[1]; ng=k.max()+1; mix=np.bincount(k,minlength=ng)/len(k); n=np.bincount(k*9+st,mm,ng*9); w=np.where(n[k*9+st]>0,mm*mix[k]/np.maximum(n[k*9+st],1e-12),0.); return w/np.bincount(st,w,9)[st],key.astype(np.int64)*9+st
# my writing of the borrowing rule: the first width at which the group holds 5 balls at the step in each year and in the inputs' half
mixc=np.bincount(c,minlength=NC)/len(c); subs=[t['y']==y for y in YS]+[(t['y']<2026)&(S.go[t['gm']]==0)]
cc=np.arange(NC); CL=[cc, cc//3, (cc//18)*3+(cc//3%6)//2, cc//18, (cc//504)*14+cc//36%14, (cc//504)*7+(cc//36%14)//2, cc//504]
lev=np.full((9,NC),6)
for l in range(6,-1,-1):
    ok=np.ones((9,NC),bool); G=CL[l].max()+1
    for sb in subs: n=np.bincount(LEV[l][sb]*9+st[sb],minlength=G*9).reshape(G,9); ok&=(n[CL[l],:]>=5).T
    lev=np.where(ok,l,lev)   # going down from the widest: ends at the narrowest width that holds (the plan takes the FIRST that holds going up; said below if they differ)
lev2=np.full((9,NC),-1)
for l in range(7):
    ok=np.ones((9,NC),bool); G=CL[l].max()+1
    for sb in subs: n=np.bincount(LEV[l][sb]*9+st[sb],minlength=G*9).reshape(G,9); ok&=(n[CL[l],:]>=5).T
    lev2=np.where((lev2<0)&ok,l,lev2)
lev2=np.where(lev2<0,6,lev2); print('cells x steps where "narrowest that holds" differs from "first that holds going wider":',int((lev!=lev2).sum())); lev=lev2
print('of the mix at each width by step (mine; packet: out/holds.txt):')
for j in range(9): print('  step %+d'%ST[j],' '.join('%s %.1f'%(LNAME[l],100*mixc[lev[j]==l].sum()) for l in range(7)),'| borrowed %.1f'%(100*mixc[lev[j]>0].sum()))
def borrow(mm):
    w=np.zeros(len(c))
    for l in range(7):
        G=CL[l].max()+1; need=np.zeros((G,9))
        for j in range(9): need[:,j]=np.bincount(CL[l][lev[j]==l],mixc[lev[j]==l],G)
        key=LEV[l]*9+st; n=np.bincount(key,mm,G*9); w+=need.ravel()[key]/np.maximum(n[key],1e-9)
    w*=mm; w/=np.bincount(st,w,9)[st]; lb=lev[st,c]; grp=(lb.astype(np.int64)*3000+np.choose(lb,LEV))*9+st; return w,grp
for nm,mg,col in (('ALL THREE YEARS',A,'all'),('JUDGED',J,'judged')):
    mm=mg[t['gm']].astype(float); print('\n=====',nm)
    V={'my borrowing':rows_w(*((lambda a:(a[0],mm,a[1]))(borrow(mm))))}
    for l in (0,1,2,3,4): w,g=plain(mm,LEV[l]); V['plain, '+LNAME[l]]=rows_w(w,mm,g)
    w=mm/np.bincount(st,mm,9)[st]; V['as played (no hold)']=rows_w(w,mm,LEV[0].astype(np.int64)*9+st)
    for k,(g,n) in NM.items():
        p=pk(g,n,col); e=pk(g,n,'err'); print(' %-7s packet             '%k,f(p)); print('         its error          ',f(e))
        for v,R in V.items(): print('   %-26s'%v,f(R[k]),'| in packet errors',f((R[k]-p)/e,'%+5.1f'))
    R=V['my borrowing']
    for cc_ in ('z','ins','dep','two'): print('   my borrowing, held mean %-4s'%cc_,f(R['held_'+cc_],'%6.3f'))
