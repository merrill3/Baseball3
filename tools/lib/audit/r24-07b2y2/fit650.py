# 7b2y2: the sizes, from MLB's plays (645's rows and join). Prints numbers, never a play's words.   python3 -I -W ignore fit650.py > out/fit650.txt      (after 645's HANDOFF.md)
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2y')
from lib645 import *
import statsmodels.api as sm
g=pd.read_pickle('/root/w/g.pkl'); j=pd.read_pickle('/root/w/j645.pkl'); Y=[2024,2025,2026]; OUT={}
LO,TOP=60,95; spd=lambda e:e.clip(LO,TOP)/10-9
def lg(d,y,X,w=None): r=sm.GLM(d[y].astype(float),sm.add_constant(X.astype(float),has_constant='add'),family=sm.families.Binomial(),var_weights=w).fit(); return r
def yrs(d,y,fx,w=lambda q:None):
    A=lg(d,y,fx(d),w(d)); R=[lg(q,y,fx(q),w(q)).params for q in (d[d.y==v] for v in Y)]
    for c in A.params.index: v=[r[c] for r in R]; print('  %-26s %+.3f (%.3f)   years %s'%(c,A.params[c],max(A.bse[c],np.std(v,ddof=1)/3**.5),' '.join('%+.2f'%x for x in v)))
    return A
# --- 1. fumbles
f=g[g.ev0.notna()&g.pos.isin([1,3,4,5,6])].copy(); f['on1']=f.on_1b.notna()*1.
def XF_(q): return pd.DataFrame({**{PN[p]:(q.pos==p)*1. for p in (1,3,5,6)},'speed, 10 mph':spd(q.ev0),'a man on first':q.on1})
print('FUMBLES: %d grounders, %d fumbles (second base is the constant; speed a line from %d to %d mph)'%(len(f),f.F.sum(),LO,TOP)); A=yrs(f,'F',XF_)
def XF3(q): x=XF_(q); x['speed, third alone']=x['speed, 10 mph']*(q.pos==5); x['speed, pitcher alone']=x['speed, 10 mph']*(q.pos==1); return x
print(' with slopes of their own:'); A3=yrs(f,'F',XF3)
print(' a man on first by who:'); 
def XF4(q): x=XF_(q); x['on first, third and short']=x['a man on first']*q.pos.isin([5,6]); return x
yrs(f,'F',XF4)
k=A.params; own=abs(A3.params['speed, third alone'])>3*A3.bse['speed, third alone']; print(' third\'s own slope past three errors:',own)
f['p']=A.predict(sm.add_constant(XF_(f),has_constant='add')); f['p3']=A3.predict(sm.add_constant(XF3(f),has_constant='add')); sh=lambda m,l: print('  %-24s seen %5.1f (%.1f)  the form %5.1f  with own slopes %5.1f'%(l,1000*f.F[m].mean(),1000*np.sqrt(f.F[m].mean()/m.sum()),1000*f.p[m].mean(),1000*f.p3[m].mean()))
print('the margins given back, of 1,000'); 
for p in (1,3,4,5,6): sh(f.pos==p,PN[p])
B=[0,70,80,90,95,100,105,130]
for a,b in zip(B,B[1:]): sh((f.pos>=3)&(f.ev0>=a)&(f.ev0<b),'%d to %d mph, 1B to SS'%(a,b))
for p in (1,3,4,5,6):
    for a,b in ((0,80),(80,95),(95,130)): sh((f.pos==p)&(f.ev0>=a)&(f.ev0<b),'%s, %d to %d mph'%(PN[p],a,b))
for v in (0,1): sh(f.on1==v,'man on first' if v else 'nobody on first')
c=g[g.pos==2]; OUT['C']=c.F.mean()
k=A3.params; OUT['F']={'const':k['const'],**{PN[p]:k[PN[p]] for p in (1,3,5,6)},'speed':k['speed, 10 mph'],'speed3B':k['speed, third alone'],'speedP':k['speed, pitcher alone'],'on1':k['a man on first']}
# --- 2. wild throws to first by second, third, short: the joined plays, weighed back (part2b's own frame)
a=j[(~j.air)&j.pos.between(3,6)].merge(g[['game_pk','at_bat_number','F','T1','tt','tk','tb']],on=['game_pk','at_bat_number'],how='left',suffixes=('','_g')); a['F']=a.F.fillna(False).astype(bool); a['T']=a.E.eq('T')&(a.by==a.pos)&a.k.isin(['first','hit'])
cls=lambda d:np.where(d.k.eq('first'),'e',np.where(d.hit.astype(bool),'h','o')); g['cls']=cls(g); a['cls']=cls(a); q=g[g.pos.between(3,6)].groupby(['pos','cls']).size(); z=a.groupby(['pos','cls']).size(); a['wt']=[(q/z)[x] for x in zip(a.pos,a.cls)]
a=a[a.hp_to_1b.notna()]; J=a[(a.pos>=4)&~a.F&((a.b1.eq(1)&a['T'])|(a.tb.eq(1)&~a['T']))&~a.hit.astype(bool)].copy(); J['T']=J['T']*1.
MD,MF,MH=[np.average(J[c],weights=J.wt) for c in ('d1','ft','hp_to_1b')]
def XT(q): return pd.DataFrame({'third':(q.pos==5)*1.,'short':(q.pos==6)*1.,'log of the length':np.log(q.d1/115),'feet he went, 10':q.ft/10,'batter .1 s quicker':(MH-q.hp_to_1b)*10})
print('\nWILD THROWS to first by 2B, 3B, SS: %d throws, %d wild (joined); weighed means: length %.1f ft, went %.1f ft, batter %.3f s'%(len(J),J['T'].sum(),MD,MF,MH)); T=yrs(J,'T',XT,lambda q:q.wt/q.wt.mean())
J['infeet']=np.hypot(J.sx,J.sy)-np.hypot(J.ix,J.iy); J['side']=np.sqrt((J.ft**2-J.infeet**2).clip(lower=0)); MS=np.average(J.side,weights=J.wt); wf=lambda q:q.wt/q.wt.mean()
XS=lambda q:pd.DataFrame({'third':(q.pos==5)*1.,'short':(q.pos==6)*1.,'log of the length':np.log(q.d1/115),'came in, 10 ft':q.infeet.clip(lower=0)/10,'went back, 10 ft':(-q.infeet).clip(lower=0)/10,'went sideways, 10 ft':q.side/10,'batter .1 s quicker':(MH-q.hp_to_1b)*10})
print(' the run in two parts:'); yrs(J,'T',XS,wf)
XU=lambda q:XS(q).drop(columns=['came in, 10 ft','went back, 10 ft']); print(' the run sideways alone:'); U=yrs(J,'T',XU,wf); J['pu']=U.predict(sm.add_constant(XU(J),has_constant='add')); print('   deviance less the whole run\'s: %+.1f'%(U.deviance-T.deviance)); u_=U.params
print(' throws of 60 ft or more alone:'); yrs(J[J.d1>=60],'T',XT,lambda q:q.wt/q.wt.mean())
print(' the length alone (no who):'); yrs(J,'T',lambda q:XT(q).drop(columns=['third','short']),lambda q:q.wt/q.wt.mean())
J['p']=T.predict(sm.add_constant(XT(J),has_constant='add')); wm=lambda c,m:1000*np.average(J[c][m],weights=J.wt[m]); D=[60,90,105,120,135,175]
for p in (4,5,6): m=J.pos==p; print('  %-14s seen %5.1f  the form %5.1f    all plays %5.1f'%(PN[p],wm('T',m),wm('p',m),1000*(g[(g.tt==p)&(g.pos==p)&(g.tb==1)].pipe(lambda x:(x.k.eq('first')&x.E.eq('T')).mean()))))
for u,v in zip(D,D[1:]): m=(J.d1>=u)&(J.d1<v); print('  %3d to %3d ft  seen %5.1f  the form %5.1f'%(u,v,wm('T',m),wm('p',m)))
# the brief's sizes held (645: power 3.1, .35 a 10 ft, .09 a .1 s), only who is fitted
off=lambda q:3.1*np.log(q.d1/115)+.35*q.ft/10+.09*(MH-q.hp_to_1b)*10; XP=lambda q:pd.DataFrame({'const':1.,'third':(q.pos==5)*1.,'short':(q.pos==6)*1.}); Z=sm.GLM(J['T'],XP(J),family=sm.families.Binomial(),offset=off(J),var_weights=J.wt/J.wt.mean()).fit(); J['ph']=Z.predict(XP(J),offset=off(J))
print(" the brief's slopes held, who fitted:",Z.params.round(3).to_dict(),' deviance against the free fit %+.1f (3 more numbers there)'%(Z.deviance-T.deviance)); D=[0,60,90,105,120,135,175]
for u,v in zip(D,D[1:]): m=(J.d1>=u)&(J.d1<v); print('  %3d to %3d ft [%d]  seen %5.1f  free %5.1f  held %5.1f  sideways %5.1f'%(u,v,m.sum(),wm('T',m),wm('p',m),wm('ph',m),wm('pu',m)))
for p in (4,5,6):
    for u,v in ((0,90),(90,115),(115,135),(135,175)):
        m=(J.pos==p)&(J.d1>=u)&(J.d1<v)
        if m.sum()>200: print('    %s %3d to %3d ft [%d]  seen %5.1f  free %5.1f  held %5.1f  sideways %5.1f'%(PN[p],u,v,m.sum(),wm('T',m),wm('p',m),wm('ph',m),wm('pu',m)))
t=T.params; OUT['Th']={'const':Z.params['const'],'3B':Z.params['third'],'SS':Z.params['short'],'mean hp':MH}; OUT['U']={'const':u_['const'],'3B':u_['third'],'SS':u_['short'],'pow':u_['log of the length'],'side':u_['went sideways, 10 ft'],'hurry':u_['batter .1 s quicker'],'mean hp':MH}; OUT['T']={'const':t['const'],'3B':t['third'],'SS':t['short'],'pow':t['log of the length'],'ft':t['feet he went, 10'],'hurry':t['batter .1 s quicker'],'mean hp':MH}
# --- 3. flat rates
print('\nFLAT RATES of 1,000 throws (outs and lost)'); R=lambda m:(int(m.sum()),len(m),round(1000*m.mean(),1)); w=g[g.tb.notna()&(g.tt==g.pos)]; W=w.k.eq('first')&w.E.eq('T')
for ba in (1,2,3,4):
    for p in (1,2,3,4,5,6):
        m=(w.pos==p)&(w.tb==ba)
        if m.sum()>50: print('  %s to %d wild'%(PN[p],ba),R(W[m]))
    m=w.tb==ba; print('  all to %d wild'%ba,R(W[m]),' the catch missed',R((w.k.eq('first')&w.E.eq('C'))[m]))
# --- 4. the name: a choice with an error
e=g[g.k.eq('first')&g.on_1b.notna()].copy(); e['fc']=e.bs.str.startswith('FC'); e['kind']=e.E+np.where(e.E.eq('F'),'',e.b1.fillna(0).astype(int).astype(str))
print('\nWRITTEN A CHOICE, of 100 errors with a man on first: by kind and outs'); print((100*e.pivot_table(index='kind',columns='o',values='fc')).round(0).to_string()); print(e.pivot_table(index='kind',columns='o',values='fc',aggfunc='size').to_string())
x=e[(e.o<2)&e.kind.eq('F')]; print(' fumbles under two out by who',{PN[p]:R(x.fc[x.pos==p]) for p in (1,3,4,5,6)},' by bases',{int(o):R(x.fc[x.occ==o]) for o in (1,3,5,7)}); n=g[g.on_1b.isna()&g.k.eq('first')]; print(' nobody on first: written a choice',R(n.bs.str.startswith('FC')))
low=mlb(); low=low[~low.air&low.on_1b.notna()&(low.o<2)]; lf=low.k.eq('first'); print(' of 100 low balls with a man on first under two out: a choice with an error %.2f, reached on an error %.2f [%d]'%(100*(lf&low.bs.str.startswith('FC')).mean(),100*(lf&~low.bs.str.startswith('FC')).mean(),len(low)))
OUT['fc']={kk:x_.fc.mean() for kk,x_ in e[e.o<2].groupby('kind')}
json.dump({k:(v if not hasattr(v,'item') else v.item()) for k,v in OUT.items()},open('/root/w/r650/fit.json','w'),default=float)
