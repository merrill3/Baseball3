# 7b2r5e: three looks after habit.py. (1) the control's +.03: does our game treat that score otherwise, or are its flies others? (2) ahead by 3+; one size for a lopsided score either way. (3) third, blanks left out.   python3 -W ignore look.py > out/look.txt
from habit import *
import habit
g=FORMS['behind by 3+, 4th on (ruled)']; ah=lambda d:d_(d)<=-3
SPL.clear(); SPL.update({'behind by 3+ 4th on':[g],'ahead by 3+':[ah],'one size, 3+ either way, any inning':[lambda d:d['diff'].abs()>=3],'... from the 4th':[lambda d:(d['diff'].abs()>=3)&(d.inn>=4)],'... from the 4th, own sizes (behind, ahead)':[g,lambda d:ah(d)&(d.inn>=4)],'behind 4th on, ahead any':[g,ah],'behind; ahead innings 1-3, 4-6, 7 on':[g,lambda d:ah(d)&(d.inn<4),lambda d:ah(d)&d.inn.between(4,6),lambda d:ah(d)&(d.inn>=7)],'behind; ahead by 1, 2, 3, 4+':[g]+[lambda d,k=k:d_(d)==-k for k in (1,2,3)]+[lambda d:d_(d)<=-4]})
if __name__=='__main__':
    O=mine([104,105,106,107,555,556,557,558,559,560],'/root/w/r82'); O2=mine(list(range(104,112)),'/root/w/r81'); O2=O2[O2.seed>=108].reset_index(drop=True); O=pd.concat([O,O2],ignore_index=True); DS['o']=O; DS['e']=O[O.seed<=107].reset_index(drop=True); DS['f']=O[(O.seed>107)&(O.seed<200)].reset_index(drop=True); DS['v']=O[O.seed>500].reset_index(drop=True)
    for x in (DS['e'],DS['f'],DS['v'],O): pass
    N=24; J=[(w,k,s) for w in 'abm' for k in SPL for s in [None]+list(range(N))]+[('o',k,None) for k in SPL]+[(w,None,None) for w in 'abmoefv']+[(w,'behind by 3+ 4th on',s) for w in 'efvo' for s in [None]+list(range(N))]
    with Pool(4) as p: R=dict(zip(J,p.map(rd,J,4)))
    sh=lambda w,k:(lambda v,l,e:' '.join('%+.3f (%.3f)'%x for x in zip(v[1:],e[1:]))+'; %+.1f'%(l-R[(w,None,None)][1])+(', error from that %.3f'%(abs(v[1])/max(1e-9,(2*max(0,l-R[(w,None,None)][1]))**.5)) if len(v)==2 else ''))(*R[(w,k,None)],np.std([R[(w,k,s)][0] for s in range(N)],0) if (w,k,0) in R else [0]*9)
    print('(1) THE CONTROL, a8 (no habit in the game), behind by 3+ from the 4th: 104-107 %s | 108-111 %s | 555-560 %s | fourteen seasons %s'%tuple(sh(w,'behind by 3+ 4th on') for w in 'efvo'))
    G=g(O).values
    print('  the game\'s own seconds (his estimate, before the catch\'s draw) less what he asks, bands: tries of 100, group [flies] and rest'); z=(O.est-np.where(O.outs==0,.407,.203)).values
    for a,b in ((-9,-.4),(-.4,-.2),(-.2,0),(0,.2),(.2,.4),(.4,.8),(.8,9)): k=(z>=a)&(z<b); print('    %+.1f to %+.1f: %.1f [%d], %.1f [%d]'%(a,b,100*O.went[k&G].mean(),(k&G).sum(),100*O.went[k&~G].mean(),(k&~G).sum()))
    b=np.array([-9,-.8,-.6,-.4,-.2,0,.2,.4,.6,.8,1.,1.3,9]); q=np.digitize(z,b); r=pd.Series(O.went[~G]).groupby(q[~G]).mean(); ex=pd.Series(q[G]).map(r); print('  tries in the group %.1f; the rest\'s tries at the same seconds %.1f (error %.1f)'%(100*O.went[G].mean(),100*ex.mean(),100*np.sqrt((ex*(1-ex)).sum())/G.sum()))
    print('  group against rest, means: '+' | '.join('%s %.3f %.3f'%(c,O[c][G].mean(),O[c][~G].mean()) for c in ('s','v','arm','D3','late','ang')))
    print('\n(2) 24-25 | 2026 | all three || our a8, fourteen seasons')
    for k in SPL: print('  %-44s '%k+' | '.join(sh(w,k) for w in 'abm')+' || '+sh('o',k))
    X3={'MLB':both.mlb(),'ours':both.ours('a8',[104,105,106,107,555,556,557,558,559,560],'/root/w/r82')}; print('\n(3) TAG-UPS FOR THIRD (no one on third)')
    for n,d in X3.items():
        d=d[(d.kind=='f2t')&d.v.notna()&d.p.notna()&d.far.notna()].reset_index(drop=True); b=g(d).values*1.; Z=np.column_stack([np.ones(len(d))]+[(d.pos==p)*1. for p in (8,9)]+[(d.pos==p)*(d.far-290)/40 for p in (7,8,9)]+[((d.far-290)/40)**2,d.p/20,(d.outs==1)*1.,d.v-27.5,b]).astype(float); y=d.tried.values; w=np.zeros(Z.shape[1])
        for _ in range(40): pr=1/(1+np.exp(-np.clip(Z@w,-30,30))); I=np.linalg.inv((Z*(pr*(1-pr))[:,None]).T@Z+1e-6*np.eye(Z.shape[1])); w=w+np.clip(I@(Z.T@(y-pr)),-1,1)
        m=(pr*(1-pr)).mean(); print('  %-5s behind by 3+ from the 4th: %d flies, tries %.1f; others %d, %.1f; the same fly, runner and outs: %+.1f of 100 (%.1f)'%(n,b.sum(),100*y[b>0].mean(),(b==0).sum(),100*y[b==0].mean(),100*w[-1]*m,100*I[-1,-1]**.5*m))
