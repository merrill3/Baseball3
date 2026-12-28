# 7b2r5h parts 2 and 4: the one fit, what trades with what, and the built game's own parts on MLB's flies.   python3 -W ignore fit.py > out/fit.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5f']
import two; from two import *; import base
from multiprocessing import Pool
M=frame(); A=M[M.year<2026].reset_index(drop=True); B=M[M.year==2026].reset_index(drop=True); DS=dict(a=A,b=B,m=M); FR=('home','S','U','a'); OWN=.068
Zt={0:.674,1:-.202}
def price(d,Un): d=d.copy(); d['ask']=d.outs.map(Zt)*np.hypot(np.hypot(.2,.12),Un); return d   # the price struck knowing the unseen luck too
def job(a):
    w,h,Y,s,pr,err=a; d=DS[w]; d=d if s is None else redraw(d,0,s); h=dict(h); two.ERR=err; d=d if pr is None else price(d,pr); v,l=read(d,tuple(k for k in FR if k not in h),Y=Y,hold=h); return v,l
def play2(d,P,home,a,S,Un,reps=60,seed=5,wide=0.,outs=None):
    R=np.random.default_rng(seed); L=[]
    for _ in range(reps):
        x=d[['x','y_','L','occ','pos','outs','ask','ang','year']].copy(); n=len(x); x['arm']=0.
        for p in (7,8,9): k=(x.pos==p).values; x.loc[k,'arm']=R.choice(P['AR'][p],k.sum())
        x['v']=R.choice(P['V'],n); m=ruler(x)[0].values; x['s']=m-x.ask.values; t=m+R.choice(P['rs'],n)+R.choice(P['sp'],n)+home-HOME+S*R.standard_normal(n); x['went']=t+R.choice(P['J'],n)>x.ask.values+a; r=t+Un*R.standard_normal(n); x['o']=x.went&(R.random(n)>1/(1+np.exp(-np.clip(r/.07,-60,60)))); L.append(x)
    return pd.concat(L,ignore_index=True)
Q=dict(Q0,**{'across':lambda d:(d.ang>=60)&(d.ang<90)}); K1=('none out','one out','left','center','right','all')
def rows(x): return ' '.join('%s %.1f'%(k,100*x.went[Q[k](x.assign(m=0))].mean()) for k in K1)
if __name__=='__main__':
    N=16; f0=((),()); J=[(w,(),Y,s,None,.23) for w in 'ab' for Y in ((),('none',)) for s in [None]+list(range(N))]+[(w,(('U',u),),(),None,None,.23) for w in 'ab' for u in (0.,.15,.25,.34,.45,.55)]+[('a',(('U',u),),(),s,None,.23) for u in (.15,.34,.55) for s in range(8)]+[('a',(('U',.34),),(),None,.34,.23)]+[('a',(('S',s),),(),None,None,e) for s in (.07,.34) for e in (.23,.30,.35,.40,.45)]+[('a',(('a',a),),(),None,None,.23) for a in (0.,.1,.2,.3)]
    with Pool(4) as p: R=dict(zip(J,p.map(job,J,2)))
    b=R[('a',(),(),None,None,.23)]; c=R[('b',(),(),None,None,.23)]; e={k:np.std([R[('a',(),(),s,None,.23)][0][k] for s in range(N)]) for k in FR}; co=np.corrcoef(np.array([[R[('a',(),(),s,None,.23)][0][k] for k in FR] for s in range(N)]).T)
    print('THE FIT, 2024-25 (errors from %d redraws); 2026 its own'%N); print('  '+' '.join('%s %.3f (%.3f)'%(k,b[0][k],e[k]) for k in FR)+' | 2026 '+' '.join('%s %.3f'%(k,c[0][k]) for k in FR)+'\n  how they move together (home seen unseen asks): '+' | '.join(' '.join('%+.2f'%x for x in r) for r in co))
    Sg=np.sqrt(b[0]['S']**2-OWN**2); print('  seen, less our reader\'s own error in squares: .068 %.3f; .086 (with a guess for the arm\'s and the speed\'s) %.3f'%(Sg,np.sqrt(b[0]['S']**2-.086**2)))
    y=R[('a',(),('none',),None,None,.23)]; print('  asks apart by outs: none out %+.2f more (%.2f), %+.1f points; 2026 %+.2f'%(y[0]['ask none'],np.std([R[('a',(),('none',),s,None,.23)][0]['ask none'] for s in range(N)]),y[1]-b[1],R[('b',(),('none',),None,None,.23)][0]['ask none']))
    q=R[('a',(('U',.34),),(),None,.34,.23)]; print('  the price struck with the unseen luck in his error (none out %+.2f, one out %+.2f): home %.2f seen %.2f, still asks %+.2f; %+.1f points against the fit'%(Zt[0]*np.hypot(.2332,.34),Zt[1]*np.hypot(.2332,.34),q[0]['home'],q[0]['S'],q[0]['a'],q[1]-b[1]))
    P=base.parts(); print("\nTHE TRADE. Unseen held (24-25; error): home, seen, asks; points under the best; then MLB's flies through the built game's parts, tries of 100 (MLB: %s; outs of tries %.1f)"%(rows(M),100*M.o.sum()/M.went.sum()))
    def thru(v,Un,S): return play2(M,P,v['home'],v['a'],S,Un)
    for u in (0.,.15,.25,.34,.45,.55):
        v,l=R[('a',(('U',u),),(),None,None,.23)]; v2=R[('b',(('U',u),),(),None,None,.23)][0]; er={k:np.std([R[('a',(('U',u),),(),s,None,.23)][0][k] for s in range(8)]) for k in FR} if u in (.15,.34,.55) else None; x=thru(v,u,np.sqrt(max(0,v['S']**2-OWN**2)))
        print('  unseen %.2f: home %.2f%s seen %.2f asks %+.2f | %.1f | 2026: %.2f %.2f %+.2f | %s | outs of tries %.1f'%(u,v['home'],' (%.2f)'%er['home'] if er else '',v['S'],v['a'],b[1]-l,v2['home'],v2['S'],v2['a'],rows(x),100*x.o.sum()/x.went.sum()))
    print('\nHIS ERROR IN PLACE OF WHAT HE SEES (24-25): seen held, his error by size: points under the best; home, unseen, asks')
    for s in (.07,.34): print('  seen %.2f: '%s+' | '.join('error %.2f: %.1f; %.2f %.2f %+.2f'%(er,b[1]-R[('a',(('S',s),),(),None,None,er)][1],*[R[('a',(('S',s),),(),None,None,er)][0][k] for k in ('home','U','a')]) for er in (.23,.30,.35,.40,.45)))
    print('\nASKS HELD: '+' | '.join('%+.1f: home %.2f unseen %.2f seen %.2f, %.1f under'%(a,*[R[('a',(('a',a),),(),None,None,.23)][0][k] for k in ('home','U','S')],b[1]-R[('a',(('a',a),),(),None,None,.23)][1]) for a in (0.,.1,.2,.3)))
    v=b[0]; r5=lambda x:round(x*20)/20
    print("\nTHE BUILT GAME'S PARTS ON MLB'S FLIES, row by row (sheet's rounding: home %.2f, seen %.2f, unseen %.2f, asks %.2f)"%(v['home'],Sg,v['U'],v['a']))
    print('  MLB            '+rows(M)+' | across, within .6 s %.1f'%(100*M[Q['across'](M)&M.s.between(-.6,.6)].went.mean()))
    for n,x in (('part A',play2(M,P,.42,0.,0.,0.)),('the fit',play2(M,P,v['home'],v['a'],Sg,v['U'])),('rounded',play2(M,P,round(v['home'],2),round(v['a'],2),round(Sg,2),round(v['U'],2)))):
        print('  %-14s '%n+rows(x)+' | across %.1f | outs of tries %.1f; by field %s'%(100*x[Q['across'](x)&x.s.between(-.6,.6)].went.mean(),100*x.o.sum()/x.went.sum(),' '.join('%.1f'%(100*x.o[x.pos==p].sum()/x.went[x.pos==p].sum()) for p in (7,8,9))))
    print('  MLB outs of tries by field '+' '.join('%.1f'%(100*M.o[M.pos==p].sum()/M.went[M.pos==p].sum()) for p in (7,8,9))+' | MLB\'s luck on each row '+' '.join('%s %.1f'%(k,100*np.sqrt(M[Q[k](M)].went.mean()*(1-M[Q[k](M)].went.mean())/Q[k](M).sum())) for k in K1))
