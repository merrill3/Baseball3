# 4b10g, second try: P1's fastballs held, the slow pitches' own numbers refitted with their price in place (heights with two strikes, types, direction, own speed).
#   fitslow.py CASE P1FIT.json OUT.json REC    CASE: k strikes' shares, m middle and share, d timing (cost, at), w wider, e the price in the spread, t in what mistiming costs, a slow.early
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); cs,p1,ou,rc=sys.argv[1:5]; sys.argv=['x','dmwKAu','x',rc]; from fit import *
import fit as F_   # heights and types aim at every MLB swing, not only the tracked ones
AL=pd.read_pickle('/root/w/mlball.pkl')
def tga(km,ko_,n):
    N=np.zeros((n,1200)); K=N.copy(); c=AL.c.values+400*AL.s.values; np.add.at(N,(km,c),1); np.add.at(K,(km,c),AL.miss.values); A=np.zeros((n,1200)); np.add.at(A,(ko_,pl),1); A=np.where(N>=5,A,0); return 100*(A*K/np.maximum(N,1)).sum(1)/np.maximum(A.sum(1),1)
tH=F_.tH=tga((AL.t.values*3+AL.s.values)*8+np.digitize(AL.z.values,[.6,1.2,1.6,2.2,2.9,3.5,4.]),kH,192); o_=tT; tT=F_.tT=tga(AL.t.values*3+AL.s.values,kT,24); print('every swing less the tracked ones, by type and strikes',F(tT-o_,'%+.1f'))
B=json.load(open(p1)); B={k:(np.array(v) if isinstance(v,list) else v) for k,v in B.items()}
def build(v):
    v=list(v); n=v.pop; q=dict(B); q['R']=np.array([n(0) for _ in range(8)]); q['p']=[0.,0.]; q['pc']=[B['pc'][0],0.]
    if 'k' in cs: q['ks']=np.exp([n(0) for _ in range(3)])
    if 'm' in cs: q['m1']=n(0); q['s1']=n(0)
    if 'd' in cs: q['c1']=np.exp(n(0)); q['a1']=10*n(0)
    if 'w' in cs: q['w1']=n(0)
    if 'e' in cs: q['p'][1]=n(0)
    if 't' in cs: q['pc'][1]=n(0)
    if 'a' in cs: q['ea']=n(0); q['us']=upslow(q)
    q['raw']=dvof(W['sd']*Z-lost(W['late'],q['ea'],q['bk'],0))+q['us']*(i==1); q['dv']=newdv(q); return q
y0=list(B['R'][:3])+[.1]*5+[0.,.3,1.]*('k' in cs)+[.12,.69]*('m' in cs)+[np.log(3.84),.7]*('d' in cs)+[.54]*('w' in cs)+[.13]*('e' in cs)+[.05]*('t' in cs)+[.105]*('a' in cs)
def rs(v):
    q=build(v); p=pm(q); D,Hh,T_,S=reads(p,q); P=price(100*p,q['dv'],cO,nO,dO); w9=np.sqrt(nP/np.r_[np.full(9,nP[:9].sum()),np.full(9,nP[9:].sum())]); x=100*p-(np.bincount(pk,100*p)/npk)[pk]; x=x-(np.bincount(who,x)/nwho)[who]
    om=np.bincount(dO,q['dv'],18)/nP; return np.concatenate([6*(wq(nD)*(D-tD))[27:],6*(wq(nH)*(Hh-tH)),2*(wq(nT)*(T_-tT)),.7*(S-tS)[1,IN],3*q['R'],3*(w9*(P-tP))[9:],[2*(alone(x,q['dv'],1,i)-tA[1])],(2*w9*(om-tM))[9:]*('a' in cs)])
r=least_squares(rs,y0,diff_step=.01,x_scale=[max(.1,abs(u)*.3) for u in y0],max_nfev=25); q=build(r.x); print('=====',cs,'cost %.1f, was %.1f'%(r.cost,(rs(y0)**2).sum()/2),{k:np.round(u,4).tolist() for k,u in q.items() if k not in ('dv','raw')}); show(cs,q)
X=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/arms/p1.json')); e4=lambda y:round(float(y),4); V={**dict(m1=P0['mid'][1],s1=P0['share'][1],w1=P0['wider'],a1=M0['at'][1],c1=M0['cost'][1],ks=np.ones(3)),**q}
P=X['SWING.pass']; P['mid'][1]=e4(V['m1']); P['share'][1]=e4(V['s1']); P['wider'][1]=e4(V['w1']); X['SWING.mistime']['cost'][1]=e4(V['c1']); X['SWING.mistime']['at'][1]=round(float(V['a1']),2)
for n_,u in zip(('noStrike','oneStrike','twoStrike'),ko*V['ks']): X['SWING.'+n_]=e4(u)
X['SWING.push']=dict(late=[e4(q['pc'][0]),e4(q['pc'][1])],wide=e4(q['p'][1]),top=X['SWING.push']['top']); X['SWING.slow.early'][1]=e4(q['ea']); X['SWING.slow.up'][1]=e4(W['up']+q['us'])
for ty,y in zip(T,q['R']): X['TYPE.%s.reach'%ty]=e4(H2['TYPE.%s.reach'%ty]*np.exp(y))
json.dump(X,open(ou,'w'))
