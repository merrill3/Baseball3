# 7b2g2 part 1: which part of m9 makes each miss fault. The bench on MLB's pitches with one part switched off (misses only are read; the place is then wrong on purpose); misses by the place it's met, MLB and ours.   DUMP=dump-r1.json python3 -W ignore cause.py [2026]
from g2 import *; import copy; M=real(); F=M.sample(frac=1,random_state=900).reset_index(drop=True); ND=3
MEAS.clear(); MEAS.update(json.load(open(ME+'/../r24-07b2g1l/out/meas-m9.json'))); Q0=setup(json.load(open('out/door-m8.json'))); Q0={**Q0,'levers':{**B1,**Q0['levers']}}
def v(lev=None,**t): q=copy.deepcopy(Q0); q['time'].update(t); q['levers'].update(lev or {}); return q
n=len(Q0['time']['g']); wt=lambda a:[a]*n
AR_={'m9':v(),'no rise in the timing':v(up=[0,0]),'no break in the timing':v(tow=[0,0]),'neither':v(up=[0,0],tow=[0,0]),'no count in the timing':v(count=[0,0,0,0],count0=[0,0,0,0]),'no change-up number (-7.2 ms)':v(ch=0),'early cost the same at every gap':v(early=wt(16.8))}
D=[F.iloc[q*100000:(q+1)*100000].reset_index(drop=True) for q in range(ND)]; R={}
for a,q in AR_.items():
    o=[]
    for j,d in enumerate(D): write(d); e=told(d,run({**q,'seed':2000+j},'c')); e['t']=d.t; e['vz']=d.vz; e['tow']=d.tow; o.append(e)
    R[a]=pd.concat(o,ignore_index=True)
X=pd.concat(D,ignore_index=True); X['cc']=X.c; R={'MLB':X,**R}; ms=lambda e,i:100*(e.c.values[i]==0).mean()
def tab(t,col,ed,x=None):
    x=X[col]; print('\n%s by %s %s'%('+'.join(NT8[i] for i in t),col,ed))
    for a,e in R.items(): print('   %-34s %s'%(a if a=='MLB' else a+' less MLB',T([ms(e,(X.t.isin(t)&x.between(p,q,inclusive='left')).values)-(0 if a=='MLB' else ms(X,(X.t.isin(t)&x.between(p,q,inclusive='left')).values)) for p,q in zip(ed,ed[1:])],'%+6.1f')))
print('## %s: misses of 100, all by type'%(YY,)); [print('   %-34s %s'%(a,T([ms(e,(X.t==t).values) for t in range(8)],'%6.2f'))) for a,e in R.items()]
tab([0],'vz',[5,10,13,15,17,19,24]); tab([0],'z',[1.2,1.8,2.4,3.,3.6,4.4]); tab([0],'tow',[-20,-12,-6,0,6,12,20]); tab([0],'strikes',[0,1,2,3]); tab([3,4,5],'strikes',[0,1,2,3]); tab([6],'strikes',[0,1,2,3]); tab([6],'gap',[2,5,7,9,11,13,16]); tab([6],'vz',[-6,-1,2,5,8,12,17]); tab([5],'gap',[7,9,11,13,16,21])
print('\n## misses of 100 by where it is met (in from the body, bat 50 up): MLB | m9'); ed=[-10,6,12,18,24,30,36,42,48,60]; b=(X.bat_speed>=50).values; e=R['m9']
for nme,t,i in (('four-seam, 0 strikes',[0],X.strikes==0),('four-seam, 2 strikes',[0],X.strikes==2),('four-seam, high (3.3 up)',[0],X.z>3.3),('four-seam, middle (2 to 3)',[0],X.z.between(2,3)),('slider, sweeper',[3,4],X.t>=0),('curve',[5],X.t>=0),('change',[6],X.t>=0)):
    i=(i&X.t.isin(t)).values&b; f=lambda E,r:T([100*(E.c.values[i&E.front.between(p,q).values]==0).mean() if (i&E.front.between(p,q).values).sum()>200 else np.nan for p,q in zip(ed,ed[1:])],'%5.1f'); g=lambda E:T([100*E.front[i].between(p,q).mean() for p,q in zip(ed,ed[1:])],'%4.1f'); print('  %-26s %s | %s   shares %s | %s'%(nme,f(X,0),f(e,0),g(X),g(e)))
