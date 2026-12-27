# 7b2e: an arm from a refitted rule: arm g with SWING.steer's numbers from rule-NAME.json, `open` if it has one, and the turn table with speed.   python3 arm.py NAME OUT [noturn|noopen]
import json,sys,numpy as np; n,out,*k=sys.argv[1:]; A=json.load(open('../r24-07b2d/arms/g.json')); S=A['SWING.steer']
if n!='g':
    X=json.load(open('/root/w/rule-%s.json'%n))['X']; r=lambda v,d=4:round(float(v),d); kn=lambda s:(lambda y:[r(v,3) for v in y-y[5]])(np.r_[0,np.cumsum(np.exp(s)*9)]); G=np.array([X['g%d'%i] for i in range(10)]); H=np.array([X['h%d'%i] for i in range(10)])
    S.update(A=r(X['A']),bat=r(X['bat']),inside=r(X['c']),topped=r(X['kt']),under=r(X['ku']),sd=r(X['s0']),lost=r(abs(X['kk'])),turned=r(X['uu']),stray=dict(at=r(X['w']),turned=r(X['wt']),lost=r(X['wk']),mid=r(X['m2'],2),sd=r(np.exp(X['s2']),2)),ground=kn(G),air=kn(G+H),left=[r(X['rl'],2),r(X['ra'],2)])
    if X.get('j0') and 'noopen' not in k: S['open']=[r(X['j%d'%i],3) for i in range(10)]
if 'noturn' not in k: T=json.loads(open('out/turnfit.txt').read().strip().split('\n')[-1]); S['turn'].update(T)
json.dump(A,open(out,'w'),indent=1)
