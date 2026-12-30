# 7b2f24 (693), part 1: from 692's count to 690's, a change a step; then the fair ruler.   python3 -I -W ignore p1.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib24 import *
k=1000; m=placed(mlb()); m['f'],m['near']=aside(m,spots(m,True)); O={}
for a in ('t5','hb3'):
    o=ours(a); c=o[o.la<9.5].copy(); c['f'],c['near']=aside(c,spots(c,False)); O[a]=(o,c)
o0,o=O['t5']; h=O['hb3'][1]; m['end']=np.where(m.of&(m.man<7),8,m.man); o['end']=o.man
print('MLB %d, ours %d (%d under 10). off a glove to an outfielder, MLB of 1,000: '%(len(m),len(o),len(o0)),{n:round(k*(m.of&(m.man==p)).mean(),2) for p,n in ((1,'pitcher'),(2,'catcher'))+N4},'by year',['%.1f'%(k*(m.of&m.man.between(3,6))[m.y==y].mean()) for y in Y],'| tracked %.0f of 100'%(100*m.trk[m.man.between(3,6)].mean()))
inf=lambda d:d.end<7; i4=lambda d:d.end.between(3,6)
box=lambda z,w=0:(np.digitize(z.ev,[70,75,80,85,90,95,100,105])*4+np.digitize(z.la,[-5,1.5,6.5]))*4+z.L*2+held(z.bases)+144*((z.near-3)*6+np.digitize(z.f,[3,6,10,15,20]))
def wt(m,c): a,b=box(m).value_counts(normalize=True),box(c).value_counts(normalize=True); return box(c).map(a/b).fillna(0).values
o['w']=wt(m,o); h['w']=wt(m,h); h['end']=h.man; m['w']=1.; o0['w']=1.
def sz(d,s,w=False): return k*(d.w*s(d)).sum()/d.w.sum() if w else k*s(d).mean()
def line(n,fm,fo,oo=o,w=False,mm=m):
    r=[]
    for p,_ in N4: A=yr(lambda d:sz(d,lambda d:fm(d,p)),mm); B=yr(lambda d:sz(d,lambda d:fo(d,p),w),oo); r.append('%5.1f %5.1f %+5.1f (%.1f)'%(A[0],B[0],B[0]-A[0],np.hypot(A[1],B[1])))
    print('%-44s'%n+' | '.join(r))
print('hits: MLB, ours, less, error:  first | second | third | short')
raw=lambda d,p:(d.man==p)&d.hit; e=lambda d,p:(d.end==p)&d.hit; ne=lambda d,p:i4(d)&(d.near==p)&d.hit; na=lambda d,p:inf(d)&(d.end>0)&(d.near==p)&d.hit
line('0 as 692',raw,raw,o0); line('1 ours under 9.5',raw,raw); line('2 off a glove to the outfield is through',e,e); line('3 by the nearest spot, the four',ne,ne); line('4 pitcher and catcher in',na,na); line('5 on MLB\'s mix',na,na,o,True); line('  (hb3, same as 5)',na,na,h,True)
R=dict(first=(7.1,2.2,-1.2),second=(12.5,.4,4.9),third=(23.,-.6,-2.6),short=(18.7,-.3,6.4)); print('6 printed by 667/690: MLB, hb3, t5:',R)
print('check on 667: outs, hits, through by nearest spot and by feet, less MLB, on the mix (667/690 printed: hb3 outs +1.2 +2.8 +6.4 +3.9; t5 -.4 -4.9 +3.5 -6.2; t5 by feet -3.4 -3.3 -2.7 -.7 +2.1)')
for nm,d in (('hb3',h),('t5',o)):
    for n,q in (('outs',lambda d:(d.end<7)&~d.hit&~d.err),('hits',lambda d:inf(d)&d.hit),('through',lambda d:(d.end>6)&d.hit)): print('  %s %-8s'%(nm,n),' '.join('%+.1f'%(sz(d,lambda z:q(z)&(z.near==p),True)-sz(m,lambda z:q(z)&(z.near==p))) for p,_ in N4),'| feet',' '.join('%+.1f'%(sz(d,lambda z:q(z)&z.f.between(a,b,inclusive='left'),True)-sz(m,lambda z:q(z)&z.f.between(a,b,inclusive='left'))) for a,b in ((0,3),(3,6),(6,10),(10,15),(15,20),(20,99))))
print('t5 less hb3 as they fall, by nearest spot, by who ended with it: '); 
for p,n in N4: print('  %-7s'%n,' '.join('%s %+.1f'%(x,k*(na(o,p)&(o.end==q)).mean()-k*(na(h,p)&(h.end==q)).mean()) for q,x in ((1,'pitcher'),(2,'catcher'))+N4))
print('MLB, ours (step 4) by nearest spot, by who:'); 
for p,n in N4: print('  %-7s'%n,' '.join('%s %.1f %.1f;'%(x,k*(na(m,p)&(m.end==q)).mean(),k*(na(o,p)&(o.end==q)).mean()) for q,x in ((1,'pitcher'),(2,'catcher'))+N4))
print('\nTHE FAIR RULER (ended with it; ours on MLB\'s mix with place):')
out=lambda d,p:(d.end==p)&~d.hit&~d.err; er=lambda d,p:(d.end==p)&d.err; hd=lambda d,p:d.end==p; line('had',hd,hd,o,True); line('outs',out,out,o,True); line('hits',e,e,o,True); line('errors',er,er,o,True); line('hits and errors',lambda d,p:e(d,p)|er(d,p),lambda d,p:e(d,p)|er(d,p),o,True); line('hits, not weighted',e,e)
for n,q in (('hits of 100 had',lambda d:d.hit),('errors of 100 had',lambda d:d.err)):
    r=[]
    for p,_ in N4: f=lambda d:100*(d.w*(q(d)&(d.end==p))).sum()/(d.w*(d.end==p)).sum(); A,B=yr(f,m),yr(f,o); r.append('%.1f (%s) %.1f %+.1f (%.1f)'%(A[0],' '.join('%.1f'%v for v in A[2]),B[0],B[0]-A[0],np.hypot(A[1],B[1])))
    print(n,' | '.join(r))
for q,x in ((1,'pitcher'),(2,'catcher')): print(x,' '.join('%s %.1f %.1f;'%(n,sz(m,lambda d:f(d,q)),sz(o,lambda d:f(d,q),True)) for n,f in (('had',hd),('outs',out),('hits',e),('errors',er))))
print('\nouts of 1,000 by feet from the nearest spot, MLB, ours on the mix, less (error): the four | pitcher and catcher | all;  hits: four | p,c | through')
for lo,hi in ((0,3),(3,6),(6,10),(0,10),(10,15),(15,20),(20,99)):
    b=lambda d:(d.f>=lo)&(d.f<hi); r=[]
    for g in (lambda d:i4(d)&~d.hit&~d.err,lambda d:d.end.between(1,2)&~d.hit&~d.err,lambda d:~d.hit&~d.err,lambda d:i4(d)&d.hit,lambda d:d.end.between(1,2)&d.hit,lambda d:(d.end>6)&d.hit): A=yr(lambda d:sz(d,lambda d:b(d)&g(d)),m); B=yr(lambda d:sz(d,lambda d:b(d)&g(d),True),o); r.append('%.1f %.1f %+.1f (%.1f)'%(A[0],B[0],B[0]-A[0],np.hypot(A[1],B[1])))
    print('  %d-%d '%(lo,hi)+' | '.join(r))
print('of the four, outs within 10 ft by man:'); w=lambda d,p:(d.f<10)&out(d,p); line('  outs within 10 ft, who had it',w,w,o,True)
