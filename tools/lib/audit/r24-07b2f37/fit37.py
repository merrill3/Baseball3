# 7b2f37 (706), part 2 on paper: the rule alone, the turn alone, both; one number or one a man on t11's and t11n's balls; writes arms/t12.json.   python3 -I -W ignore fit37.py [ARM ..]
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H); from lib37 import *
AR=sys.argv[1:] or ['t11','t11n']; proof(AR); M=FD(mlb36()); m6=mlb26(); o=pd.concat([FD(ours37(m6,a)).assign(arm=a) for a in AR],ignore_index=True); y=o.y.values+1000*o.arm.map({a:i for i,a in enumerate(AR)}).values
q,dp,go,s,w=both(o,False,None); n=q&o.end.isin([4,6]).values; z=o[n]
print('proof: %d balls inside 22 ft; of 100: gone %.1f played %.1f, himself %.1f played %.1f, out at second %.1f played %.1f, two %.1f played %.1f'%(n.sum(),100*go[n].mean(),100*z.went.mean(),100*(go&s)[n].mean(),100*z.self.mean(),100*(go*w)[n].mean(),100*z.out2.mean(),100*dp[n].mean(),100*z.turn.mean()))
for p in (4,6): k=n&(o.end==p).values; print('  %s two: replayed %.1f, played %.1f (error %.1f)'%(nm[p],100*dp[k].mean(),100*o.turn[k].mean(),100*np.sqrt(.25/k.sum())))
I=[ck(o,p,a,b) for p,t,a,b in ROW]; T=[pc(M[ck(M,p,a,b)],TU1) for p,t,a,b in ROW]; G=np.round(np.arange(-.2,1.201,.01),2)
def lev(g): return [val(g[i],y[i]) for i in I]
def mis(v): return [(a[0]-t[0])/np.hypot(a[1],t[1]) for a,t in zip(v,T)]
def show(n_,rule,own):
    v=lev(dpr(o,rule,own)); e=mis(v); q,dp,go,s,w=both(o,rule,own); g2=np.where(q,go,o.went.values).astype(float); sf=np.where(q,go&s,o.self.values).astype(float); h=[ck(o,p,0,200) for p in (4,6)]
    print('%-34s two %s | misses in errors %s | misfit %.1f || not used: gone %s; himself of gone %s; out of gone %s'%(n_,' '.join('%.1f'%a[0] for a in v),' '.join('%+.1f'%x for x in e),sum(x*x for x in e),' '.join('%.1f'%(100*g2[i].mean()) for i in I),' '.join('%.1f'%(100*sf[i].sum()/g2[i].sum()) for i in h),' '.join('%.1f'%(100*np.where(q,go*w,o.out2.values)[i].sum()/g2[i].sum()) for i in h)))
print('rows: '+'; '.join('%s %s'%(nm[p],t) for p,t,a,b in ROW)+'\nMLB  '+' '.join('%.1f(%.1f)'%(t[0],t[1]) for t in T)); pl=lev(o.turn.values*1.); print('as played '+' '.join('%.1f(%.1f)'%(v[0],v[1]) for v in pl)+' misfit %.1f'%sum(x*x for x in mis(pl)))
show('levers off',False,None); show('the rule alone',True,None); E_=np.array([[x*x for x in mis(lev(dpr(o,True,g)))] for g in G]); f=E_.sum(1); j=int(f.argmin()); rg=lambda c:'%.2f to %.2f'%(G[c<=c.min()+1].min(),G[c<=c.min()+1].max())
a4,a6=E_[:,:2].sum(1),E_[:,2:].sum(1); j4,j6=int(a4.argmin()),int(a6.argmin()); print('one number %.2f [%s] misfit %.1f; second %.2f [%s], short %.2f [%s] misfit %.1f'%(G[j],rg(f),f[j],G[j4],rg(a4),G[j6],rg(a6),a4[j4]+a6[j6]))
two=f[j]-a4[j4]-a6[j6]>4; O2_={'2B':float(G[j4] if two else G[j]),'SS':float(G[j6] if two else G[j])}; print('TWO numbers' if two else 'ONE number',O2_)
by=lambda a,b:np.where(o.end.values==4,a,b); show('one %.2f'%G[j],True,G[j]); show('two %.2f %.2f'%(G[j4],G[j6]),True,by(G[j4],G[j6])); show('the chosen turn, no rule',False,by(O2_['2B'],O2_['SS']))
for x in (.05,.2,.35,.5): show('read: both %.2f'%x,True,x)
if len(sys.argv)>1: sys.exit()   # with arms named: read only, nothing written
d=json.load(open(W+'arms/t11.json')); d['BALL.two.near']={'flip':1.07,'two':True}; d['BALL.two.own']=O2_
for p in (H+'/arms/t12.json',W+'arms/t12.json'): json.dump(d,open(p,'w'))
