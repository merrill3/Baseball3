# The brief's new gate for played arms: how far over (below 0) or under the ball the bat passes, one-inch steps, all balls hit, and by type; Savant 2025 and 2026 beside them. An arm with SWING.hit.close has it as Savant's (square to the closing path); an older arm's is turned to it here with its own bat's rise. BLUR (.5): Savant's own blur, drawn on ours; 0 shows it bare.   SCR=.. PIT=.. python3 miss15e.py ARM:901-904 ..
import sys,os,json,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-04b19']; from lib19 import ours,PIT
T='FF SI FC SL ST CU CH FS'.split(); K=np.arange(-4,5); KE=np.append(-9,np.append(np.arange(-3.5,4),9)); SB=json.load(open(H+'/../r24arch/out/missz.json')); BL=float(os.environ.get('BLUR',.5)); SAME='same' in os.environ
def z(c,t): o=np.zeros(9); [o.__setitem__(int(np.clip(r['bin']+4,0,8)),o[int(np.clip(r['bin']+4,0,8))]+r['n']) for y in(2025,2026) for r in SB[f'{y}|{c}|{t}']['z']]; return o
F=np.array([z(2,t) for t in T]); O=np.array([z(4,t) for t in T]); A=F+O; ms=lambda h:(lambda h:((h*K).sum(),np.sqrt((h*K*K).sum()-(h*K).sum()**2)))(h/h.sum()); P=lambda n,x:print('  %-20s'%n,' '.join('%5.1f'%v for v in x)); w=A.sum(1)/A.sum()
print('  inches              ',' '.join('%5d'%k for k in K)); P('MLB, all hit',100*A.sum(0)/A.sum()); P('MLB, in play',100*F.sum(0)/np.maximum(A.sum(0),1))
for a in sys.argv[1:]:
    n,r=a.split(':'); u,v=map(int,(r.split('-')*2)[:2]); d=ours(n,list(range(u,v+1))); B=np.full(len(d),np.nan); o=0
    for s in range(u,v+1):
        q=np.fromfile(f'{PIT}/{n}-{s}.s16','<f4').reshape(-1,8); i=o+q[:,0].astype(int); x=q[:,2]
        if n in os.environ.get('LEVEL','e3 d0').split(): vb=.915*d.v.values[i]; va=d.bat.values[i]; g=np.radians(np.array([4.9,5.8,6.1,7.3,7.4,9.2,7.0,7.2])[d.t.values[i].astype(int)]); p=np.radians(q[:,4]); x=np.sin(np.arcsin(x)-np.arctan2(vb*np.sin(g)+va*np.sin(p),vb*np.cos(g)+va*np.cos(p)))
        B[i]=2.7*x; o+=int((d.seed==s).sum())
    k=np.isfinite(B)&(~d.whiff.values); B=B+BL*np.random.default_rng(1).standard_normal(len(B)); t=d.t.values; ip=d.inplay.values; h=np.array([np.histogram(B[k&(t==i)],KE)[0] for i in range(8)]).astype(float); f=np.array([np.histogram(B[k&(t==i)&ip],KE)[0] for i in range(8)]); print(a,'blur %.1f'%BL); m=w@(h/h.sum(1,keepdims=True)); fm=w@(f/h.sum(1,keepdims=True)); P('all hit',100*m); P('   less MLB',100*(m-A.sum(0)/A.sum())); P('in play',100*fm/np.maximum(m,1e-9)); e=100*(m-A.sum(0)/A.sum())[1:8]; print('  most off, one inch: %.1f (gate 2)'%abs(e).max())
    r_=[(*ms(A[i]),*ms(h[i])) for i in range(8)]; print('  middle, spread by type, MLB / ours:',' | '.join('%s %.2f %.2f / %.2f %.2f%s'%(T[i],*r_[i],'' if abs(r_[i][0]-r_[i][2])<=.15 and abs(r_[i][1]-r_[i][3])<=.1 else ' OUT') for i in range(8)))
