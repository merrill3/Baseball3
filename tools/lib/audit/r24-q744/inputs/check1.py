# v744 inputs lens: counts only. python3 -I -W ignore check1.py
import sys,os,json,itertools
SP='/tmp/claude-0/s/436410762147/scratchpad/v744/inputs'
sys.path.insert(0,SP+'/code/r24-07b2y3d'); sys.path.insert(0,SP+'/code/r24-07b2y3a')
from lib729 import *
import shares744 as Z
F=mlb(); M=Z.kinds(F); W=json.load(open('/home/user/Baseball3/tools/lib/audit/r24-07b2y3d/arms/y6.json'))['ERR.bases']
RE=pd.read_pickle(SP+'/w/re645.pkl')
def er(x,y):
    p=x.mean(); return max(np.sqrt(max(p*(1-p),1e-9)/len(x)), x.groupby(y.values).mean().std(ddof=1)/3**.5), np.sqrt(max(p*(1-p),1e-9)/len(x)), x.groupby(y.values).mean().std(ddof=1)/3**.5
def test(name,x,y,c):
    a,b=x[c],x[~c]; ya,yb=y[c],y[~c]
    if min(len(a),len(b))<30: print('  %-40s %d / %d too thin (%.3f, %.3f)'%(name,len(a),len(b),a.mean() if len(a) else np.nan,b.mean() if len(b) else np.nan)); return
    ea,eb=er(a,ya),er(b,yb); d=a.mean()-b.mean(); z=d/np.hypot(ea[0],eb[0]); zc=d/np.hypot(ea[1],eb[1])
    print('  %-40s in %.3f (%d; by year %s) out %.3f (%d; by year %s): rule %+.2f errors, counts alone %+.2f %s'%(name,a.mean(),len(a),list(a.groupby(ya.values).size()),b.mean(),len(b),list(b.groupby(yb.values).size()),z,zc,'STANDS' if abs(z)>2 else ''))
print('A. THE BATTER BY WHO IS ON (share past first; the session tested only nobody/somebody and outs)')
for k in ['fumble','wild','catch','dropOut','dropIn']:
    d=M[M.K==k]; occ=d.occ.astype(int); x=(d.bt>1)*1.
    print(k,len(d))
    test('nobody on vs somebody (session)',x,d.y,occ.eq(0))
    test('man on first vs not',x,d.y,(occ&1)>0)
    test('man on first vs other men on only',x[occ>0],d.y[occ>0],((occ&1)>0)[occ>0])
    test('man on second vs not',x,d.y,(occ&2)>0)
    test('man on third vs not',x,d.y,(occ&4)>0)
    for nm,c in (('man on first',(occ&1)>0),('no man on first',(occ&1)==0),('nobody on',occ==0),('on, first empty',(occ>0)&((occ&1)==0))):
        q=d[c]; print('     %-18s n %3d  batter ends first..home %s  past first %.3f'%(nm,len(q),[int((q.bt==i).sum()) for i in (1,2,3,4)],(q.bt>1).mean() if len(q) else np.nan))
def dist(w,occ,outs,bat_row=None):
    """exact outcome distribution of lostOutEnds: list of (prob, bat, ends)"""
    out=[]; br=bat_row or w['bat']
    for bat in (1,2,3,4):
        pb=br[bat-1]
        if pb==0: continue
        st=[(pb,bat,(None,None,None),True)]
        for i in range(3):
            nx=[]
            for p,beh,e,forced in st:
                if not (occ>>i)&1: nx.append((p,beh,e,False)); continue
                ww=w['run'][i][1 if bat>1 else 0]; row=ww[(2 if forced else 0)+(1 if outs==2 else 0)] if isinstance(ww[0],list) else ww
                for t,pt in enumerate(row):
                    if pt==0: continue
                    to=min(4,max(i+1+t,beh+1 if beh<4 else 4)); ee=list(e); ee[i]=to; nx.append((p*pt,to,tuple(ee),forced))
            st=nx
        out+=[(p,bat,e) for p,beh,e,fo in st]
    return out
def val(occ,outs,bat,ends):
    runs=(bat==4)+sum(1 for v in ends if v==4); o2=0
    for v in [bat]+list(ends):
        if v and v<4: o2|=1<<(v-1)
    return runs, runs+RE[o2,outs]-RE[occ,outs]
print('\nB. EACH ROW ON MLB\'S OWN BASE STATES AND OUTS (exact, no draws) AGAINST MLB\'S OWN MARGINAL')
def table(k,bat_by=None,label=''):
    d=M[M.K==k]; acc={}
    def add(key,row,mlb,n=1): a=acc.setdefault(key,[0,0.,0.]); a[0]+=n; a[1]+=row; a[2]+=mlb
    for occ,outs,bt,r1,r2,r3 in zip(d.occ.astype(int),d.o.astype(int),d.bt,d.r1,d.r2,d.r3):
        act=[r1,r2,r3]; D=dist(W[k],occ,outs,bat_by(occ) if bat_by else None)
        add('batter past first',sum(p for p,b,e in D if b>1),bt>1)
        if occ&1: add('batter past first, man on first',sum(p for p,b,e in D if b>1),bt>1); add('from first, two or more',sum(p for p,b,e in D if e[0]>=3),act[0]>=3); add('from first, home',sum(p for p,b,e in D if e[0]==4),act[0]==4)
        if occ&2: add('from second, moves',sum(p for p,b,e in D if e[1]>=3),act[1]>=3); add('from second, home',sum(p for p,b,e in D if e[1]==4),act[1]==4)
        if occ&4: add('from third, home',sum(p for p,b,e in D if e[2]==4),act[2]==4)
        if (occ&3)==3: add('from second home, man on first too',sum(p for p,b,e in D if e[1]==4),act[1]==4)
        if (occ&3)==2: add('from second home, first empty',sum(p for p,b,e in D if e[1]==4),act[1]==4)
        rv=[(p,)+val(occ,outs,b,e) for p,b,e in D]; ra=val(occ,outs,int(bt),[None if not (occ>>i)&1 else int(act[i]) for i in range(3)])
        add('runs on the play',sum(p*r for p,r,v in rv),ra[0]); add('run value of the ends',sum(p*v for p,r,v in rv),ra[1])
        if occ&1: add('run value, man on first',sum(p*v for p,r,v in rv),ra[1])
        if occ: add('run value, somebody on',sum(p*v for p,r,v in rv),ra[1])
        else: add('run value, nobody on',sum(p*v for p,r,v in rv),ra[1])
    print('%s%s  (%d errors)'%(k,label,len(d)))
    for key,(n,row,m) in acc.items():
        pr,pm=row/n,m/n; se=np.sqrt(max(pm*(1-pm),1e-9)/n) if 'run' not in key else np.nan
        print('   %-36s n %4d   row gives %.3f   MLB %.3f   diff %+.3f%s'%(key,n,pr,pm,pr-pm,'' if se!=se else '  (%+.1f count errors)'%((pr-pm)/se)))
for k in ['fumble','wild','catch','dropOut','dropIn']: table(k)
print('\nC. THE SAME WITH THE BATTER\'S SHARE COUNTED APART FOR A MAN ON FIRST (MLB counts, as counted)')
for k in ['dropOut','dropIn','wild','fumble','catch']:
    d=M[M.K==k]; occ=d.occ.astype(int); a=d[(occ&1)>0]; b=d[(occ&1)==0]
    ra=[float((a.bt==i).mean()) for i in (1,2,3,4)]; rb=[float((b.bt==i).mean()) for i in (1,2,3,4)]
    table(k,lambda o,ra=ra,rb=rb: ra if o&1 else rb,' batter split by man on first')
