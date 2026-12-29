# 7b2y parts 2 and 3: what a fumble and a wild throw rise with, on the ground; MLB by year, ours beside.   python3 -I -W ignore part2b.py > out/part2b.txt   (after part2a.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib645 import *
import statsmodels.api as sm
g=pd.read_pickle('/root/w/g.pkl'); j=pd.read_pickle('/root/w/j645.pkl'); og=pd.read_pickle('/root/w/g645.pkl'); Y=[2024,2025,2026]
for d in (og,): d['F']=d.k.eq('first')&d.E.eq('F'); d['T']=d.k.eq('first')&d.E.eq('T'); d['cls']='x'
og['on1']=og.occ.astype(int)&1
j=j[(~j.air)&j.pos.between(3,6)].copy(); j=j.merge(g[['game_pk','at_bat_number','F','T1','tt','tk','tb']],on=['game_pk','at_bat_number'],how='left',suffixes=('','_g')); j['F']=j.F.fillna(False).astype(bool); j['T1']=j.T1.fillna(False).astype(bool); j['T']=j.E.eq('T')&(j.by==j.pos)&j.k.isin(['first','hit'])
# the join keeps errors, outs and hits at different rates: weigh each back
def cls(d): return np.where(d.k.eq('first'),'e',np.where(d.hit.astype(bool),'h','o'))
g['cls']=cls(g); j['cls']=cls(j); a=g[g.pos.between(3,6)].groupby(['pos','cls']).size(); z=j.groupby(['pos','cls']).size(); j['wt']=[(a/z)[k] for k in zip(j.pos,j.cls)]; print('weights',(a/z).round(2).to_dict())
j=j[j.sprint_speed.notna()&j.hp_to_1b.notna()]
def wr(d,c,y='y'):
    if d is None or len(d)<150: return '      -         '
    w=d.wt if 'wt' in d else pd.Series(1.,d.index); p=np.average(d[c],weights=w); s=np.sqrt(np.average((d[c]-p)**2,weights=w)*(w**2).sum())/w.sum(); q=d.assign(a=d[c]*w,w_=w).groupby(y)[['a','w_']].sum(); q=q.a/q.w_; z=q.std()/np.sqrt(len(q)); return '%5.1f (%.1f) [%s]'%(1000*p,1000*max(s,z),' '.join('%.0f'%(1000*v) for v in q))
def tab(lab,cuts,col,c,M,Oo,labs=None,mm=None):
    print('\n'+lab+'  (of 1,000; one error; years or seeds; MLB then ours)')
    for i in range(len(cuts)-1):
        f=lambda d:d[(d[col]>=cuts[i])&(d[col]<cuts[i+1])]
        print('  %-18s MLB %-32s ours %s'%(labs[i] if labs else '%g to %g'%(cuts[i],cuts[i+1]),wr(f(M),c),wr(f(Oo),c)))
gi=g[g.pos.between(3,6)]; oi=og[og.pos.between(3,6)]
print('\n===== FUMBLES, first, second, third and short together =====')
tab('by exit speed',[0,70,80,90,95,100,105,130],'ev0','F',gi,oi)
for p in (3,4,5,6): tab('by exit speed, '+PN[p],[0,80,95,105,130],'ev0','F',gi[gi.pos==p],oi[oi.pos==p])
tab('by how far he went, feet',[0,5,10,15,20,30,99],'ft','F',j,oi)
for p in (4,5,6): tab('by how far, '+PN[p],[0,8,16,99],'ft','F',j[j.pos==p],oi[oi.pos==p])
print('\nby which way he went (Savant\'s word), MLB: toward third is the backhand for second, third and short (all throw right)')
for p in (4,5,6): print('  ',PN[p],{w:wr(j[(j.pos==p)&(j.way==w)],'F') for w in ('In','Lateral-3B','Lateral-1B')})
print('   far only (10 ft or more):'); 
for p in (4,5,6): print('  ',PN[p],{w:wr(j[(j.pos==p)&(j.way==w)&(j.ft>=10)],'F') for w in ('In','Lateral-3B','Lateral-1B')})
print('\nby Savant\'s own chance that the ball is an out'); tab('chance of an out, of 100',[0,.5,.7,.85,.95,1.01],'esr','F',j,oi.assign(esr=-1))
sp=lambda d:d; tab("by the batter's speed, ft/s",[20,26,27,28,29,31],'sprint_speed','F',gi,oi.rename(columns={'spd':'sprint_speed'}))
tab('by the time he had left when he had it (the batter\'s time to first less the ball\'s), s',[-9,2,2.4,2.8,3.2,9],'left','F',j,oi)
tab('by our ball\'s time to him, s',[0,.9,1.2,1.5,2,9],'tm','F',j,oi)
print('\n===== WILD THROWS, a throw to first by second, third, short (no fumble; lost the out or on an infield hit) =====')
jt=j[(j.pos>=4)&~j.F&((j.b1.eq(1)&j['T'])|(j.k.eq('hit')&j['T'])|(j.tb.eq(1)&~j['T'])|(j.hit.astype(bool)&~j['T']))].copy(); jo=jt[~jt.hit.astype(bool)]
ot=og[(og.pos>=4)&~og.F&og.b.eq(1)&(og.car==0)]
print('first the plays he got or lost by an error (no hits), then with every infield hit he fielded in (a floor: on some no throw was made)')
for lab,M in (('outs and errors',jo),('with infield hits',jt)):
    print('\n--',lab); tab('by length, ft',[60,90,105,120,135,170],'d1','T',M,ot); tab('by the time to spare on our clock, s',[-9,-.3,0,.3,.6,.9,1.3,9],'slack','T',M,ot); tab('by the angle between his run and the throw (0 toward first, 180 away), 8 ft or more',[0,45,90,135,181],'ang','T',M[M.ft>=8],ot[ot.ft>=8]); tab('by how far he went, ft',[0,8,16,24,99],'ft','T',M,ot)
print('\nby length within a position (outs and errors)')
for p in (4,5,6): tab(PN[p],[60,95,115,135,170],'d1','T',jo[jo.pos==p],ot[ot.pos==p])
print('\nby time to spare within a position (outs and errors; then with infield hits)')
for p in (4,5,6): tab(PN[p],[-9,.2,.6,1,9],'slack','T',jo[jo.pos==p],ot[ot.pos==p]); tab(PN[p]+' with hits',[-9,.2,.6,1,9],'slack','T',jt[jt.pos==p],ot[ot.pos==p])
print('\n===== ALL AT ONCE (logistic; each step\'s effect on the odds, with one error; every year alone, then together) =====')
def lg(d,y,X):
    A=sm.add_constant(X.astype(float)); r=sm.GLM(d[y].astype(float),A,family=sm.families.Binomial(),freq_weights=None,var_weights=d.wt if 'wt' in d else None).fit(); return r.params,r.bse
def both(name,d,y,fx,yy):
    print('\n'+name); R=[lg(q,y,fx(q)) for q in [d[d.y==v] for v in yy]+[d]]
    for c in R[-1][0].index: print('  %-34s %+.2f (%.2f)   years %s'%(c,R[-1][0][c],max(R[-1][1][c],np.std([r[0][c] for r in R[:-1]],ddof=1)/np.sqrt(len(yy))),' '.join('%+.2f'%r[0][c] for r in R[:-1])))
def XF_(q): return pd.DataFrame({'exit speed, 10 mph over 90':(q.ev0-90).clip(lower=0)/10,'exit speed, 10 mph under 90':(90-q.ev0).clip(lower=0)/10,'feet he went, 10':q.ft/10,'came in':(q.way=='In')*1.,'backhand':((q.way=='Lateral-3B')&(q.pos>3))*1.,'batter 1 ft/s faster':q.sprint_speed-27.5,'third':(q.pos==5)*1.,'short':(q.pos==6)*1.,'first':(q.pos==3)*1.,'a man on first':q.on_1b.notna()*1.,'two out':(q.o==2)*1.})
both('MLB fumbles',j[j.ev0.notna()],'F',XF_,Y)
def OF_(q): return pd.DataFrame({'exit speed, 10 mph over 90':(q.ev0-90).clip(lower=0)/10,'exit speed, 10 mph under 90':(90-q.ev0).clip(lower=0)/10,'feet he went, 10':q.ft/10,'batter 1 ft/s faster':q.spd-27.5,'third':(q.pos==5)*1.,'short':(q.pos==6)*1.,'first':(q.pos==3)*1.,'a man on first':q.on1*1.,'a dive':q.dive.fillna(0)*1.,'Hands (log of the multiplier)':np.log(q.hands.astype(float))})
both('our fumbles',oi,'F',OF_,[631,632,633,634])
def XT(q): return pd.DataFrame({'length, 10 ft':(q.d1-115)/10,'time to spare, each .1 s less under .8':(.8-q.slack).clip(lower=0)*10,'running away from first (angle, 45 deg)':np.where(q.ft>=5,q.ang,90)/45-2,'feet he went, 10':q.ft/10,'third':(q.pos==5)*1.,'short':(q.pos==6)*1.,'two out':(q.o==2)*1.})
both('MLB wild throws to first (outs and errors)',jo[jo.slack.notna()],'T',XT,Y); both('MLB wild throws to first (with infield hits)',jt[jt.slack.notna()],'T',XT,Y); both('our wild throws to first',ot,'T',XT,[631,632,633,634])
print('\n===== IS A WILD THROW (OR A FUMBLE) A HURRIED ONE? The batter\'s own time to first does not move the ball or the fielder, so it stands alone =====')
def XH(q): return pd.DataFrame({'batter .1 s quicker to first':(4.45-q.hp_to_1b)*10,'the ball .1 s longer on its way':(q.tm-1.5)*10,'length, 10 ft':(q.d1-115)/10,'feet he went, 10':q.ft/10,'running away from first (angle, 45 deg)':np.where(q.ft>=5,q.ang,90)/45-2,'third':(q.pos==5)*1.,'short':(q.pos==6)*1.})
both('MLB wild throws to first (outs and errors)',jo[jo.slack.notna()],'T',XH,Y); both('MLB wild throws to first (with infield hits)',jt[jt.slack.notna()],'T',XH,Y); both('MLB fumbles, the same',j[j.slack.notna()&(j.pos>=4)],'F',XH,Y)
print('\nwild throws to first by the batter\'s time to first, s (outs and errors; with hits)'); tab('outs and errors',[3.9,4.25,4.35,4.45,4.55,4.7,5.2],'hp_to_1b','T',jo,ot.rename(columns={'tb':'hp_to_1b'}))
tab('with hits',[3.9,4.25,4.35,4.45,4.55,4.7,5.2],'hp_to_1b','T',jt,ot.rename(columns={'tb':'hp_to_1b'}))
both('MLB wild throws to first, nobody on (with infield hits)',jt[jt.slack.notna()&(jt.occ==0)],'T',XH,Y)
