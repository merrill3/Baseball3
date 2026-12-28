# 7b2f2b, 544b, after apart.py was read (so these are looks, not tests told beforehand): the angle as a ramp and as steps; first to third with its rivals held; doubles against singles.   python3 -W ignore apart2.py
from years_lib import *
J['rmp']=np.clip((J.A-60)/60,0,1); J['ran']=(J.ranft-60)/30; J['wl']=(J.wall>0)*1.; J['deep']=((np.hypot(J.x,J.yy))>330)*1.; J['cf']=(J.pos==8)*1.; J['rf']=(J.pos==9)*1.; J['r2']=J.on_2b.notna()*1.; J['vv']=J.vr-27.5; J['aa']=(J.arm.fillna(88)-88)/5
def sp(d,c,kn): q=d.copy(); n=[]; 
def steps(d,c,b,t): q=pd.get_dummies(pd.cut(d[c],b,labels=False),dtype=float).iloc[:,1:]; q.columns=[t+str(int(i)) for i in q.columns]; return pd.concat([d,q],axis=1),list(q.columns)
Ab=[-1,30,50,65,80,95,110,125,181]; Lb=[0,140,160,180,200,220,240,260,300,450]
print('1. steps of each (free of any shape): log likelihood gained by the angle\'s steps, the length\'s, both; what each adds to the other (chi square, terms; 2 a term is luck\'s edge)')
def ll(d,c): return fit(d,c)[2]
for k in ('b2','b3','s13','s2h','d1h'):
    for n,m in (('all',J.la<99),('low',J.la<14),('14 up',J.la>=14)):
        d=mid(J[(J.kind==k)&m]); 
        if len(d)<400: continue
        c=['lg','lg2']+(['two'] if d.two.std()>0 else []); q,a=steps(d,'A',Ab,'a'); q,l=steps(q,'L',Lb if k=='b2' else [0,170,190,210,230,250,270,290,320,350,450],'l'); z=ll(q,c); A,L,B=ll(q,c+a),ll(q,c+l),ll(q,c+a+l); print('  %-4s %-6s n %5d | angle %+6.0f length %+6.0f both %+6.0f | angle over length %4.0f on %d terms; length over angle %4.0f on %d'%(k,n,len(d),2*(A-z),2*(L-z),2*(B-z),2*(B-L),len(a),2*(B-A),len(l)))
print('\n2. the angle as a ramp (none to 60 degrees, whole at 120), with length')
for k in ('b2','s13','s2h','b3','d1h'):
    for n,m in (('all',J.la<99),('low',J.la<14),('14 up',J.la>=14)): d=mid(J[(J.kind==k)&m]); c=['lg','lg2']+(['two'] if d.two.std()>0 else []); print('  %-4s %-6s n %5d r %.2f | %s | with line low left: %s'%(k,n,len(d),np.corrcoef(d.rmp,d.len)[0,1],say(d,c+['rmp','len'],['rmp','len']),say(d,c+['rmp','len','line','low','left'],['rmp','len'])))
print('\n3. first to third on a single, the angle and the length with rivals held'); s=mid(J[J.kind=='s13']); c=['lg','lg2','two']
for n,x in (('nothing else',[]),('the fielder (center, right)',['cf','rf']),('feet he ran to the ball',['ran']),('low, line',['low','line']),('a man on second too',['r2']),('runner speed, arm',['vv','aa']),('all of them',['cf','rf','ran','low','line','r2','vv','aa'])): print('  %-28s'%n,say(s,c+['ang','len']+x,['ang','len']+x))
for n,m in (('left field',s.pos==7),('center',s.pos==8),('right field',s.pos==9),('nobody on second',s.r2==0),('a man on second',s.r2==1),('no or one out',s.two==0),('two out',s.two==1),('low',s.low==1),('14 up',s.low==0),('2021 to 2023',s.old==1),('2024 to 2026',s.old==0),('estimate under 40',s.pp<.4),('40 up',s.pp>=.4)): d=s[m]; print('  %-20s n %5d r %+.2f |'%(n,len(d),np.corrcoef(d.ang,d.len)[0,1]),say(d,(c if d.two.std()>0 else c[:2])+['ang','len'],['ang','len']))
print('\n4. second to home on a single, the same'); s=mid(J[J.kind=='s2h'])
for n,x in (('nothing else',[]),('all of them',['cf','rf','ran','low','line','vv','aa'])): print('  %-28s'%n,say(s,c+['ang','len']+x,['ang','len']+x))
for n,m in (('left field',s.pos==7),('center',s.pos==8),('right field',s.pos==9),('no or one out',s.two==0),('two out',s.two==1),('low',s.low==1),('14 up',s.low==0)): d=s[m]; print('  %-20s n %5d r %+.2f |'%(n,len(d),np.corrcoef(d.ang,d.len)[0,1]),say(d,(c if d.two.std()>0 else c[:2])+['ang','len'],['ang','len']))
print('\n5. second base with rivals held'); s=mid(J[J.kind=='b2']); c=['lg','lg2']
for n,x in (('nothing else',[]),('feet he ran',['ran']),('the wall, deep',['wl','deep']),('runner speed, arm',['vv','aa']),('all',['cf','rf','ran','low','line','wl','deep','vv','aa'])): print('  %-28s'%n,say(s,c+['ang','len']+x,['ang','len']+x),'| ramp:',say(s,c+['rmp','len']+x,['rmp','len']))
print('\n6. on doubles (third, home): balls that reach the wall apart, and by who has it')
for k in ('b3','d1h'):
    s=mid(J[J.kind==k]); c=['lg','lg2']+(['two'] if s.two.std()>0 else [])
    for n,m in (('no wall',s.wl==0),('off or to the wall',s.wl==1),('left field',s.pos==7),('center',s.pos==8),('right field',s.pos==9),('low',s.low==1),('14 up',s.low==0),('length under 300',s.L<300),('300 up',s.L>=300)): d=s[m]; print('  %-4s %-20s n %5d r %+.2f |'%(k,n,len(d),np.corrcoef(d.ang,d.len)[0,1]),say(d,c+['ang','len'],['ang','len'])) if len(d)>150 else None
print('\n7. doubles only: are those plays picked by where the ball really went? kept: balls our plain ball makes a clear double or more (ball back .5 s or more after the batter; both our own figures)')
J['ours2']=J.back2-J.bat2
for k in ('b3','d1h'):
    s=mid(J[J.kind==k]); c=['lg','lg2']+(['two'] if s.two.std()>0 else [])
    for n,m in (('ours short of a double',s.ours2<0),('0 to .5',s.ours2.between(0,.5)),('.5 to 1.2',s.ours2.between(.5,1.2)),('1.2 up',s.ours2>1.2)): d=s[m]; print('  %-4s %-24s n %5d, angle %3.0f to %3.0f |'%(k,n,len(d),*d.A.quantile([.1,.9])),say(d,c+['ang','len'],['ang','len']),'| tried less Savant %+.0f'%(100*np.average(d.tr-d.pp,weights=d.w)))
for k in ('s13','s2h'):
    s=mid(J[J.kind==k]); c=['lg','lg2','two']
    for n,m in (('ours a clear single (-.5)',s.ours2<-.5),('nearer than that',s.ours2>=-.5)): d=s[m]; print('  %-4s %-24s n %5d, angle %3.0f to %3.0f |'%(k,n,len(d),*d.A.quantile([.1,.9])),say(d,c+['ang','len'],['ang','len']))
print('\n8. time or willingness? among runners who TRIED, the chance to be safe, Savant\'s estimate held (every estimate under 97). If the angle only made runners bolder, more would be out; if it costs the fielder time, as many or fewer')
for k in ('b2','s13','s2h','d1h','b3'):
    d=J[(J.kind==k)&(J.tr==1)&J.pp.between(.03,.97)]; c=['lg','lg2']+(['two'] if d.two.std()>0 else []); q=[(u,v,d[(d.A>=u)&(d.A<v)]) for u,v in ((0,60),(60,90),(90,120),(120,181))]
    print('  %-4s tries %5d, out %4d | ramp alone %s | len alone %s | both %s | left %s | out of 100, by angle 0 60 90 120 up: %s'%(k,len(d),(d.made==0).sum(),*[fitm for fitm in (say(d,c+['rmp'],['rmp'],'made'),say(d,c+['len'],['len'],'made'),say(d,c+['rmp','len'],['rmp','len'],'made'),say(d,c+['rmp','len','left'],['left'],'made'))],' '.join('%.0f (%d; Savant %.0f)'%(100*(1-np.average(x.made,weights=x.w)),len(x),100*(1-np.average(x.pp,weights=x.w))) if len(x)>30 else '.' for u,v,x in q)))
    for lo,hi in ((.03,.3),(.3,.7),(.7,.97)): x=d[d.pp.between(lo,hi)]; print('        estimate %2.0f to %2.0f: out of 100 tries, angle under 90 | 90 up: %s'%(100*lo,100*hi,' | '.join('%.0f (%d)'%(100*(1-np.average(y.made,weights=y.w)),len(y)) if len(y)>20 else '.' for y in (x[x.A<90],x[x.A>=90]))),'; left half | right half: '+' | '.join('%.0f (%d)'%(100*(1-np.average(y.made,weights=y.w)),len(y)) if len(y)>20 else '.' for y in (x[x.left==1],x[x.left==0])))
print('\n9. fair to the length: the angle\'s ramp with the length free in steps; the length with the angle free in steps, under 200 ft and over it (a long throw should cost over 200, 230 ft); and only the balls he runs away from (angle 100 up)')
J['near']=np.minimum(J.L-200,0)/50; J['farr']=np.maximum(J.L-200,0)/50; J['far2']=np.maximum(J.L-230,0)/50
for k in ('b2','s13','s2h'):
    for n,m in (('all',J.la<99),('low',J.la<14),('14 up',J.la>=14)):
        d=mid(J[(J.kind==k)&m]); c=['lg','lg2']+(['two'] if d.two.std()>0 else []); q,l=steps(d,'L',Lb if k=='b2' else [0,170,190,210,230,250,270,290,320,350,450],'l'); q,a=steps(q,'A',Ab,'a'); z=d[d.A>=100]
        print('  %-4s %-6s ramp, length free: %s | angle free: up to 200 ft %s | up to 200, 200 on (50 ft each) with the ramp: %s | angle 100 up n %4d: %s'%(k,n,say(q,c+['rmp']+l,['rmp']),say(q,c+['near','farr']+a,['near','farr']),say(d,c+['rmp','near','farr'],['rmp','near','farr']),len(z),say(z,c+['len'],['len'])))
