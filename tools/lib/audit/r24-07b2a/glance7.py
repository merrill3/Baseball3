# 7b2a: where our fouls are short once the direction is MLB's: of 100 balls touched, by turn (launch less the bat's climb), how many are fair, foul past a line, glanced away. MLB beside the rule's reading of it.   python3 glance7.py ONCE.json NAME=F32,F32 ..
import map7; from map7 import *; X,K=json.load(open(sys.argv[1]))['all']; q=m[m.y>=2025]; d=data(q); k=np.asarray(front(X,J.array(K),d)); C=np.asarray(cells(X,J.array(K),d)).sum(1); U=[-91,-60,-45,-30,-20,-10,0,10,20,30,45,60,91]; cut=lambda v:np.clip(np.digitize(v,U)-1,0,11)
f=lambda x:' '.join('%5.1f'%v for v in x); S=lambda u,w,n:np.bincount(cut(u),weights=w*1.,minlength=12)[:12]/n*100
print('turn from          '+' '.join('%5d'%u for u in U[:-1])+'   all'); u=q.u.values; n=len(q); P=lambda t,v:print('%-18s '%t+f(v)+' %5.1f'%v.sum())
P('MLB touched',S(u,np.ones(n),n)); P('  fair',S(u,q.fair,n)); P('  past a line*',S(u,k-C,n)); P('  glanced*',S(u,1-k,n)); print('  (* as the rule reads them; fouls with no launch, 12 % of fouls, are not in)')
for a in sys.argv[2:]:
    t,x=a.split('='); o=ours(*x.split(',')); n=len(o); u=o.u.values; P(t+' touched',S(u,np.ones(n),n)); P('  fair',S(u,o.r==2,n)); P('  past a line',S(u,o.r==1,n)); P('  glanced',S(u,o.r==0,n))
    # MLB's glance at our turns and speeds, our own balls: what the fouls would be
    e=data(o.assign(p=0.,hin=0.)); g=1-np.asarray(front(X,J.array(K),e)); r=o.r.values; line=(r==1).sum()/(r>0).sum(); print('  %s with MLB\'s glance share at each turn and speed, same lines: fouls %.1f (now %.1f)'%(t,100*(g+(1-g)*line).mean(),100*(r<2).mean()))
