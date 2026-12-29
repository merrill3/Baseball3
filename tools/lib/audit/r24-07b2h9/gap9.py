# 7b2h9 part 3: how long a pitcher (or catcher) leaves a slow ball to a corner man: at MLB's places, the seconds our legs give each man from where he stands (starts: the positioning pages by batter's side and men on; pitcher and catcher ours), and the difference at which the two share the balls half and half.   python3 -I -W ignore gap9.py [ARM ..]   -> out/gap.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *
legs=lambda d,v=25.16,a=20.: np.where(d<=0,0,np.where(d<=v*v/2/a,np.sqrt(2*np.maximum(d,0)/a),v/a+(d-v*v/2/a)/v)); RE={1:.56,2:.41,5:.14,3:.18}
j=pd.read_pickle('/root/w/jb.pkl'); ST={(5,'R',0):(-72.9,98.),(5,'L',0):(-50.3,113.2)}
import json,glob
def pages():   # feet from the pages, weighted: by side, first held or not
    S={}
    for p in (3,5):
        for s in 'RL':
            for o,c in ((0,'0'),(1,'1'),(2,'27')):
                n=0; t=np.zeros(2)
                for f in glob.glob('/root/w/pos/p-*-%s-%s-*.json'%(s,c)):
                    for z in json.load(open(f))['positionData']:
                        if z['pos_id']==str(p): m=int(z['n']); n+=m; t+=m*np.array([float(z['avg_norm_start_pos_x']),float(z['avg_norm_start_pos_y'])])
                S[p,s,o]=t/n
    return S
P=pages(); print('starts',{k:tuple(np.round(v)) for k,v in P.items()})
def half(t,x):
    X=np.c_[np.ones(len(x)),x]; w=np.zeros(2)
    for _ in range(40): q=1/(1+np.exp(-X@w)); w=w+np.linalg.solve((X*(q*(1-q))[:,None]).T@X+1e-6*np.eye(2),X.T@(t-q))
    return -w[0]/w[1],1/w[1]
def se(t,x,n=60): r=np.random.default_rng(2); return np.std([half(t[i],x[i])[0] for i in (r.integers(0,len(t),len(t)) for _ in range(n))])
m=real(); m['x'],m['yy']=m.wx,m.wy; S={'MLB':m}
for a in sys.argv[1:]: S[a]=toss(a)
for n,d in S.items():
    d=d[(d.la<10)&(d.ev>=30)&(d.ev<80)&(np.hypot(d.x,d.yy)<95)].copy(); o=np.where(d.b==0,0,np.where(d.b==1,1,2)); s=np.where(d.R.astype(bool),'R','L')
    for p in (3,5): A=np.array([P[p,a,b] for a,b in zip(s,o)]); d['t%d'%p]=RE[p]+legs(np.hypot(d.x-A[:,0],d.yy-A[:,1])-4.4)
    d['t1']=RE[1]+legs(np.hypot(d.x,d.yy-56)-4.4); d['t2']=RE[2]+legs(np.hypot(d.x,d.yy+3)-4.4)
    print('\n## '+n)
    for a,b,nm,c in ((1,5,'third takes it from the pitcher',lambda d:d.x<0),(1,3,'first takes it from the pitcher',lambda d:d.x>0),(1,2,'catcher takes it from the pitcher',lambda d:d.ev>0)):
        for e in ((30,60),(60,80)):
            z=d[d.pos.isin((a,b))&c(d)&(d.ev>=e[0])&(d.ev<e[1])]; t=(z.pos==b).values*1.; x=(z['t%d'%b]-z['t%d'%a]).values
            if min(t.sum(),len(t)-t.sum())<25: print('  %s %d-%d: . (%d of %d)'%(nm,*e,t.sum(),len(t))); continue
            q=half(t,x); print('  %s %d-%d mph: half and half where he is %.2f s (%.2f) later by legs; width %.2f; n %d; by year'%(nm,*e,q[0],se(t,x),-q[1],len(z)),*['%.2f'%half(t[(z.y==y).values],x[(z.y==y).values])[0] for y in YS],'| share by seconds later (<-1, -1 to -.5, -.5 to 0, 0-.5, .5-1, 1-1.5, 1.5-2, 2 up):',' '.join('%.0f'%(100*t[(x>=u)&(x<v)].mean()) if ((x>=u)&(x<v)).sum()>9 else '.' for u,v in ((-9,-1),(-1,-.5),(-.5,0),(0,.5),(.5,1),(1,1.5),(1.5,2),(2,9))))
print('\n## MLB, 30-80 mph: by the pitcher\'s hand (a right-hander falls off toward first, a left-hander toward third), batter\'s side, batter\'s speed, men on, outs')
d=S['MLB']; d=d[(d.la<10)&(d.ev>=30)&(d.ev<80)&(np.hypot(d.x,d.yy)<95)].copy(); o=np.where(d.b==0,0,np.where(d.b==1,1,2)); s=np.where(d.R.astype(bool),'R','L')
for p in (3,5): A=np.array([P[p,a,b] for a,b in zip(s,o)]); d['t%d'%p]=RE[p]+legs(np.hypot(d.x-A[:,0],d.yy-A[:,1])-4.4)
d['t1']=RE[1]+legs(np.hypot(d.x,d.yy-56)-4.4)
for a,b,nm,c in ((1,5,'third',d.x<0),(1,3,'first',d.x>0)):
    for k,q in (('right-handed pitcher',d.p_throws=='R'),('left-handed',d.p_throws=='L'),('right-handed batter',d.R==True),('left-handed',d.R==False),('batter under 27 ft/s',d.v<27),('27 to 28.5',(d.v>=27)&(d.v<28.5)),('28.5 up',d.v>=28.5),('nobody on',d.b==0),('first only',d.b==1),('others',d.b>1),('two out',d.outs==2)):
        z=d[c&q&d.pos.isin((a,b))]; t=(z.pos==b).values*1.; x=(z['t%d'%b]-z['t%d'%a]).values; print('  %s, %s: %.2f (%.2f) n %d'%(nm,k,half(t,x)[0],se(t,x),len(z)),'by year',*['%.2f'%half(t[(z.y==y).values],x[(z.y==y).values])[0] for y in YS])
