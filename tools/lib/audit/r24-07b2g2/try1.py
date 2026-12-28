# 7b2g2 part 1, sizes only (nothing fitted but each type's reach, set again so its misses total what m9's did): what if the price of bad timing leaves out what the hitter meant?   python3 -W ignore try1.py [2026]
from g2 import *; import copy; M=real(); F=M.sample(frac=1,random_state=900).reset_index(drop=True); X=F.iloc[:300000].reset_index(drop=True); A=cols(X); Q0=m9q(); TT=X.t.values
def v(plan=None,early=None,lev=None): q=copy.deepcopy(Q0); q['time']['plan']=plan; q['time']['early']=early or q['time']['early']; q['levers'].update(lev or {}); return q
E0=Q0['time']['early']; g=Q0['time']['g']; print(g,E0)
arms={'m9':v(),'the count left out':v(dict(count=1)),'count, half the rise':v(dict(count=1,rise=.5)),'count, all the rise':v(dict(count=1,rise=1)),'count, all rise and break':v(dict(count=1,rise=1,toward=1)),'early price down past 9 mph':v(None,E0[:3]+[E0[3],E0[4]*.6,E0[5]*.6]),'count; early price down':v(dict(count=1),E0[:3]+[E0[3],E0[4]*.6,E0[5]*.6])}
R={}; base=None
for n,q in arms.items():
    for it in range(4):
        e=run2(A,q); m=np.array([100*(e.r.values[TT==t]==0).mean() for t in range(8)])
        if base is None: base=m; break
        if abs(m-base).max()<.15: break
        for t in range(8): k='TYPE.%s.reach'%NT8[t]; q['levers'][k]=q['levers'][k]*np.exp((m[t]-base[t])*.012)
    R[n]=(e.r.values==0)*100.; print('%-30s %s'%(n,T(m,'%6.2f')))
y=X.miss.values
def tab(t,col,ed):
    x=X[col].values; I=[np.isin(TT,t)&(x>=a)&(x<b) for a,b in zip(ed,ed[1:])]; print('\n%s by %s %s'%('+'.join(NT8[i] for i in t),col,ed)); print('   %-30s %s'%('MLB',T([y[i].mean() for i in I],'%6.1f'))); [print('   %-30s %s | rms %.1f'%(n,T([r[i].mean()-y[i].mean() for i in I],'%+6.1f'),np.sqrt(np.average([(r[i].mean()-y[i].mean())**2 for i in I],weights=[i.sum() for i in I])))) for n,r in R.items()]
tab([0],'strikes',[0,1,2,3]); tab([1],'strikes',[0,1,2,3]); tab([2],'strikes',[0,1,2,3]); tab([3,4,5],'strikes',[0,1,2,3]); tab([6,7],'strikes',[0,1,2,3]); tab([0],'vz',[5,10,13,15,17,19,24]); tab([1],'vz',[-4,2,6,10,14,18]); tab([0],'tow',[-20,-12,-6,0,6,12,20]); tab([0],'z',[1.2,1.8,2.4,3.,3.6,4.4]); tab([5],'vz',[-22,-15,-11,-7,-3,2]); tab([6],'vz',[-6,-1,2,5,8,12,17]); tab([6],'gap',[2,5,7,9,11,13,16]); tab([3],'gap',[2,5,7,9,11,13,16]); tab([5],'gap',[7,9,11,13,16,21]); tab([0],'v',[88,91,93,95,97,99,104])
