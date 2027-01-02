# 7b2y3d (744): MLB's shares for ERR.bases and ERR.steal, 2024 to 2026, and plan.md's test. Counts only.   python3 -I -W ignore shares744.py > out/shares744.txt    (needs /root/w/m645.pkl, retro.pkl; writes /root/w/words744.json)
import sys,os,json,re; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2y3a')
from lib729 import *
sys.path.insert(0,H)
KIND=['fumble','wild','catch','feed','dropOut','dropIn']
def kinds(M):   # an error that lost an out, by the kind the game can tell apart
    M=M[~M.bunt&M.what.isin(['fumble','wild','catch','drop'])].copy(); M['K']=M.what; d=M.what.eq('drop')
    M.loc[d,'K']=np.where(M.by[d]>=7,'dropOut','dropIn'); f=~d&M.b1.eq(2)&M.o.lt(2)&M.pos.isin([1,3,4,5,6])&M.ball.eq('ground')&(M.occ.astype(int)&1).gt(0); M.loc[f,'K']='feed'; return M
def er(x): p=x.mean(); return max(np.sqrt(max(p*(1-p),1e-9)/len(x)),x.groupby(level=0).mean().std(ddof=1)/3**.5)
NT=[0,0]; OUT={}
def test(name,x,y,c,la,lb):   # x: 0/1, c: the cell
    a,b=x[c],x[~c]
    if min(len(a),len(b))<30: print('   test %-44s %s %d, %s %d: too thin'%(name,la,len(a),lb,len(b))); return 0
    a.index,b.index=y[c].values,y[~c].values; d=a.mean()-b.mean(); z=d/max(np.hypot(er(a),er(b)),1e-9); NT[0]+=1; NT[1]+=abs(z)>2
    print('   test %-44s %s %.3f (%d), %s %.3f (%d): %+.1f errors %s'%(name,la,a.mean(),len(a),lb,b.mean(),len(b),z,'STANDS' if abs(z)>2 else '')); return z if abs(z)>2 else 0
def sh(v,lo,hi): n=len(v); return [round(float((v==i).sum()/n),4) for i in range(lo,hi+1)] if n else None
def bases():
    F=mlb(); G=F.groupby("y").game_pk.nunique(); M=kinds(F)
    for k in KIND:
        d=M[M.K==k]; occ=d.occ.astype(int); n,by=len(d)*2430/G.sum(),[int(round(v)) for v in d.groupby("y").size()*2430/G]; print('\n%s: %d plays, %.0f a season %s; batter ends first..home %s'%(k,len(d),n,by,[int((d.bt==i).sum()) for i in (1,2,3,4)]))
        x=(d.bt>1)*1.; test('batter past first, who is on',x,d.y,occ.eq(0),'nobody','somebody'); test('batter past first, outs',x,d.y,d.o.eq(2),'two out','under two')
        for f in (1,2,3):
            r=d[(occ&(1<<(f-1)))>0]; t=r['r%d'%f].astype(float)-f; s=r.bt.eq(1); need=(1<<(f-1))-1; fo=(r.occ.astype(int)&need)==need
            print('  from %d: batter stayed: n %d, took 0..%d %s; batter went: n %d %s'%(f,s.sum(),4-f,[int((t[s]==i).sum()) for i in range(0,5-f)],(~s).sum(),[int((t[~s]==i).sum()) for i in range(0,5-f)]))
            for w,c in ((2,'two or more'),) if f==1 else ((1,'one or more'),(2,'two')) if f==2 else ((1,'scores'),):
                v=(t[s]>=w)*1.; y=r.y[s]; test('from %d, %s, outs'%(f,c),v,y,r.o[s].eq(2),'two out','under two')
                if f>1: test('from %d, %s, forced'%(f,c),v,y,fo[s],'forced','free')
    print('\ntests made %d, standing %d'%tuple(NT)); return M
def steals():
    print('\nTHE STEAL (runner counts of steals made with nobody caught on the play; K+ and W+ doors in)')
    A=pd.read_pickle('/root/w/retro.pkl'); A=A[A.type=='regular'].copy(); e=A.ev.str.replace(r'[!?#]','',regex=True); h=e.str.partition('.')[0]; A['y']=A.gid.str[3:7].astype(int); S=A[h.str.match(r'(?:K\d*\+|W\+|IW\+|I\+)?SB[23H]')].copy(); g=A.groupby('y').gid.nunique(); R=[]
    for ev,occ,ends,y in zip(e[S.index],S.occ,S.ends,S.y):
        hd,_,av=ev.partition('.'); sb=[{'2':2,'3':3,'H':4}[b] for b in re.findall(r'SB([23H])',hd)]; E=[(int(m[1]),bool(m[2]),m[0]) for m in re.finditer(r'\d*E(\d)(/TH)?',av+' '+hd)]
        lead=max(sb); f=lead-1; R.append((y,lead,len(sb),E[0][0] if E else 0,bool(E and E[0][1]),ends.get(f,f)-lead if lead<4 else 0,ends.get(3) if 3 in ends and lead<4 and not (4 in sb) else np.nan,occ))
    R=pd.DataFrame(R,columns='y to n by th ex r3 occ'.split()); E=R.by>0; F=2430/g
    print('  plays with a steal made %d, %.0f a season; runners %.0f; with an error %d, %.1f a season %s; by who %s'%(len(R),len(R)*2430/g.sum(),R.n.sum()*2430/g.sum(),E.sum(),E.sum()*2430/g.sum(),list((R[E].groupby('y').size()*F).round(0).astype(int)),R[E].by.map(PN).value_counts().to_dict()))
    for t in (2,3,4): q=R[R.to==t]; print('  lead steal of %d: plays %d, errors %d, share %.4f (%.4f); extra bases 0.. %s'%(t,len(q),(q.by>0).sum(),(q.by>0).mean(),np.sqrt((q.by>0).mean()*(1-(q.by>0).mean())/len(q)),[int((q.ex[q.by>0]==i).sum()) for i in (0,1,2)]))
    q=R[R.to<4]; z=test('steal error, by the base stolen',(q.by>0)*1.,q.y,q.to.eq(3),'third','second'); w=q[(q.by>0)]
    test('steal of second, extra base, man on third',(w.ex[w.to==2]>0)*1.,w.y[w.to==2],w.r3[w.to==2].notna(),'on','not')
    t=w[w.to==2]; on=t[t.r3.notna()]; print('  second, a man on third and not stealing: errors %d of %d such steals; the runner went n %d, third scored %d; stayed n %d, scored %d'%(len(on),((q.to==2)&q.r3.notna()).sum(),(on.ex>0).sum(),((on.ex>0)&(on.r3==4)).sum(),(on.ex==0).sum(),((on.ex==0)&(on.r3==4)).sum()))
    no=t[t.r3.isna()]; print('  second, nobody on third: extra %s;  third: extra %s, one-steal plays %s'%([int((no.ex==i).sum()) for i in (0,1,2)],[int((w.ex[w.to==3]==i).sum()) for i in (0,1)],[int((w.ex[(w.to==3)&(w.n==1)]==i).sum()) for i in (0,1)]))
    print('  by who and the base stolen:',{t:w[w.to==t].by.map(PN).value_counts().to_dict() for t in (2,3)}); print('  nobody moved on it at all: %d'%((w.ex==0)&~(w.r3==4)).sum())
    return R
if __name__=='__main__': bases(); steals()
