# 7b2r6b part 1: outs and tries by field and cell, MLB each year beside our sixteen hbf seasons; no reader.   python3 -W ignore cells.py > out/cells.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2r']
import both; from both import *
Q=[('hbf',[591,592,593,594,595,596,597,598],'/root/w/r632'),('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]
K=[('first to third, air u2','s13',lambda d:(d.la>=9.5)&(d.outs<2)),('first to third, ground u2','s13',lambda d:(d.la<9.5)&(d.outs<2)),('second to home, all','s2h',lambda d:d.outs>=0)]
M=both.mlb(); O=pd.concat([both.ours(*q) for q in Q],ignore_index=True); SP=np.quantile(M[M.kind=='s13'].v.dropna(),[.2,.4,.6,.8])
def side(d): s=np.where(d.pos==7,-1,np.where(d.pos==9,1,0)); q=np.where(d.pos==8,d.p,d.p*s); return q   # corners: + toward his line
C=[('all',lambda d:d.outs>=0),('under 220 ft',lambda d:d.far<220),('220 to 260',lambda d:d.far.between(220,260,inclusive='left')),('260 to 300',lambda d:d.far.between(260,300,inclusive='left')),('300 up',lambda d:d.far>=300)]
CC=lambda p:[('line, 32 deg up',lambda d:side(d)>=32),('straight, 22 to 32',lambda d:(side(d)>=22)&(side(d)<32)),('gap, under 22',lambda d:side(d)<22)] if p!=8 else [('to left of him',lambda d:d.p< -5),('straight',lambda d:d.p.between(-5,5)),('to right of him',lambda d:d.p>5)]
D=[('liners, 10 to 20',lambda d:d.la<20),('flies, 20 up',lambda d:d.la>=20)]+[('speed fifth %d'%(i+1),lambda d,i=i:np.searchsorted(SP,d.v.values)==i) for i in range(5)]
er=lambda p,n:np.sqrt(np.maximum(p*(1-p),1e-9)/np.maximum(1,n))
if __name__=='__main__':
    over=[]; print('tries of 100 | outs of 100 tries (error) [outs]: 2024, 2025, 2026 ; all ; ours ; MLB less ours in errors (the error at our rate on MLB\'s plays, and ours\' own)')
    for n,k,f in K:
        for p,l in ((7,'left'),(8,'center'),(9,'right')):
            print('== %s, %s'%(n,l))
            for c,g in C+CC(p)+(D if 'ground' not in n else D[2:]):
                r=[]
                for d in (M[M.y==2024],M[M.y==2025],M[M.y==2026],M,O): x=d[(d.kind==k)&(d.pos==p)]; x=x[f(x)]; x=x[g(x)]; r.append((len(x),x.tried.sum(),x.out.sum()))
                a,b=r[3],r[4]; T=lambda q:100*q[1]/max(1,q[0]); U=lambda q:100*q[2]/max(1,q[1]); po=(b[2]+1)/(b[1]+2); zo=(U(a)/100-U(b)/100)/np.hypot(er(po,a[1]),er(po,b[1])); pt=b[1]/max(1,b[0]); zt=(T(a)-T(b))/100/np.hypot(er(pt,a[0]),er(pt,b[0])); over.append((n,l,c,zt,zo))
                print('  %-20s tries %s ; %5.1f ; %5.1f ; %+.1f | outs %s ; %4.1f (%.1f) [%d] ; %4.1f [%d] ; %+.1f  [%d plays]'%(c,' '.join('%4.0f'%T(q) for q in r[:3]),T(a),T(b),zt,' '.join('%4.1f'%U(q) for q in r[:3]),U(a),100*er(U(a)/100,a[1]),a[2],U(b),b[2],zo,a[0]))
    q=pd.DataFrame(over,columns='kind field cell zt zo'.split()); print('\ncells over two errors (tries; outs) of cells: '); print(q.groupby(['kind','field']).agg(tries=('zt',lambda v:(v.abs()>2).sum()),outs=('zo',lambda v:(v.abs()>2).sum()),cells=('zt','size')).to_string())
    R=pd.read_pickle('/root/w9/m.pkl'); de=R.drop_duplicates('ab').set_index('ab').des; print('\nTHE BATTER, first to third under two out in the air: of 100 plays he is on second when it ends (his words: "to 2nd")')
    m=M[(M.kind=='s13')&(M.la>=9.5)&(M.outs<2)].copy(); w=m.ab.map(de).fillna(''); bat=w.str.extract(r'^(?:.*?upheld: |.*?overturned: )?(.*?) singles')[0].fillna('?'); m['b2']=[(b+' to 2nd') in s for b,s in zip(bat,w)]; m['cut']=w.str.extract(r'on the throw, (.*?)(?:\. |\.$|$)')[0].fillna('').str.count(' to ')>1
    for p,l in ((7,'left'),(8,'center'),(9,'right')): x=m[m.pos==p]; print('  %-7s held %.0f, went and safe %.0f, out %.0f [%d]; outs by a cutoff %d'%(l,100*x[x.tried==0].b2.mean(),100*x[(x.tried==1)&(x.out==0)].b2.mean(),100*x[x.out==1].b2.mean(),x.out.sum(),x[x.out==1].cut.sum()))
