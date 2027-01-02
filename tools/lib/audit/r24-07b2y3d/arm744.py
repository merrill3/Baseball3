# 7b2y3d (744): the two levers from MLB's counts by plan.md's rule; writes arms/y6.json and y6n.json.   python3 -I -W ignore arm744.py > out/arm744.txt
#   After the counts were seen (said in the report): a runner from first has rows apart for "batter stayed" and "batter went" in every kind, because the batter past first forces two bases; a thin "went" row is that kind's runners who took two or more.
import os,sys,io,contextlib,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import shares744 as Z; from shares744 import *
H=os.path.dirname(os.path.abspath(__file__)); F=mlb(); M=kinds(F); W={}
def quiet(*a):
    with contextlib.redirect_stdout(io.StringIO()): return Z.test(*a)
def nsh(v,n): return [round(float((v==i).mean()),4) for i in range(n)]
print('rows: a word is one list, or [free under two out, free two out, forced under two, forced two out]; n behind each')
for k in KIND:
    d=M[M.K==k]; w={'bat':[round(float((d.bt==i).mean()),4) for i in (1,2,3,4)],'run':[]}; print('\n%s bat %s (n %d)'%(k,w['bat'],len(d)))
    for f in (1,2,3):
        r=d[(d.occ.astype(int)&(1<<(f-1)))>0].copy(); r['t']=r['r%d'%f].astype(float)-f; r['s']=r.bt.eq(1); need=(1<<(f-1))-1; r['fo']=(r.occ.astype(int)&need)==need; r['o2']=r.o.eq(2); S=r[r.s]; G=r[~r.s]; n=5-f; thin=len(G)<30
        if f==1: stay,go=S,(G if not thin else r[r.t>=2]); note='' if not thin else ' (went thin, %d: all who took two or more)'%len(G)
        else: stay,go=(r,r) if thin else (S,G); note=' (went thin, %d: one row)'%len(G) if thin else ''
        by=[]
        if f>1:   # the test is made on the batter-stayed runners, as planned
            for nm,c in (('out','o2'),('force','fo')):
                z=max([abs(quiet('',(S.t>=q)*1.,S.y,S[c],'','')) for q in ((1,2) if f==2 else (1,))]); by+=[(z,nm,c)] if z else []
        if len(by)==2:
            cells=[int(((S.fo==a)&(S.o2==b)).sum()) for a in (0,1) for b in (0,1)]; print('   from %d both stand; the four cells %s'%(f,cells)); by=by if min(cells)>=30 else [max(by)]
        def word(x):
            if not by: return nsh(x.t,n)
            cs=[c for _,_,c in by]; return [nsh(x.t[np.logical_and.reduce([x[c]==dict(fo=a,o2=b)[c] for c in cs])],n) for a in (False,True) for b in (False,True)]
        ws,wg=word(stay),(nsh(go.t,n) if (f==1 or not thin) else word(go)); w['run'].append([ws,wg]); print('   from %d: stayed %s (n %d) | went %s (n %d)%s%s'%(f,ws,len(stay),wg,len(go),note,' | split by '+', '.join(x[1] for x in by) if by else ''))
    W[k]=w
# the steal: errors on which somebody moved, on steals of second and third, no runner out on the play
with contextlib.redirect_stdout(io.StringIO()): R=Z.steals()
q=R[R.to<4]; e=q[(q.by>0)&((q.ex>0)|(q.r3==4))]; a=e[(e.to==2)&e.r3.isna()]; b=e[(e.to==2)&e.r3.notna()]; c=e[e.to==3]; who=e.by.map(PN).value_counts()
ST={'p':round(len(e)/len(q),5),'alone':nsh(a.ex,3)[1:],'third':nsh(b.ex[b.ex>=0],3),'who':{k:round(v/len(e),4) for k,v in who.items()}}
print('\nsteal: %d errors somebody moved on, of %d steals of second or third: %s; alone n %d, a man on third n %d (third scored on %d), steals of third n %d, scored on %d'%(len(e),len(q),json.dumps(ST),len(a),len(b),(b.r3==4).sum(),len(c),(c.ex>0).sum()))
print('\nthe feed\'s row is a read only (the architect): it stays BALL.two.err\'s and is not in the arms')
J=H+'/../r24-07b2pt1/arms/'; A=json.load(open(J+'joined3.json')); A['ERR.bases']={k:v for k,v in W.items() if k!='feed'}; A['ERR.steal']=ST; json.dump(A,open(H+'/arms/y6.json','w')); N=json.load(open(J+'joined3n.json')); x=[k for k in N if k not in A]; assert len(x)==1
json.dump({**A,x[0]:N[x[0]]},open(H+'/arms/y6n.json','w')); A['ERR.bases']={k:v for k,v in W.items() if k not in('feed','fumble')}; json.dump(A,open(H+'/arms/y6f.json','w')); json.dump(W['feed'],open('/root/w/feed744.json','w')); print('null copies add',x,'; y6f is y6 without the fumble row')
