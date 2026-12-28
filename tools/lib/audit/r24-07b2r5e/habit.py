# 7b2r5e: MLB's score habit on a tag-up for home, read with the second try's two lucks; other forms; the control on our own seasons; third.   python3 -W ignore habit.py > out/habit.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5f']
import two; from two import *; import base,both
from multiprocessing import Pool
H=dict(home=.53,S=.34,U=.34); d_=lambda d:-d['diff']
FORMS={'behind by 3+, 4th on (ruled)':lambda d:(d_(d)>=3)&(d.inn>=4),'behind by 3+, any inning':lambda d:d_(d)>=3,**{'behind by 3+, inning %d on'%i:(lambda d,i=i:(d_(d)>=3)&(d.inn>=i)) for i in (3,5,6,7)},**{'behind by %d+, 4th on'%k:(lambda d,k=k:(d_(d)>=k)&(d.inn>=4)) for k in (2,4,5)},'per run behind past 2, 4th on':lambda d:np.clip(d_(d)-2,0,4)*(d.inn>=4)}
SPL={'by margin: 3, 4, 5+ (4th on)':[lambda d:(d_(d)==3)&(d.inn>=4),lambda d:(d_(d)==4)&(d.inn>=4),lambda d:(d_(d)>=5)&(d.inn>=4)],'by inning: 1-3, 4-6, 7 on':[lambda d:(d_(d)>=3)&(d.inn<4),lambda d:(d_(d)>=3)&d.inn.between(4,6),lambda d:(d_(d)>=3)&(d.inn>=7)],'none out, one out':[lambda d:(d_(d)>=3)&(d.inn>=4)&(d.outs==0),lambda d:(d_(d)>=3)&(d.inn>=4)&(d.outs==1)],'ruled, and behind by 2':[FORMS['behind by 3+, 4th on (ruled)'],lambda d:(d_(d)==2)&(d.inn>=4)],'ruled, and ahead by 3+':[FORMS['behind by 3+, 4th on (ruled)'],lambda d:(d_(d)<=-3)]}
def rd(a):
    w,k,s=a; d=DS[w]; fs=[] if k is None else [FORMS[k]] if k in FORMS else SPL[k]; Y=tuple('y%d'%i for i in range(len(fs)))
    d=d.assign(**{y:f(d).values*1. for y,f in zip(Y,fs)}); d=d if s is None else redraw(d,0,s); v,l=read(d,('a',),Y=Y,hold=H,start=dict(a=.25)); return [v['a']]+[v['ask '+y] for y in Y],l
def all5(a): w,s=a; d=DS[w]; d=d.assign(y0=FORMS['behind by 3+, 4th on (ruled)'](d).values*1.); d=d if s is None else redraw(d,0,s); v,l=read(d,('home','S','U','a'),Y=('y0',)); return [v[k] for k in ('home','S','U','a','ask y0')],l
def mine(S,D,arm='a8'): U=base.ours(S,D,arm); U['D3']=np.hypot(U.x,U.y_); return prep(U)
M=frame(); M['inn']=M.inning; DS=dict(a=M[M.year<2026].reset_index(drop=True),b=M[M.year==2026].reset_index(drop=True),m=M)
if __name__=='__main__':
    DS['o']=mine([104,105,106,107,555,556,557,558,559,560],'/root/w/r82'); g=FORMS['behind by 3+, 4th on (ruled)']; N=12
    print('flies with the habit on: '+' | '.join('%s %d of %d (%.1f of 100)'%(n,g(DS[w]).sum(),len(DS[w]),100*g(DS[w]).mean()) for n,w in (('24-25','a'),('2026','b'),('ours, a8, ten seasons','o'))))
    ks=[None]+list(FORMS)+list(SPL); J=[(w,k,s) for w in 'abmo' for k in ks for s in [None]+(list(range(N)) if k else [])]
    with Pool(4) as p: R=dict(zip(J,p.map(rd,J,4))); Q5=[p.map(all5,[(w,s) for s in [None]+list(range(N))]) for w in 'am']
    print('\nTHE ASKING MORE, s (error); points better than no habit: 24-25 | 2026 | all three || our a8, no habit in it')
    for k in ks[1:]:
        o=[]
        for w in 'abmo': v,l=R[(w,k,None)]; e=np.std([R[(w,k,s)][0] for s in range(N)],0); o.append(' '.join('%+.2f (%.2f)'%x for x in zip(v[1:],e[1:]))+'; %+.1f'%(l-R[(w,None,None)][1]))
        print('  %-32s '%k+' | '.join(o[:3])+' || '+o[3])
    for w in 'am': print('  the asking of all the rest, %s: no habit %.3f, ruled %.3f'%(w,R[(w,None,None)][0][0],R[(w,ks[1],None)][0][0]))
    for n,q in zip(('24-25','all three'),Q5): e=np.std([x[0] for x in q[1:]],0); print('  everything free, %s: '%n+' '.join('%s %.2f (%.2f)'%z for z in zip(('home','seen','unseen','asks','habit'),q[0][0],e)))
    T=lambda x:'%4d %5.1f %4.1f'%(len(x),100*x.went.mean(),100*x.o.sum()/max(1,x.went.sum()))
    print('\nTRIES HOME: flies, tries of 100, outs of 100 tries; middle seconds to spare: MLB | our a8, ten seasons')
    for n,f in (('behind by 3+, 4th on',g),('... none out',lambda d:g(d)&(d.outs==0)),('... one out',lambda d:g(d)&(d.outs==1)),('... within .6 s',lambda d:g(d)&d.s.between(-.6,.6)),('every other score',lambda d:~g(d)),('... none out',lambda d:~g(d)&(d.outs==0)),('... one out',lambda d:~g(d)&(d.outs==1)),('... within .6 s',lambda d:~g(d)&d.s.between(-.6,.6)),('behind by 3+, innings 1 to 3',lambda d:(d_(d)>=3)&(d.inn<4)),('behind by 2, 4th on',lambda d:(d_(d)==2)&(d.inn>=4)),('ahead by 3+',lambda d:d_(d)<=-3)): print('  %-30s '%n+' | '.join('%s; %+.2f'%(T(d[f(d)]),d[f(d)].s.median()) for d in (M,DS['o'])))
    # third: a straight-line logit on where it was caught, outs, field, his speed, and the habit's mark
    X3={'MLB':both.mlb(),'ours':both.ours('a8',[104,105,106,107,555,556,557,558,559,560],'/root/w/r82')}; print('\nTAG-UPS FOR THIRD (no one on third)')
    for n,d in X3.items():
        d=d[(d.kind=='f2t')&d.v.notna()].reset_index(drop=True); b=g(d).values*1.; Z=np.column_stack([np.ones(len(d))]+[(d.pos==p)*1. for p in (8,9)]+[(d.pos==p)*(d.far-290)/40 for p in (7,8,9)]+[((d.far-290)/40)**2,d.p/20,(d.outs==1)*1.,d.v-27.5,b]).astype(float); y=d.tried.values; w=np.zeros(Z.shape[1])
        for _ in range(30): pr=1/(1+np.exp(-Z@w)); I=np.linalg.inv((Z*(pr*(1-pr))[:,None]).T@Z); w=w+I@(Z.T@(y-pr))
        print('  %-5s behind by 3+ from the 4th: %d flies, tries %.1f; others %.1f; the same fly, runner and outs: %+.1f of 100 (%.1f)'%(n,b.sum(),100*y[b>0].mean(),100*y[b==0].mean(),100*w[-1]*(pr*(1-pr)).mean(),100*I[-1,-1]**.5*(pr*(1-pr)).mean()))
