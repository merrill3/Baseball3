# 7b2r5n: when does MLB's runner on first wait halfway on a single in the air? The game's rule: he waits if (a fielder's seconds to spare + his error J) is over -X (X .4, J his judging error). Which X and J fit?   python3 -W ignore forms.py > out/forms.txt
import sys; sys.argv=['x','hb10:/root/w/r88']
from size import *
if __name__=='__main__':
    X=frames(); O=pd.read_pickle('/root/w9/all-hb10.pkl').set_index('id'); U=X['hb10']; U['sk']=O.sk.reindex(U.id).values; A=lambda d:d[(d.la>=10)&(d.outs<2)].copy()
    P={'24-25':A(X['MLB 24-25']),'2026':A(X['MLB 2026']),'ours (X .4, J in the game)':A(U)}; J=[];K=[]
    def two(d):   # both starts as rows, weighted later
        a=d.copy(); a['airm']=-9.; b=d.copy(); b['airm']=0.; return margin(a),margin(b)
    FM=[(x,j) for x in (-.4,-.2,0.,.2,.4,.7) for j in (0.,.15,.3)]
    n=P['ours (X .4, J in the game)'].id.nunique(); g=O.reindex(P['ours (X .4, J in the game)'].id.unique()); print('ours: waits %.1f of 100; a fielder within .4 s of it (no error) %.1f; within 0: %.1f'%(100*(g.sk==3).mean(),100*(g.airm>=-.4).mean(),100*(g.airm>=0).mean()))
    for w,d in P.items():
        m1,mh=two(d); 
        for x,j in FM:
            pw=(d.airm.values>=-x)*1. if j==0 else F((d.airm.values+x)/j); y=pd.concat([d.assign(m=m1,w=d.w*(1-pw)),d.assign(m=mh,w=d.w*pw)]); y=y[y.w>1e-9]; K.append((w,x,j,100*(d.w*pw).sum()/d.id.nunique())); J.append((D2(y),dict(F_,d=0.),.2,None,S0))
    with Pool(4) as p: R=p.map(boot,J,2)
    for w in P:
        i=[k for k in range(len(K)) if K[k][0]==w]; b=max(R[k][1] for k in i); print(w); 
        for x in (-.4,-.2,0.,.2,.4,.7): print('   X %+.1f: '%x+' | '.join('J %.2f waits %4.1f, %6.1f under, asks %+.2f'%(K[k][2],K[k][3],b-R[k][1],R[k][0]['a']) for k in i if K[k][1]==x))
