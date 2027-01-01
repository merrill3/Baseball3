# 7b2y3b3 (735): the ground ball's 75 rows (errors counted alike, as 733's words733.py) and the steal's 30, the arm with the lever against joined, beside the null pair (joined against joinedn); all three arms read from their own plays.
#   SEEDS="691 692 693 694" X=y3 D=/root/w/r727 python3 -W ignore rows735.py gb|st > out/rows735-gb.txt     TAB=1 also holds joined and joinedn to 727's own table (the spent proof). Our packed rows under /root/w are made anew each run.
import os,sys,re,glob; K=sys.argv[1]; HH=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HH+'/../r24-07b2pt2'); sys.dont_write_bytecode=True; import lib727; from lib727 import *; sys.argv=['x']
SE=tuple(int(s) for s in os.environ['SEEDS'].split()); lib727.S4=SE; Y=os.environ['X']; A=(Y,'joined','joinedn'); WN=((3,'first'),(4,'second'),(5,'third'),(6,'short'),(1,'pitcher'))
def table(f,c):   # 727's printed table
    L=open(HH+'/../r24-07b2pt2/out/'+f).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('row | ')); arms=L[i].split(' | ')[2:]; return np.array([float(l.rsplit(' | ',len(arms)+1)[2+arms.index(c)].split()[0]) for l in L[i+1:] if l.strip()])
def alike(a,T,names):   # the five "words, kinds ours makes" rows with our errors on hits left out, as MLB's side is
    o=pd.read_pickle('/root/w/f48-%s.pkl'%a); h=o['hit'].astype(bool)
    for p,n in WN:
        k=(o.qe==p)&(o.qE!=1)&~h; e=o.end.eq(p); i=[j for j,x in enumerate(names) if x=='F words, kinds ours makes, '+n]; assert len(i)==1; v=[k[o.y==s].sum()/e[o.y==s].sum() for s in sorted(o.y.unique())]; q=k.sum()/e.sum(); T[i[0]]=(100*q,100*max(np.sqrt(q*(1-q)/e.sum()),np.std(v,ddof=1)/len(v)**.5))
def count(t,a,b,names,m,show):
    s=np.hypot(a[:,1],b[:,1]); z=(a[:,0]-b[:,0])/np.where(s>0,s,1); w=np.where(abs(z)>2)[0]; print('  %s: %d of %d rows past two errors, %d past three; root mean square %.2f'%(t,len(w),len(z),(abs(z)>3).sum(),(z*z).mean()**.5))
    for q in (w if show else []): print('     %-44s MLB %.2f | %.2f against %.2f | %+.1f errors, %s'%(names[q],m[q],a[q,0],b[q,0],z[q],'toward' if abs(a[q,0]-m[q])<abs(b[q,0]-m[q]) else 'away'))
def main():
    X={}; print('the ground ball\'s 75 rows' if K=='gb' else 'the steal\'s 30 rows',SE,flush=True)
    if K=='gb':
        for a in A:
            for f in glob.glob('/root/w/*-%s.pkl'%a):
                if re.match(r'(f|t|o)\d\d[a-z]?-',os.path.basename(f)): os.remove(f)
        proof('/root/w/s31',A); sys.path.insert(0,M7+'r24-07b2f50'); import lib50; assert tuple(lib50.SEEDS)==SE
        M=lib50.T50('MLB'); names=['%s %s'%k for k in zip(M['g'],M['n'])]; m=np.asarray(M['lv']); assert len(names)==75
        for a in A: t=lib50.T50(a); X[a]=np.array([t['lv'],t['er']]).T
        raw={a:v.copy() for a,v in X.items()}
        for p in sorted(glob.glob('/root/w/[fo][0-9][0-9]*-*.pkl')):   # no packed row of other seasons was read
            q=pd.read_pickle(p)
            if p.rsplit('-',1)[1][:-4] in A: assert hasattr(q,'columns') and 'y' in q and set(q.y.unique())==set(SE),(p,'not these seasons')
        for a in A: alike(a,X[a],names)
        j=[names.index('F words, kinds ours makes, '+n) for _,n in WN]; print('  the five words, as read and alike: '+'; '.join('%s %s'%(a,' '.join('%.2f/%.2f'%(raw[a][i,0],X[a][i,0]) for i in j)) for a in A)); f='gb-rows.txt'; count('as read, %s against joined'%Y,raw[Y],raw['joined'],names,m,0)
    else:
        os.environ['D']='/root/w/r727'; proof('/root/w/r727',A); sys.path.insert(0,M7+'r24-07b2u18'); import lib686
        R=json.load(open(M7+'r24-07b2u18/rule684.json'))['rows']; N=list(R); names=[k.strip() for k in N]; m=np.array([R[k][0] for k in N]); f='st-rows.txt'; raw=X
        for a in A: x=lib686.rows30(a,list(SE)); X[a]=np.array([x[k][:2] for k in N],float)
    if os.environ.get('TAB'): print('  held to 727\'s printed table, largest gap: '+'; '.join('%s %.3f'%(a,abs(raw[a][:,0]-table(f,a)).max()) for a in A[1:])+('; MLB %.3f'%abs(m-table_mlb(f)).max()))
    count('%s against joined at two decimals (733\'s way)'%Y,X[Y],X['joined'].round(2),names,m,0)
    count('%s against joined'%Y,X[Y],X['joined'],names,m,1); count('the null pair, joined against joinedn',X['joined'],X['joinedn'],names,m,1); count('%s against joinedn'%Y,X[Y],X['joinedn'],names,m,0)
def table_mlb(f): L=open(HH+'/../r24-07b2pt2/out/'+f).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('row | ')); n=len(L[i].split(' | '))-2; return np.array([float(l.rsplit(' | ',n+1)[1].split()[0]) for l in L[i+1:] if l.strip()])
if __name__=='__main__': main()
