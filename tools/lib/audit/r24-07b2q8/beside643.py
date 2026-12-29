# 7b2q8 part 2a and 2b, read only: the clock over all balls in place of short's; the two rows across the ask's spread and across each look's own years. Expected counts from second2's logged plays (reach643.smooth): beside them the spread's looks read again from MLB, if look643.py has run.   python3 -I -W ignore beside643.py > out/beside.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from reach643 import *
q=load('second2'); N=arm('second2'); p=pgo(q,N); ones=np.ones(len(q)); I=~q.P; p1=newp(q,N,-1.15,[q.short]); mean=lambda t:'%.1f (%.1f)'%(t.mean(),t.std(ddof=1)/len(t)**.5)
def both(pp,q0=None,NN=N): o,f=smooth(q,NN,pp); return '%s | %s'%(mean(o),mean(f))
# (a): every fielder; the pitcher's and catcher's line apart
def allp(c):
    z=base(q,N)
    for m,Kn in ((I,'KI'),(q.P,'KP')): M={**N,'KI':N[Kn]}; d=line(q,{**N,'KI':N[Kn]} if Kn=='KI' else P_(N),c,m); k=m.values; z=np.where(k,z+c*q.F.values+hat(q.sdir.values,N[Kn])@d,z)
    return pgo(q,N,z)
def P_(N): return {**N,'KI':N['KP'],'I':N['P']}
pa=allp(-.59); print('(a) THE CLOCK OVER ALL BALLS, -.59 a second, in place of short\'s -1.15; second2, 643 to 650, by weights: MLB | second2 | short\'s | all balls | all balls less second2 (error)')
w1,wa=wgo(q,p,p1),wgo(q,p,pa); r0,r1,ra=(rows(q,w) for w in (ones,w1,wa)); d=se(bys(q,wa)-bys(q,ones)); m=mrows()
for k in r0: print('  %-38s %5s | %5.1f | %5.1f | %5.1f | %+.1f (%.1f)%s'%(k,'%.1f'%m[k] if k in m else '-',r0[k],r1[k],ra[k],ra[k]-r0[k],d[k],'   <-- out of its gate' if lim(k) and k in m and abs(ra[k]-m[k])>lim(k) else ''))
for k,(v,e) in MLB.items(): s=se(bys(q,wa))[k]; print('  %s: %+.1f errors'%(k,(ra[k]-v)/np.hypot(s,e)))
print('\n(b) EXPECTED COUNTS A LEAGUE-SEASON (error): own outs (MLB 55.5, 4.3) | the failed throw (7.2, 1.8), as second2 goes || with the clock at short')
print(' the spread of the ask, the looks held at the arm\'s')
for s in (0,.05,.1,.15,.2,.25,.3,.4,.551): M={**N,'sd':s}; print('  %.2f s   %s || %s'%(s,both(p,NN=M),both(p1,NN=M)))
f='/root/w/look643.pkl'
if os.path.exists(f):
    print(' the spread of the ask, the looks read again from MLB at each (misfit)'); Q=pd.read_pickle(f)
    for s,(t,mis,df) in sorted(Q.items()): L=1-t[11:17]; M={**N,'sd':t[1] if t[1]>.03 else 0,'look':{'P':L[0],'C':L[0],'1B':L[1],'2B':L[2],'3B':L[3],'SS':L[5]},'hole':L[4]}; print('  %.2f s   %s || %s | looks %s | misfit %.0f of %d'%(s,both(p,NN=M),both(p1,NN=M),' '.join('%.0f'%(100*x) for x in L),mis,df))
print(' each look at the least and the most of its three years (out/look.txt of 7b2q7, ask .12), the others held')
Y=dict(pitcher=('P',.108,.146),first=('1B',0,.084),second=('2B',0,.058),third=('3B',.158,.582),hole=('hole',.484,.537),nearer=('SS',.226,.304))
for n,(k,a,b) in Y.items():
    for v in (a,b): M={**N,'look':dict(N['look'])}; M.update(hole=v) if k=='hole' else M['look'].update({k:v,**({'C':v} if k=='P' else {})}); print('  %-8s at %4.1f   %s || %s'%(n,100*v,both(p,NN=M),both(p1,NN=M)))
for v,n in ((0,'least'),(1,'most')): M={**N,'look':dict(N['look'])}; M['hole']=Y['hole'][1+v]; [M['look'].update({k:x[1+v]}) for x in Y.values() for k in [x[0]] if k!='hole']; M['look']['C']=M['look']['P']; print('  all at their %-5s %s || %s'%(n,both(p,NN=M),both(p1,NN=M)))
