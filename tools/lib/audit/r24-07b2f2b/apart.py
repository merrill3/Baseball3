# 7b2f2b, 544b parts 1 to 4: the angle against the distance, six seasons, every base.   python3 -W ignore apart.py
from years_lib import *
B2=mid(J[(J.kind=='b2')]); C0=['lg','lg2']; print('SECOND BASE, the batter; estimates 10 to 90. ang: a step of 60 degrees, len: 50 ft of throw. plays',len(B2))
print('\n1. more plays: seasons apart'); rows=[('all six',B2),('2021 to 2023',B2[B2.old==1]),('2024 to 2026',B2[B2.old==0])]+[(str(y),B2[B2.y==y]) for y in sorted(B2.y.unique())]
for n,d in rows: print('  %-13s n %5d | alone: %s | both: %s'%(n,len(d),say(d,C0+['ang'],['ang']),say(d,C0+['ang','len'],['ang','len'])),'| tried less Savant by angle (0 60 80 100 120 up):',' '.join('%+.0f'%(100*np.average(g.tr-g.pp,weights=g.w)) for _,g in d.groupby(pd.cut(d.A,[0,60,80,100,120,181]))))
print('\n2. both in the fit'); X=['line','low','left']
for n,c in (('angle alone',['ang']),('length alone',['len']),('both',['ang','len']),('both, with line low left',['ang','len']+X),('length, with them',['len']+X),('angle, with them',['ang']+X)): r=fit(B2,C0+c); print('  %-26s'%n,say(B2,C0+c,c),'| log likelihood %.1f'%r[2])
print('  by part, both with line, low, left held:')
for n,m in (('the lines (38 up)',B2.line==1),('32 to 38',B2.p.abs().between(32,38)),('inside 32',B2.p.abs()<32),('center (inside 12)',B2.p.abs()<12),('low balls',B2.low==1),('14 to 28',B2.low==0),('low, lines',(B2.low==1)&(B2.line==1)),('low, inside 32',(B2.low==1)&(B2.p.abs()<32)),('14 up, lines',(B2.low==0)&(B2.line==1)),('14 up, inside 32',(B2.low==0)&(B2.p.abs()<32)),('left field side',B2.left==1),('right field side',B2.left==0),('batters under 27',B2.v<27),('28 up',B2.v>=28),('estimate under 40',B2.pp<.4),('60 up',B2.pp>.6)):
    d=B2[m]; print('   %-20s n %5d r %.2f |'%(n,len(d),np.corrcoef(d.ang,d.len)[0,1]),say(d,C0+['ang','len']+X,['ang','len']))
# how far the two can be told apart
r=np.corrcoef(B2.ang,B2.len)[0,1]; print('\n2d. how alike they are: r %.2f; an error in the joint fit is %.1f times the lone one'%(r,(1/(1-r*r))**.5),'| r by part: low %.2f, 14 up %.2f'%tuple(np.corrcoef(B2[B2.low==q].ang,B2[B2.low==q].len)[0,1] for q in (1,0)))
Lb=[0,140,170,200,230,260,300,420]; Ab=[0,40,60,75,90,105,120,181]; lab=lambda b:['%d-%d'%(b[i],b[i+1]) for i in range(len(b)-1)]
def grid(d,Lb=Lb,Ab=Ab,t=''):
    print('\n'+t+'\n  run-to-throw angle down, feet of throw across'); print('           '+' '.join('%-14s'%x for x in lab(Lb))+'  all')
    for i in range(len(Ab)-1): q=d[(d.A>=Ab[i])&(d.A<Ab[i+1])]; print('  %-8s '%lab(Ab)[i]+' '.join('%-14s'%cell(q[(q.L>=Lb[j])&(q.L<Lb[j+1])]) for j in range(len(Lb)-1))+'  '+cell(q))
    print('  all      '+' '.join('%-14s'%cell(d[(d.L>=Lb[j])&(d.L<Lb[j+1])]) for j in range(len(Lb)-1)))
grid(B2,t='2b, 2c. tried less the estimate (mended whole, so 0 is this kind of play\'s own middle), of 100 (error) plays: every ball'); grid(B2[B2.low==1],t='low balls'); grid(B2[B2.low==0],t='14 to 28 degrees')
print('\ninside one box: the slope left over, both terms together, in boxes of 30 ft (angle) and of 15 degrees (length), every box its own middle')
def inbox(d,cols,by): D=pd.get_dummies(by,dtype=float).iloc[:,1:]; D.columns=['z%d'%i for i in range(D.shape[1])]; q=pd.concat([d,D],axis=1); return say(q,C0+cols+list(D.columns),cols)
for n,d in (('all',B2),('low',B2[B2.low==1]),('14 up',B2[B2.low==0]),('lines',B2[B2.line==1]),('inside 32',B2[B2.p.abs()<32])): print('  %-10s angle within 15 ft boxes of length: %s | length within 10 degree boxes of angle: %s'%(n,inbox(d,['ang'],(d.L//15).clip(8,20)),inbox(d,['len'],(d.A//10).clip(2,16))))
print('\nshapes: does a bend in either leave the other? both with squares: ',end=''); q=B2.assign(a2=B2.ang**2,l2=B2.len**2,al=B2.ang*B2.len); print(say(q,C0+['ang','len','a2','l2'],['ang','len','a2','l2']),'| with their product:',say(q,C0+['ang','len','al'],['ang','len','al'])); print('  a step at 100 degrees and a step at 230 ft: ',say(q.assign(s1=(q.A>100)*1.,s2=(q.L>230)*1.),C0+['s1','s2'],['s1','s2']))
# noise in our angle and our distance: the plain ball's figures against the same balls played with the game's draws
sys.argv=['x']; from lib import load; P=pd.concat([load(),load('ih','hh')]); P=P[(P.h>0)&P.q_ang.notna()&P.q_d2.notna()&P.ang.notna()]; P=P[P.q_d2.between(140,340)]
Z=np.c_[np.ones(len(P)),(P.q_ang-90)/60,(P.q_d2-200)/50]; M=np.linalg.lstsq(Z,np.c_[(P.ang-90)/60,(P.d2-200)/50],rcond=None)[0]; print('\nour noise: a played ball\'s own angle and distance by the plain ball\'s: angle = %+.2f x plain angle %+.2f x plain length (r %.2f); length = %+.2f x angle %+.2f x length (r %.2f)'%(M[1,0],M[2,0],np.corrcoef(P.ang,P.q_ang)[0,1],M[1,1],M[2,1],np.corrcoef(P.d2,P.q_d2)[0,1]))
for n,d in (('all',B2),('low',B2[B2.low==1]),('14 up',B2[B2.low==0]),('lines',B2[B2.line==1]),('inside 32',B2[B2.p.abs()<32])): b,e,_=fit(d,C0+['ang','len']); t=np.linalg.solve(M[1:,:],np.array([b['ang'],b['len']])); print('  %-10s as fitted ang %+.2f len %+.2f | mended for that noise ang %+.2f len %+.2f'%(n,b['ang'],b['len'],*t))
# 3 and 4: every kind of play
print('\n3, 4. EVERY KIND OF PLAY, estimates 10 to 90: the angle and the length of its own throw, alone and together; d2 the pick-up from second beside them')
for k in KN:
    d=mid(J[J.kind==k]); c=C0+(['two'] if k not in('b2','b3') else []); d=d.assign(dd=d.dd)
    if k=='f3h': print('  %-30s n %5d; length %3.0f to %3.0f | %s'%(KN[k],len(d),*d.L.quantile([.1,.9]),say(d,c+['len'],['len']))); continue
    print('  %-30s n %5d; angle %3.0f to %3.0f, length %3.0f to %3.0f (10, 90%%), r %+.2f | %s | %s | both %s'%(KN[k],len(d),*d.A.quantile([.1,.9]),*d.L.quantile([.1,.9]),np.corrcoef(d.A,d.L)[0,1],say(d,c+['ang'],['ang']),say(d,c+['len'],['len']),say(d,c+['ang','len'],['ang','len'])),('| and d2: '+say(d,c+['ang','len','dd'],['ang','len','dd'])) if k!='b2' else '')
for k in ('b3','s13','s2h','d1h'): grid(mid(J[J.kind==k]),Lb=[0,170,200,230,260,290,320,420],t=KN[k])
print('\n3. where he runs at the base (angle under 60), tried less the estimate by the length of the throw; and Savant\'s raw figure, before mending'); W=[0,140,170,200,230,260,290,320,420]; print('  %-32s'%''+' '.join('%-14s'%x for x in lab(W)))
for k in KN: d=mid(J[(J.kind==k)&((J.A<60)|(J.kind=='f3h'))]); print('  %-32s'%KN[k]+' '.join('%-14s'%cell(d[(d.L>=W[i])&(d.L<W[i+1])]) for i in range(len(W)-1))); print('  %-32s'%'   raw: Savant > happened'+' '.join('%-14s'%('%3.0f>%3.0f'%tuple(100*np.average(q[c],weights=q.w) for c in ('pp','tr')) if len(q)>=15 else '.') for q in (d[(d.L>=W[i])&(d.L<W[i+1])] for i in range(len(W)-1))))
print('  slope of length there: '+' | '.join('%s %s'%(k,say(d,C0+['len'],['len'])) for k,d in ((k,mid(J[(J.kind==k)&((J.A<60)|(J.kind=='f3h'))])) for k in KN)))
print('  long throw left out (under 200 ft): the angle\'s slope '+' | '.join('%s %s n %d'%(k,say(d,C0+['ang'],['ang']),len(d)) for k,d in ((k,mid(J[(J.kind==k)&(J.L<200)])) for k in ('b2','s13','s2h'))))
g=mid(J[J.kind!='f3h']); D=pd.get_dummies(g.kind+g.two.astype(str),dtype=float); cols=[]
for i,c in enumerate(D.columns): g['i%d'%i]=D[c]; g['g%d'%i]=D[c]*g.lg; g['h%d'%i]=D[c]*g.lg2; cols+=(['i%d'%i] if i else [])+['g%d'%i,'h%d'%i]
print('\nall five kinds in one fit (each its own middle and bend), n %d: %s; r %.2f'%(len(g),say(g,cols+['ang','len'],['ang','len']),np.corrcoef(g.ang,g.len)[0,1])); n=g[g.kind!='b2']; print('  without second base, n %d: %s'%(len(n),say(n,[c for c in cols if n[c].abs().sum()>0]+['ang','len'],['ang','len'])))
print('\nseconds: a runner\'s ft/s moves Savant\'s estimate by (logit), what that is in time (his whole way at speed | the last 90 ft), and so the ramp of the angle (none to 60 degrees, whole at 120) and 50 ft of throw, both in the fit')
J['rmp']=np.clip((J.A-60)/60,0,1)
for k,ft in (('b2',180),('s13',170),('s2h',165),('b3',270),('d1h',260)):
    d=J[(J.kind==k)&J.pr.between(.05,.95)&J.pf.between(.05,.95)&J.vr.notna()]; s=np.polyfit(d.vr,lgt(d.pf)-lgt(d.pr),1)[0]; m=mid(J[J.kind==k]); c=C0+(['two'] if k not in('b2','b3') else []); b,e,_=fit(m,c+['rmp','len']); t=[ft/27.5**2,90/27.5**2]; print('  %-4s %.2f, %.2f to %.2f s | ramp %+.2f (%.2f): %+.2f to %+.2f s | 50 ft %+.2f (%.2f): %+.2f to %+.2f s'%(k,s,t[1],t[0],b['rmp'],e['rmp'],b['rmp']/s*t[1],b['rmp']/s*t[0],b['len'],e['len'],b['len']/s*t[1],b['len']/s*t[0]))
