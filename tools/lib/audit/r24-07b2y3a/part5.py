# 7b2y3a part 5: what an error that lost the out costs, and why ours is cheaper.   python3 -I -W ignore part5.py > out/part5.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib729 import *
M,O=load(); M=M[~M.bunt&M.w.notna()].copy(); RE=pd.read_pickle('/root/w/re645.pkl'); M['i']=M.inning
def least(occ,o):   # the least an error gives: batter to first, forced men one base
    r=0; n=1
    if occ&1:
        if occ&2: 
            if occ&4: r=1
            n|=2|4
        else: n|=2|(occ&4)
    else: n|=occ&6
    return r+RE[n,o]-RE[occ,o]
LE={(a,b):least(a,b) for a in range(8) for b in range(3)}
def base(d):
    d['occ']=d.occ.astype(int); d['o']=d.o.astype(int); d['g']=np.where(d.ball.eq('ground'),'g','a'); p=d[d.what.isna()&~d.hit&d.made.gt(0)&(d.g.eq('a')|d.pos.le(6))]; return p.groupby(['g','occ','o']).w.mean()
bM=base(M); R={}
def parts(d,b,rest):
    k=pd.MultiIndex.from_frame(d[['g','occ','o']]); L=np.array([LE[x,y] for x,y in zip(d.occ,d.o)]); return pd.DataFrame(dict(occ=d.occ.values,o=d.o.values,y=d.y.values,cost=d.w.values-b.reindex(k).values,A=L-b.reindex(k).values,AM=L-bM.reindex(k).values,B=d.w.values-L,F=rest))
KM=['fumble','wild','catch','drop']; KO=KM+['feed']
m=M[M.what.isin(KM)].copy(); fol=np.where(m.i<=9,m.rest-m.runs-RE[np.where(m.outs2>=3,0,m.occ2).astype(int),m.outs2.clip(0,3).astype(int)],np.nan); pm=parts(m,bM,fol); pm['what']=m.what.values
print('\nA. Runs an error over the out it lost, the same table for both (error) [years]; x a season')
def sh(n,p,f): v=p.cost; print('  %-18s %.3f (%.3f) [%s] x %.0f = %.0f | least %.3f bases given %.3f | what follows %+.3f (%.3f)'%(n,v.mean(),v.std()/np.sqrt(len(v)),' '.join('%.2f'%q for q in v.groupby(p.y).mean()),len(v)*f,v.sum()*f,p.A.mean(),p.B.mean(),p.F.mean(),p.F.std()/np.sqrt(p.F.notna().sum())))
fM=2430/M.game_pk.nunique(); sh('MLB all',pm,fM)
for k in KM: sh('MLB '+k,pm[pm.what==k],fM)
for a,o in O.items():
    d=o[(o.foul==0)].copy(); bo=base(d); e=d[d.what.isin(KO)].copy(); T=o.attrs['RT']; own=np.array([0 if q>=3 else T.get(int(c)*3+int(q),0) for c,q in zip(e.occ2,e.outs2)]); fol=np.where(e.i<=9,e.rest.astype(float)-e.runs-own,np.nan); po=parts(e,bo,fol); po['what']=e.what.values; f=2430/o.game_pk.nunique(); R[a]=po
    sh(a+' all',po,f)
    for k in KO:
        if (po.what==k).sum(): sh(a+' '+k,po[po.what==k],f)
    x,y=pm.cost.mean(),po.cost.mean(); print('   the gap %.3f = who is on %.3f + what the out was worth %.3f + bases given %.3f'%(x-y,pm.A.mean()-po.AM.mean(),po.AM.mean()-po.A.mean(),pm.B.mean()-po.B.mean()))
    # of the bases: the kinds' mix against each kind's own
    q=po.copy(); q['K']=q.what.replace({'feed':'wild'}); wo=q.groupby('K').size()/len(q); b1=pm.groupby('what').B.mean(); print('   bases: by the mix of kinds %.3f, inside kinds %.3f'%(pm.B.mean()-(wo*b1.reindex(wo.index)).sum(),(wo*b1.reindex(wo.index)).sum()-po.B.mean()))
    print('   our own run table over MLB\'s, runs at the start of an inning %.3f for %.3f; man on first, one out %.3f for %.3f'%(T[0],RE[0,0],T[1*3+1],RE[1,1]))
# like with like (written after the rows above were seen): the batter's out lost, and a man ahead of him
pm['b1']=m.b1.values; j=O['joined']; e=j[(j.foul==0)&j.what.isin(KO)]; po=R['joined']; po['ah']=(e.what.eq('feed')|(e.what.eq('wild')&e.b.gt(1))).values
print('\nA2. Like with like (after the first look): MLB | joined')
for n,x,y in (("the batter's out lost",pm[pm.b1.eq(1)],po[~po.ah]),('a man ahead of him lost',pm[pm.b1.gt(1)],po[po.ah])):
    sh('MLB '+n,x,fM); sh('joined '+n,y,2430/j.game_pk.nunique()); print('   the gap %.3f = who is on %.3f + the out %.3f + bases given %.3f'%(x.cost.mean()-y.cost.mean(),x.A.mean()-y.AM.mean(),y.AM.mean()-y.A.mean(),x.B.mean()-y.B.mean()))
    print('   man on, of 100: none %.0f %.0f; first %.0f %.0f'%(100*(x.occ==0).mean(),100*(y.occ==0).mean(),100*(x.occ%2==1).mean(),100*(y.occ%2==1).mean()))
print('\nB. Where men end, of 100: batter on second or better; man on first two bases or more')
for n,d in (('MLB',m),)+tuple((a,o[o.what.isin(KO)&(o.foul==0)]) for a,o in O.items()):
    for k in KO:
        q=d[d.what==k]; 
        if len(q)<20: continue
        for t,z in ((k,q),)+(((k+' infield',q[q.by<=6]),(k+' outfield',q[q.by>=7])) if k=='drop' else ()): f1=z[(z.occ.astype(int)&1)>0]; print('  %-7s %-14s %3.0f [%d]   %3.0f [%d]'%(n,t,100*(z.bt>1).mean(),len(z),100*(f1.r1.astype(float)>=3).mean(),len(f1)))
