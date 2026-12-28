# 7b2r6 part 2: MLB's first to third under two out, in the air and on the ground, through the built rule, beside ours (hbf).   python3 -W ignore air.py > out/air.txt
from airlib import *
Q=[('hbf',[591,592,593,594,595,596,597,598],'/root/w/r632'),('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]; Y={'2024':(2024,),'2025':(2025,),'24-25':(2024,2025),'2026':(2026,),'all':(2024,2025,2026)}
def frame_(w):
    if w=='ours': o=[ourss(*q) for q in Q]; return pd.concat([d.assign(id=d.id+i*10**7) for i,d in enumerate(o)],ignore_index=True),(.14,.35)
    M=mlbs(); return M[M.y.isin(Y[w])],((.125,.399) if w=='2026' else (.144,.4375))
def one(a): w,i=a; d,bt=frame_(w); x=make(d[KIND2[i][1](d)],bt); S={f:solve2(x,f) for f in FITS}; p=S['E','U'][0]; return w,i,x.n,100*x.t.mean(),x.o.sum(),100*x.o.sum()/x.t.sum(),S,x.ll(B0).sum(),x.rate(*[B0[k] for k in 'dSUEa']),bands(x,B0),bands(x,p),bands(x,S['E','U','d','a'][0])
if __name__=='__main__':
    for q in Q: tossed(*q)
    W=list(Y)+['ours']
    with Pool(4) as p: R={(q[0],q[1]):q for q in p.imap(one,[(w,i) for w in W[::-1] for i in (0,1)],1)}
    pickle.dump(R,open('/root/w9/air632.pkl','wb'))
    for i in (0,1):
        print('== '+KIND2[i][0]+' (as built: d 0, seen .75, unseen .34, error .23, asks 0)')
        for w in W:
            _,_,n,t,o,oo,Q_,l0,rt,b0,b1,b2=R[w,i]; print('%-6s [%d] tries %.1f, outs %.2f of 100 tries [%d]; the built rule on these balls %.1f, %.2f'%(w,n,t,oo,o,*rt))
            for f,(p,l,e) in Q_.items(): print('      %-10s %+6.1f points | '%(''.join(f),l-l0)+' '.join('%s %.3f (%.3f)'%(k,p[k],e[k]) for k in f))
        for w in ('24-25','2026','all'):
            for f in (('E',),('U',),('E','U'),('d','a'),('E','U','d','a')): p,q=R[w,i][6][f],R['ours',i][6][f]; print('   %s less ours, %-5s '%(w,''.join(f))+' '.join('%s %+.3f (%.3f)'%(k,p[0][k]-q[0][k],np.hypot(p[2][k],q[2][k])) for k in f))
        print('   by seconds to spare (under -.4 | -.4 to 0 | 0 to .4 | .4 to .8 | .8 up | all)')
        for w in ('24-25','2026','all','ours'):
            _,_,n,t,o,oo,Q_,l0,rt,b0,b1,b2=R[w,i]
            for nm_,j,k in (('tries of 100',1,5),('outs of 100 tries',4,6)): print('      %-6s %-18s made '%(w,nm_)+' '.join('%5.1f'%b[j] for b in b0)+' | as built '+' '.join('%5.1f'%b[k] for b in b0)+' | E U sized '+' '.join('%5.1f'%b[k] for b in b1)+' | E U d a '+' '.join('%5.1f'%b[k] for b in b2))
            print('      %-6s %-18s      '%(w,'outs, of tries')+' '.join('%d/%d'%(b[3],b[2]) for b in b0))
