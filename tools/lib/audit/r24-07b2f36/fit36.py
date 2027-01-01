# 7b2f36 (705), part 2 on paper: the rule alone and each form's one number on t10's and t10n's balls; writes arms/t11.json.   python3 -I -W ignore fit36.py
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H); from lib36 import *
AR=['t10','t10n']; proof(AR); M=FD(mlb36()); m6=mlb26(); o=pd.concat([FD(ours36(m6,a)).assign(arm=a) for a in AR],ignore_index=True)
q=o[o.is36==1]; print('balls inside 22 ft %d; carry as the recorder has it less the play\'s, most %.4f; seen less the bar against chosen, unlike %d'%(len(q),np.abs(q.ncar-q.tb2).max(),((q.seen>.0936+.0318*q.td2/10)!=q.chose).sum()))
T=[pc(M[ck(M,p,a,b)],W1) for p,t,a,b in ROW]; I=[ck(o,p,a,b) for p,t,a,b in ROW]; y=o.y.values
def lev(g): return [val(g[i],y[i]) for i in I]
def sc(g): return sum(((v[0]-t[0])/np.hypot(v[1],t[1]))**2 for v,t in zip(lev(g),T))
pr=lambda g:' '.join('%.1f'%v[0] for v in lev(g))
print('rows: '+'; '.join('%s %s'%(nm[p],t) for p,t,a,b in ROW)); print('MLB '+' '.join('%.1f(%.1f)'%(t[0],t[1]) for t in T)+' | played '+pr(o.went.values*1.)+' misfit %.1f'%sc(o.went.values*1.)); R={}
def show(n,f,x):
    g,fed,t=near(o,f,x); s=[]
    for i in I: w=g[i]; s.append('%.0f'%(100*(w*((o.is36==1).values&~fed)[i]).sum()/w.sum()))
    print('%-18s gone %s misfit %.1f | (not used to choose) himself of gone %s'%(n,pr(g),sc(g),' '.join(s)))
for f,r in (('a',np.arange(.3,2.01,.01)),('b',np.arange(0,1.51,.01)),('c',np.arange(0,1.01,.02))):
    v=[sc(near(o,f,x)[0]) for x in r]; j=int(np.argmin(v)); R[f]=(v[j],float(r[j])); ok=r[np.array(v)<=v[j]+1]; R[f+'r']=(ok.min(),ok.max())
show('the rule alone','c',0); [show('(%s) %.2f [%.2f-%.2f]'%(f,R[f][1],*R[f+'r']),f,R[f][1]) for f in 'abc']
best='a' if R['a'][0]<=min(R[f][0] for f in 'abc')+1 else min('abc',key=lambda f:R[f][0]); d=json.load(open(W+'arms/t10.json')); d['BALL.two.near']={dict(a='flip',b='floor',c='keep')[best]:round(R[best][1],2)}
m=M; w=m[(m.d2<30)&m.end.isin([4,6])&m.went]; print('MLB himself of gone: '+' '.join('%.0f'%pc(M[ck(M,p,a,b)&M.went],lambda z:z.self)[0] for p,t,a,b in ROW))
for p in (H+'/arms/t11.json',W+'arms/t11.json'): json.dump(d,open(p,'w'))
print('t11:',d['BALL.two.near'])
