# Exit speeds by launch, MLB beside P2 and an arm on paper; and where homer chances come from.   bylaunch.py REC,.. P2.json OUT.json(ignored) FREE ARM.json   (the first four as fit.py's)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sys; a=sys.argv.pop(); from fit import *; A=json.load(open(a)); q={c:A[KEY[c]] for c in KEY if KEY[c] in A}; q.update({'e':A['SWING.along.end'][0]} if 'SWING.along.end' in A else {})
L=[-91,-20,0,10,20,30,40,50,91]
for n,la,y,g in (('MLB',M.la.values,M.ev.values,M.g.values),('P2',O.la.values,ev(O,{}),O.g.values),('arm',O.la.values,ev(O,q),O.g.values)):
    k=np.clip(np.digitize(la,L)-1,0,7); f=lambda v,j=slice(None):' '.join('%5.1f'%np.mean(v[k==i]) for i in range(8)); print('%-4s'%n,'share',F([100*(k==i).mean() for i in range(8)]),'| EV',f(y),'| 95+',f(100.*(y>=95)),'| 100+',f(100.*(y>=100)),'| 105+',f(100.*(y>=105)))
