# Part 1.13: the swap done whole: our fair flies (20 to 40) given, in turn and together, MLB's mix (direction x angle x place), its bat speeds in each cell, its meeting in each cell. Hard ones past 30 the other way, as fielded; every order's average share (Shapley).   python3 swap2.py [cells]
from lib7e import *; from itertools import permutations
m=have(big()); o=have(our(*G4)); o=o[o.meant>-900]
for d in (m,o): d['u']=d.la-d.aa
A,B=[d[d.fair&d.p.notna()&d.la.between(20,40)&(d.bat_speed>50)].copy() for d in (m,o)]; TF=lambda d,b:1.2242*b+.2018*d.release_speed.values
for d in (A,B): d['kept']=d.ev/TF(d,d.bat_speed.values)
EG=dict(ins=[-9,-.35,.2,9],u=[-99,8,14,19,24,29,99],ad=[-99,-14,-7,0,7,14,99],z=[-9,2.2,2.8,9]); KS=(sys.argv[1] if len(sys.argv)>1 else 'ad+u+ins').split('+')
def cid(d): 
    c=np.zeros(len(d),int)
    for k in KS: c=c*10+np.digitize(d[k].values,EG[k][1:-1])
    return c
a,b=cid(A),cid(B); G=np.unique(b); ia,ib={c:np.flatnonzero(a==c) for c in G},{c:np.flatnonzero(b==c) for c in G}; left=sum(len(ib[c]) for c in G if len(ia[c])<15)/len(B)
rk=lambda x:(np.argsort(np.argsort(x))+.5)/len(x); at=lambda y,r:np.interp(r,(np.arange(len(y))+.5)/len(y),np.sort(y))
nb={c:np.zeros(0) for c in G}; batn,kepn=B.bat_speed.values.copy(),B.kept.values.copy(); w=np.zeros(len(B))
for c in G:
    i=ib[c]; w[i]=len(ia[c])/len(A)/(len(i)/len(B))
    if len(ia[c])>=15: batn[i]=at(A.bat_speed.values[ia[c]],rk(B.bat_speed.values[i])); kepn[i]=at(A.kept.values[ia[c]],rk(B.kept.values[i]))
def run(S_): 
    bt=batn if 'bat' in S_ else B.bat_speed.values; kp=kepn if 'meeting' in S_ else B.kept.values; e=kp*TF(B,bt); W=w if 'mix' in S_ else np.ones(len(B)); h=e>=98; p=B.p.values; return 100*np.average(p[h]<-30,weights=W[h]),100*(W*h).sum()/W.sum(),np.average(B.u.values[h],weights=W[h]),np.average(B.ad.values[h],weights=W[h])
h=A[A.ev>=98]; print('cells','+'.join(KS),'(%.1f %% of ours in cells MLB hardly has)'%(100*left)); print('MLB            past 30 %.2f | hard %.1f of 100 | u %.1f ad %.1f'%(100*(h.p<-30).mean(),100*len(h)/len(A),h.u.mean(),h.ad.mean()))
N=['mix','bat','meeting']
for S_ in ([],['mix'],['bat'],['meeting'],['mix','bat'],['mix','meeting'],['bat','meeting'],N): print('%-22s past 30 %.2f | hard %.1f | u %.1f ad %.1f'%(('+'.join(S_) or 'ours',)+run(S_)))
sh={k:0 for k in N}
for q in permutations(N):
    for i,k in enumerate(q): sh[k]+=(run(q[:i+1])[0]-run(q[:i])[0])/6
print('shares:',{k:round(v,2) for k,v in sh.items()})
