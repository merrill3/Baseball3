# 7b2g1f parts 1b and 2: (i) an identity: with the hitter held, the "gap" is only LHP less RHP over both sides of hitter; (ii) what a mph of the pitcher's own fastball is worth inside each hand pair, and what the hands' own difference would ask; (iii) the sinkers' four cells: what is thrown.   python3 -W ignore sinker0.py [2026]
from holds import *
def dem(d,X): g=pd.factorize(d.id)[0]; n=np.bincount(g); return X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g]
def slope(q,extra,cols=('ins','z','gap')):
    X=[q[c].values.astype(float) for c in cols]+[q.ins.values**2,q.z.values**2]+[q[c].values.astype(float) for c in extra]; X=dem(q,np.column_stack(X)); y=dem(q,q.front.values[:,None])[:,0]; I=np.linalg.pinv(X.T@X); b=I@(X.T@y); e=y-X@b; g=pd.factorize(q.pitcher)[0]; U=np.zeros((g.max()+1,X.shape[1])); np.add.at(U,g,X*e[:,None]); C=I@(U.T@U)@I; m=len(extra); return b[-m:],np.sqrt(np.diag(C))[-m:]
PR=[('RvR',True,True),('RvL',True,False),('LvL',False,True),('LvR',False,False)]
if __name__=='__main__':
    print('##',Y); PR=[('RvR',True,True),('RvL',True,False),('LvL',False,True),('LvR',False,False)]; d['lhp']=(d.R!=d.same)
    print('a mph more of the pitcher\'s own fastball, inches out in front, inside each hand pair (side, height, mph under it held; hitter held; error by pitchers)')
    for k in range(6):
        o=[]; 
        for n,R,s in PR:
            q=d[(d.k==k)&(d.R==R)&(d.same==s)]; b,e=slope(q,['fb']); o.append('%s %+.2f (%.2f)'%(n,b[0],e[0]))
        q=d[d.k==k]; f=q.groupby('lhp').fb.mean(); print('  %s %s | his fastball: RHP %.1f LHP %.1f'%(KN[k],'  '.join(o),f[False],f[True]))
    S0=d[d.k==1]; mx=pd.read_pickle('/root/w/setfor.pkl'); print([c for c in mx.columns])
    print('sinkers, what is thrown: mean by cell, and 10 50 90')
    for c in ('v','fb','gap','ins','z','rise','tow','rs','hin','vaa','release_pos_z','release_extension','strikes','bat_speed','share'):
        print('  %-18s'%c,' | '.join('%s %6.2f (%s)'%(n,S0[(S0.R==R)&(S0.same==s)][c].mean(),' '.join('%.1f'%x for x in S0[(S0.R==R)&(S0.same==s)][c].quantile([.1,.5,.9]))) for n,R,s in PR))
