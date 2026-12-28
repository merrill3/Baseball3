# 7b2r4c (570): (1) the plate's extra on hits against flies: v s more on a hit's throw home alone, scanned. (2) third asks the run table's price and no more (care 0). Every fit from two starts, the better kept.   python3 -W ignore more70.py
import ex70; from ex70 import *
def r2(a):
    n,ys,v,hold,price=a; D=load(ys); D=[(k,o,d,m0+(v if k=='s2h' else 0),r) for k,o,d,m0,r in D]; Z=Z0.copy(); Z[[0,1,2]]=.35,.2,.45
    if price: Z[11]=0
    R=[fit(D,hold,z,price) for z in (Z0,Z)]; z,l=max(R,key=lambda t:t[1]); return n,v,z,l
if __name__=='__main__':
    V=(-.3,-.15,0,.15,.3); J=[(y,ys,v,{},False) for y,ys in Y for v in V]+[(y+' third asks the price, no care',ys,0,{11:0.},True) for y,ys in Y]+[(y+' third asks the price + care',ys,0,{},True) for y,ys in Y]
    with Pool(4) as p: R=p.map(r2,J,1)
    for i,(y,_) in enumerate(Y): q=R[5*i:5*i+5]; print(y,"a hit's throw home over a fly's:",' | '.join('%+.2f ll %.1f'%(r[1],r[3]) for r in q),'| best %+.2f (%.2f)'%curve([r[1] for r in q],[r[3] for r in q])); print('   at 0:',say(q[2][2],q[2][3]))
    for n,v,z,l in R[10:]: print(n,'| care %+.2f |'%z[11],say(z,l))
