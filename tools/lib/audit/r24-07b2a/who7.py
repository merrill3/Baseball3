# 7b2a: does the rule fitted on everybody hold for hitters who barely play (survivors)? And each side, each year, and the fouls near the lines.   python3 who7.py ONCE.json
import map7; from map7 import *; X,K=json.load(open(sys.argv[1]))['all']; te=m[m.y==2026]; n=m.groupby(['batter','y']).size(); te=te.assign(n=[n[(b,2026)] for b in te.batter])
for t,q in (('all 2026',te),('under 100 balls touched',te[te.n<100]),('100 to 400',te[te.n.between(100,400)]),('over 700',te[te.n>700]),('left',te[~te.R]),('right',te[te.R])): read(X,J.array(K),q,data(q),t)
print('share of balls touched that stay fair, by the bat\'s direction and kind: MLB 2026, rule'); C=np.asarray(cells(X,J.array(K),data(te))).sum(1); f=te.fair.values
for kn,a,b in KIND:
    i=(te.la>=a).values&(te.la<b).values; print('%-10s'%kn,' '.join('%d: %.2f %.2f |'%(lo,f[j].mean(),C[j].mean()) for lo in range(-30,31,10) for j in [i&(te.ad>=lo).values&(te.ad<lo+10).values]))
print({n:round(v,3) for n,v in X.items() if v and n[0]!='h' or n=='hin'}); y0,y1=knots(X); print('field',G.astype(int).tolist(),'\nground',np.asarray(y0).round(1).tolist(),'\nair',np.asarray(y1).round(1).tolist())
