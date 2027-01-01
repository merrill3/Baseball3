# 7b2f37 (706b), round two on paper: (i) one turn, no rule; (ii) the rule, each man's turn by his own share; six rows; writes arms/t12b.json.   python3 -I -W ignore fit37b.py
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H); from lib37 import *
AR=['t11','t11n']; proof(AR); M=FD(mlb36()); m6=mlb26(); o=pd.concat([FD(ours37(m6,a)).assign(j=i) for i,a in enumerate(AR)],ignore_index=True); y=(o.y+1000*o.j).values; PP=(4,6)
I=[ck(o,p,a,b) for p,t,a,b in ROW]; J=[ck(o,p,0,200) for p in PP]; T=[pc(M[ck(M,p,a,b)],TU1) for p,t,a,b in ROW]+[pc(M[ck(M,p,0,200)&M.went],lambda d:d.self) for p in PP]; G=np.round(np.arange(-.2,1.201,.01),2)
def six(rule,own):
    q,dp,go,s,w=both(o,rule,own); d=np.where(q,dp,o.turn.values*1.); g=np.where(q,go,o.went.values).astype(bool); h=np.where(q,s,o.self.values)*1.; v=[val(d[i],y[i]) for i in I]+[val(h[i&g],y[i&g]) for i in J]; return v,[(a[0]-t[0])/np.hypot(a[1],t[1]) for a,t in zip(v,T)]
def show(n,rule,own): v,e=six(rule,own); f=[x*x for x in e]; print('%-30s %s | errors %s | six %.1f = four %.1f + two %.1f'%(n,' '.join('%.1f'%a[0] for a in v),' '.join('%+.1f'%x for x in e),sum(f),sum(f[:4]),sum(f[4:]))); return sum(f)
print('rows: '+'; '.join('%s %s'%(nm[p],t) for p,t,a,b in ROW)+'; himself second; short\n%-30s '%'MLB'+' '.join('%.1f(%.1f)'%(t[0],t[1]) for t in T)); z=show('levers off (t11)',False,None)
A=[sum(x*x for x in six(False,g)[1][:4]) for g in G]; gi=float(G[int(np.argmin(A))]); R=[six(True,g) for g in G]; S=np.array([[v[4][0],v[5][0]] for v,e in R]); gg=[float(G[int(np.abs(S[:,k]-T[4+k][0]).argmin())]) for k in (0,1)]
for k in (0,1): w=G[np.abs(np.array([e[4+k] for v,e in R]))<=1]; print('(ii) %s: turn %.2f, within one error [%s]; share by turn: %s'%(nm[PP[k]],gg[k],'%.2f to %.2f'%(w.min(),w.max()) if len(w) else 'none',' '.join('%.1f:%.0f'%(x,S[list(G).index(x),k]) for x in (0.,.2,.4,.5,.6,.7,.8,1.,1.2))))
by=np.where(o.end.values==4,gg[0],gg[1]); a=show('(i) %.2f, no rule'%gi,False,gi); b=show('(ii) %.2f %.2f, the rule'%tuple(gg),True,by)
win='i' if a<b else 'ii'; print('winner:',win,'| better than t11:',min(a,b)<z); d=json.load(open(W+'arms/t11.json')); d['BALL.two.near']={'flip':1.07} if win=='i' else {'flip':1.07,'two':True}; d['BALL.two.own']={'2B':gi,'SS':gi} if win=='i' else {'2B':gg[0],'SS':gg[1]}
for p in (H+'/arms/t12b.json',W+'arms/t12b.json'): json.dump(d,open(p,'w'))
