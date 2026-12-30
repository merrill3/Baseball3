# 7b2f26 (695), part 2: the paper fit on t5's own balls.   python3 -I -W ignore fit26.py   (writes the arm t6.json)
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib26 import *
m=mlb26(); m4=m[m.end.between(3,6)]; o=ours26('t5',m); o=o[o.man.between(3,6)].reset_index(drop=True); wf=o.wf.values; man=o.man.values; ev=o.ev.values; BD=[(80,90),(90,100),(100,200)]
print('of 100 balls had by the four: misplayed %.1f; a dropped liner %.1f; misplayed, all safe, had he held it an out %.1f; errors %.1f of which wild throws %.1f'%tuple(100*np.average(x,weights=wf) for x in ((o.lost>0)&(o['drop']==0),o['drop']>0,o.el==1,o.err,o.err&(o.el==0))))
T=[rM(m,(m.end==p)&(m.ev>=80),HE) for p in P4]; B=[rM(m,m.end.between(3,6)&(m.ev>=a)&(m.ev<b),HE) for a,b in BD]; E=rM(m,m.end.between(3,6),ER)
def got(L):
    w,h,e=paper(o,L); w=w*wf; x=h+e; return [rO(o,(man==p)&(ev>=80),x,w) for p in P4],[rO(o,(ev>=a)&(ev<b),x,w) for a,b in BD],rO(o,man>0,e,w)
def res(v):
    A,C,D=got(dict(at=dict(zip(P4,v[:4])),ev=v[4],err=v[5])); a=[(x[0]-y[0])/y[1] for x,y in zip(A,T)]; c=np.array([x[0]-y[0] for x,y in zip(C,B)]); c=(c-c.mean())/np.mean([y[1] for y in B]); return np.r_[a,c,(D[0]-E[0])/E[1]]
s=least_squares(res,[.11,.08,.17,.08,.1,.3],bounds=([0]*4+[-.3,0],[.8]*4+[1,1])); v=s.x; J=np.linalg.inv(s.jac.T@s.jac)**.5 if 0 else np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac))); L=dict(at={p:round(x,4) for p,x in zip(P4,v[:4])},ev=round(v[4],3),err=round(v[5],3)); print('levels first, second, third, short; slope; share:',np.round(v,3),'errors',np.round(J,3))
for t,l in (('t5',None),('paper',L)):
    A,C,D=got(l); print(t,'hits and errors of 100 had, 80 up:',' '.join('%.1f'%x[0] for x in A),'| 80 90 100:',' '.join('%.1f'%x[0] for x in C),'| errors of 100: %.2f'%D[0])
print('MLB',' '.join('%.1f (%.1f)'%x[:2] for x in T),'|',' '.join('%.1f (%.1f)'%x[:2] for x in B),'| %.2f (%.2f)'%E[:2])
w=paper(o,L)[0]; a=relM(m); b=relO(o,w); b0=relO(o)
F=dict(back=lambda k:lambda z:k[0]+k[1]*z.back,feet=lambda k:lambda z:k[0]+k[1]*np.maximum(0,z.td-40),flat=lambda k:lambda z:k[0]+k[1]*z.man.isin([3,4])); r=np.random.default_rng(5)
s4=lambda b,f=None:np.array([shift(a[a.man==p],b[b.man==p],None if f is None else t1new(b,f)[b.man==p]) for p in P4]); er=np.std([[shift(a[a.man==p].sample(frac=1,replace=True,random_state=r.integers(1e9)),b[b.man==p]) for p in P4] for _ in range(20)],axis=0)
print('\nseconds to take off, first second third short: t5',np.round(s4(b0),3),'with the new misplays',np.round(s4(b),3),'error',np.round(er,3),'| feet of feed, of it turned back, middles:',[(round(b.td[b.man==p].median()),round(b.back[b.man==p].median())) for p in P4]); K={}
for n,x0 in (('back',[.6,.005]),('feet',[.65,.006]),('flat',[.65,.1])):
    q=least_squares(lambda k:s4(b,F[n](k))/er,x0,diff_step=.05); K[n]=q.x; t1=t1new(b,F[n](q.x)); print('  %-5s'%n,np.round(q.x,4),'left',np.round(s4(b,F[n](q.x)),3),'squares %.1f'%(2*q.cost),'| turned of 100',[round(100*np.average(p_((b.tb-t1)[b.man==p]),weights=b.w[b.man==p]),1) for p in P4])
A=json.load(open(W+'arms/t5.json')); M=dict(A['BALL.misplay']); N={3:'1B',4:'2B',5:'3B',6:'SS'}; M['four']=dict(at={N[p]:float(x) for p,x in L['at'].items()},ev=float(L['ev']),err=float(L['err'])); A['BALL.misplay']=M; A['BALL.two.pivot']=round(float(K['back'][0]),4); A['BALL.two.back']=round(float(K['back'][1]),5)
json.dump(A,open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),'arms/t6.json'),'w')); print(M['four'],A['BALL.two.pivot'],A['BALL.two.back'])
