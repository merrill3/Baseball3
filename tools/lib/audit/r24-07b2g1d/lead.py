# 7b2g1d parts 1 and 2: the bat's direction left over at one place, side and height of the ball, inside one hitter: by kind and hand pair. A lead's slope is learned INSIDE the 24 cells (kind, hitter's hand, pitcher's hand) only, in steps; then it must take the difference BETWEEN them away.   python3 -W ignore lead.py [2026]
import sys; sys.path.insert(0,'../r24-07b2g1b'); from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); D=pd.read_pickle('/root/w/lead.pkl'); D=D[D.yr.isin(Y)]; d=D[D.c>0]; d=d[d.groupby('id').v.transform('size')>=60].reset_index(drop=True); y=d.ad.values.astype(float); g=pd.factorize(d.id)[0]; ng=np.bincount(g)
dm=lambda X:X-np.column_stack([np.bincount(g,X[:,j])/ng for j in range(X.shape[1])])[g]
q=lambda x,n:np.quantile(x,np.linspace(0,1,n+1))+np.r_[np.zeros(n),1e-6]
S=lambda x,n=8:np.column_stack(steps(x,q(x,n)))
base=np.column_stack([S(d.front.values,12),S(d.ins.values,8),S(d.z.values,8),(d.front.values-30)*(d.v.values-88)])
cell=(d.k*4+(~d.R)*2+(~d.same.astype(bool))*1).astype(int).values; nc=np.bincount(cell,minlength=24); CD=np.column_stack([(cell==j)*1. for j in range(1,24)]); PR=['RvR','RvL','LvL','LvR']; w=nc/nc.sum()
ols=lambda X,y:np.linalg.lstsq(X,y,rcond=None)[0]
Bd,yd,Cd=dm(base),dm(y[:,None])[:,0],dm(CD)
HL=np.array([(j%4)//2 for j in range(24)])
def center(c):   # a hitter bats from one side, so right and left hitters' levels aren't told apart: each side's middle is taken off
    c=c.copy()
    for h in (0,1): m=HL==h; c[m]-=(c[m]*w[m]).sum()/w[m].sum()
    return c
def test(name,cols,show=False):
    """the leads' steps with the cells held; the cells' own leftovers beside them, middle taken off"""
    X=[Bd,Cd]+([dm(cols)] if cols is not None else []); X=np.column_stack(X); G=X.T@X+1e-6*np.eye(X.shape[1]); b=np.linalg.solve(G,X.T@yd); nb=Bd.shape[1]; c=np.r_[0,b[nb:nb+23]]; c=center(c); e=yd-X@b
    print('%-46s cells apart %.2f degrees (rms); worst %+.1f %s | a swing left %.3f'%(name,np.sqrt((w*c*c).sum()),c[np.abs(np.where(nc>1500,c,0)).argmax()],'%s %s'%(KD[np.abs(np.where(nc>1500,c,0)).argmax()//4],PR[np.abs(np.where(nc>1500,c,0)).argmax()%4]),e.std()))
    if show:
        for k in range(6): print('      %-10s %s'%(KD[k],'  '.join('%s %+.2f'%(PR[j],c[k*4+j]) for j in range(4))))
    return b[nb+23:],c
print('##',Y,len(d),'touched swings, error of a cell about %.2f'%(5.5/np.sqrt(np.median(nc))))
test('nothing',None,True); V=lambda n:d[n].values.astype(float)
two=(d.strikes==2).values*1.
for n,c in (('surprise, -log his share in the count','sur'),('his share in the count','shc'),('his share all counts','sho'),('mph under what he expects in the count','sg'),('chance of a fastball in the count','pf'),('kind just seen','same1')): test(n,V(c)[:,None] if c=='same1' else S(V(c)),c=='sur')
test('surprise and two strikes',np.column_stack([S(V('sur')),two])); test('surprise x how slow',np.column_stack([S(V('sur')*np.clip(V('gap'),0,20))]))
print(' -- how the pitch comes in'); 
for n,c in (('gap to his fastball','gap'),('speed','v'),('rise','rise'),('break toward him','tow'),('angle across, toward him','hin'),('angle down','vaa'),('release point sideways','rs')): test(n,S(V(c)))
A=[S(V(c)) for c in ('hin','vaa','v')]; test('angle across, angle down, speed',np.column_stack(A),True); test('... and surprise',np.column_stack(A+[S(V('sur'))])); M=[S(V(c)) for c in ('rise','tow','gap','rs')]; test('rise, break, gap, release',np.column_stack(M),True); test('... and surprise, two strikes',np.column_stack(M+[S(V('sur')),two]),True)
print(' -- with the rise held, what more helps'); Ri=S(V('rise'),10); test('rise',Ri,True)
for n,c in (('speed','v'),('gap','gap'),('break toward him','tow'),('surprise','sur'),('mph under what he expects','sg'),('release sideways','rs'),('angle across','hin')): test('rise and '+n,np.column_stack([Ri,S(V(c))]))
test('rise and two strikes',np.column_stack([Ri,two])); test('rise, speed',np.column_stack([Ri,S(V('v'))]),True); pt=d.same.astype(bool).values; test('rise, one slope',V('rise')[:,None]); test('rise x how fast',np.column_stack([V('rise'),V('rise')*np.clip(V('v')-80,0,20),V('v')]))
print(' -- the arc (what the swing did, not what the pitch was)'); test('swing length',S(V('swing_length')),True); test('tilt',S(V('swing_path_tilt'))); test('length and tilt',np.column_stack([S(V('swing_length')),S(V('swing_path_tilt'))]),True)
