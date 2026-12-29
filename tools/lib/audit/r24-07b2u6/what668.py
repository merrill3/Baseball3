# 7b2u6: worked out, NOT an arm and no input: what the rows would read at other spreads after the catch and other `seen` (level and run refitted each time to caught and the tries' gain). Second base.   python3 -u -W ignore what668.py DIR ARM LEV SEED ..
import sys; from emu668 import *; from scipy.optimize import fsolve
D,arm,lv=sys.argv[1:4]; S=[int(x) for x in sys.argv[4:]]; l=json.load(open(H+'/arms/l%s.json'%lv)); c=load(D,arm,S)[0]; c=c[c.base==1].reset_index(drop=True); ck=pd.factorize(c.c.astype(str)+'/'+c.y.astype(str))[0]; n=ck.max()+1
def tenth(e,w):
    W=Z0=np.bincount(ck,w,n); A=lambda x:np.bincount(ck,w*x,n)/np.maximum(Z0,1e-9); q=W>W.sum()/n*.3; Z=W; W=W[q]; P,d,v,o=[A(x)[q] for x in (e['pop'],e['d'],c.v.values,100*e['pout'])]; f=lambda X,y:np.linalg.lstsq(np.column_stack([np.ones(len(y))]+X)*(W**.5)[:,None],y*W**.5,rcond=None)[0]; b=f([P,d,v],o); return -b[1]/10,b[2],f([P],d)[1]/10
print('MLB: caught 21.7, foot -3.5, tenth 10.7 (1.2), a foot at the catch 3.2 (.8), distance on the catcher\'s time +.52 ft a tenth (.14), slow less fast 1.6 to 1.8, distance at the catch 56.1\n after seen | run level | caught foot | tenth, a foot at the catch | distance a tenth | slow less fast: adapt as delivery, the old reading | at the catch | go x')
g0=None
for af,se in [(l['after'][0],l['seen']),(.36,.001),(.3,.001),(.27,.001),(.22,.001),(.436,.1),(.436,.3),(.436,.6),(.3,.1),(.3,.3),(.3,.6)]:
    l['after'][0]=af; l['seen']=se
    def f(x): l['run'][0],l['level'][0]=x; e=emu(c,l,1); w=e['g0']*mult(l['when'],c,0); r=rows(c,e,w); f.k=e,w,r; return [(r['gain']-10.9)*.05,(r['out']-22.4)*.02]
    fsolve(f,[l['run'][0],l['level'][0]],xtol=2e-3,maxfev=14); e,w,r=f.k; g0=g0 or w.sum(); t=tenth(e,w); print(' %.3f %.3f | %.3f %+.3f | %.1f %+.2f | %.1f %.1f | %+.2f | %+.2f %+.2f | %.1f | %.2f'%(af,se,l['run'][0],l['level'][0],r['out'],r['foot'],t[0],t[1],t[2],r['slow'],r['slow, the old reading'],r['d'],w.sum()/g0),flush=True)
