# 512's side checks for a law: how far a middle ball bends, and carry by five sides at 100 mph and 28 degrees; its time too.   SCR=.. python3 sides.py LAWS.json [NAME ..]
from law15 import *
SIDE=(('other line',-46,-30),('other gap',-30,-15),('middle',-15,15),('pull gap',15,30),('pull line',30,46)); o1=lambda v:np.array([float(v)])
def at28(e,y):
    o=[]
    for _,a,b in SIDE: m=((e.p>=a)&(e.p<b)&(e.ev>=88)&(e.ev<112)&(e.la>=20)&(e.la<40)).values; x=e[m]; v=x.ev-100; l=(x.la-28)/10; X=np.column_stack([np.ones(len(x)),v,l,l*l,v*l,v*v,(x.p-(a+b)/2)/10]); z=np.linalg.lstsq(X,y[m],rcond=None)[0]; o.append((z[0],z[1]))
    return np.array(o)
if __name__=='__main__':
    J=json.load(open(sys.argv[1])); d,t=D; d=d.sample(60000,random_state=1); b=at28(d,d.dist.values); bt=at28(t,t.t.values)
    for n,q in J.items():
        if len(sys.argv)>2 and n not in sys.argv[2:]: continue
        R,_=model(d,q); a=at28(d,R); z=at28(t,t.t.values+tres(t,q)); B=[fly(o1(e),o1(l),o1(p),o1(9),q)[1,1][0]-p for e,l,p in((105,20,0),(100,28,0),(90,35,0),(100,28,30),(100,28,-30))]
        print('%-34s bend, deg: %s | carry less MLB %s (a mph %s) | s %s'%(n,' '.join('%+.1f'%x for x in B),' '.join('%+.1f'%x for x in(a-b)[:,0]),' '.join('%+.2f'%x for x in(a-b)[:,1]),' '.join('%+.3f'%x for x in(z-bt)[:,0])))
