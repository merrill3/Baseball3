# 7b2r5j, the sheet's proof 2: MLB's flies through the game's own parts, before a season of 555 to 560.   python3 -W ignore proof2.py > out/proof2.txt
#   (a) as the sheet has it (fit.py's last table): part A's parts (549 to 554), the two lucks, `home` and the asking put on them by hand. (b) the BUILT game's parts (a8, 104 to 107, from the builder's js/):
#   its own seconds already hold `home`, how cleanly it was caught, his true spot and start; its runners' own error; only the asking and the luck after are added as the code does.
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5h']
from fit import *
def built():
    U=base.ours([104,105,106,107],'/root/w/r82','a8'); U=U[U.spare==U.pos]; o=ruler(U,spot=False)[0]; return dict(U=U,rs=(U.own-o).values,sp=(o-U.m).values,J=(U.est-U.true).values,AR={p:U.arm[U.pos==p].values for p in (7,8,9)},V=U.v.values)
PA=base.parts(); PB=built(); import glob; _C=np.concatenate([np.loadtxt(g) for g in sorted(glob.glob('/tmp/clean-*'))]); PC=dict(PB,rs=PB['rs']+np.random.default_rng(1).choice(_C,len(PB['rs'])))
def one(a):
    w,sd=a; K=('none out','one out','left','center','right'); p,h,S=dict(a=(PA,.53,.33),b=(PC,HOME,0.),c=(dict(PC,J=PA['J'],AR=PA['AR'],V=PA['V']),HOME,0.))[w]; x=play2(M,p,h,.25,S,.34,reps=60,seed=sd); return [100*x.went[Q[k](x.assign(m=0))].mean()-100*M[Q[k](M)].went.mean() for k in K],100*x.o.sum()/x.went.sum()
if __name__=='__main__':
    P=base.parts(); B_=built(); e=B_['rs']+B_['sp']; print("built game's seconds less the reader's: mean %+.3f (home .53 less .42 is .11), sd %.3f (clean .33 with the reader's .068 is .337) | his own error sd %.3f (part A's %.3f)"%(e.mean(),e.std(),B_['J'].std(),P['J'].std()))
    import glob; C=np.concatenate([np.loadtxt(g) for g in glob.glob('/tmp/clean-*')]); print('how cleanly it was caught, as the built game drew it: %d draws, mean %+.3f, sd %.3f'%(len(C),C.mean(),C.std())); B_['rs']=B_['rs']+np.random.default_rng(1).choice(C,len(B_['rs']))
    f=lambda x,k:100*x.went[Q[k](x.assign(m=0))].mean(); K=('none out','one out','left','center','right'); m={k:f(M,k) for k in K}; print('MLB  '+rows(M)+' | outs of tries %.1f'%(100*M.o.sum()/M.went.sum())); from multiprocessing import Pool
    J=[(w,sd) for w in 'abc' for sd in range(5,21)]
    with Pool(4) as p: R=dict(zip(J,p.map(one,J)))
    for w,n in (('a',"(a) the sheet's: part A's parts, today's bat"),('b',"(b) the built game's parts"),('c',"(c) the built game's, but part A's error of judging, arms and legs")):
        v=np.array([R[(w,sd)][0] for sd in range(5,21)]); print('  %-66s '%n+' '.join('%s %+.2f (%.2f; %+.2f to %+.2f)'%(k,v[:,i].mean(),v[:,i].std()/4,v[:,i].min(),v[:,i].max()) for i,k in enumerate(K))+' | outs of tries %.1f'%np.mean([R[(w,sd)][1] for sd in range(5,21)]))
