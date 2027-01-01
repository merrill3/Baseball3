# 7b2f31 (700), part 2 on paper: the four forms on the six rows, the choice by the rule in plan.md, then the flat failure. Prints nothing held out.   python3 -I -W ignore fit31.py
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib31 import *; from scipy.optimize import differential_evolution
m=F1(mlb27()); o=F1(ours31(mlb26(),'t7b')); W1=lambda d:d.went
CE=[(p,i) for p in (4,5,6) for i in (0,1)]; cell=lambda d,p,i:(d.end==p).values&(d.ev>=EV[i][0]).values&(d.ev<EV[i][1]).values
M=[pc(m[cell(m,p,i)],W1) for p,i in CE]; Q=[cell(o,p,i) for p,i in CE]
def rows(g):
    r=[]
    for q in Q: x=g[q]; y=o.y.values[q]; r.append((100*x.mean(),100*se(x.mean(),len(x),[x[y==s].mean() for s in SE])))
    return r
def mis(g): return sum(((b[0]-a[0])/np.hypot(a[1],b[1]))**2 for a,b in zip(M,rows(g)))
fx=(o.f31==1).values&(o.inf==1).values&o.end.isin([4,5,6]).values; t=replay(o,'a',(.12,)); print('today replayed at .12 against played, balls that differ:',int(np.abs(t-o.went.values)[fx].sum()),'of',int(fx.sum()))
print('rows (man, speed): '+'; '.join('%s %s'%(nm[p],en[i]) for p,i in CE)); print('MLB    '+' '.join('%.1f(%.1f)'%(a[0],a[1]) for a in M)); print('today  '+' '.join('%.1f(%.1f)'%b for b in rows(replay(o)))+'  misfit %.1f'%mis(replay(o)))
BD=dict(a=[(-.2,1.2)],b=[(-.5,1.2),(-.1,.3)],c=[(-.2,1.2),(-.02,.12)],d=[(-.2,1.2),(.001,1.2)]); R={}
for k in 'abcd':
    s=differential_evolution(lambda x:mis(replay(o,k,x)),BD[k],seed=5,popsize=20,maxiter=60,tol=1e-6); R[k]=(s.fun,[float(round(v,4)) for v in s.x]); print('(%s) misfit %.1f at %s: '%(k,s.fun,R[k][1])+' '.join('%.1f'%b[0] for b in rows(replay(o,k,R[k][1]))))
two=min('bcd',key=lambda k:R[k][0]); two=next(k for k in 'bcd' if R[k][0]<=R[two][0]+1); ch=two if R['a'][0]-R[two][0]>4 else 'a'; print('chosen by the rule:',ch)
q=o.end.between(3,6).values; g=np.where(o.end.values==3,replay(o),replay(o,ch,R[ch][1])); r=race(o); fed=o.car2.values==0
w0=(g*r)[q].sum()/g[q].sum(); wf=(g*r*fed)[q].sum()/g[q].sum(); x=m[m.end.between(3,6)]; A=pc(won(x),lambda d:d.out2); f=(w0-A[0]/100)/wf
print('the four: MLB won %.2f (%.2f); paper with the bar, no failure %.2f; fed share of the won %.3f; fail %.4f'%(A[0],A[1],100*w0,wf/w0,f))
json.dump(dict(form=ch,x=R[ch][1],fail=float(round(f,4)),all={k:R[k] for k in R}),open(W+'fit31.json','w'))
d=json.load(open(W+'arms/t7b.json')); v=R[ch][1]; d['BALL.two.bar']=dict(zip(dict(a=['at'],b=['at','feet'],c=['at','away'],d=['at','sd'])[ch],v)); d['BALL.two.fail']=float(round(f,4)); json.dump(d,open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),'arms/t8.json'),'w')); print(d['BALL.two.bar'],d['BALL.two.fail'])
