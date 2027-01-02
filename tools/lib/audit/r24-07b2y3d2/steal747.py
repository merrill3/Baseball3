# 7b2y3d2 (747): MLB's counts for ERR.steal by third taken or not and by the base stolen, pickoff breaks out (Retrosheet's pitch string), and the arms.   python3 -I -W ignore steal747.py > out/steal747.txt     (after rows747.py; writes arms/y7.json, y7n.json, y7f.json)
import sys,os,json,re,io,contextlib; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2y3d')
import shares744 as Z; from shares744 import *
H=os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()): R=Z.steals()
A=pd.read_pickle('/root/w/retro.pkl'); A=A[A.type=='regular']; h=A.ev.str.replace(r'[!?#]','',regex=True).str.partition('.')[0]; S=A[h.str.match(r'(?:K\d*\+|W\+|IW\+|I\+)?SB[23H]')]; assert len(S)==len(R)   # the same rows in the same order as steals()
pit=S.pit.fillna('').str.replace(r'[.>*]','',regex=True).values; R['po']=[bool(re.search(r'(?<!\+)[123]$',p)) for p in pit]; R['none']=pit==''; R['mv']=(R.by>0)&((R.ex>0)|(R.r3==4)); F=2430/A.groupby(A.gid.str[3:7]).gid.nunique().sum()
def line(n,q): e=q[q.mv]; a=e.groupby('y').size()/q.groupby('y').size(); p=len(e)/max(len(q),1); print('  %-34s steals %5d (%.0f a season), errors somebody moved on %3d: %.5f (%.5f; by year %s)  by %s'%(n,len(q),len(q)*F,len(e),p,(p*(1-p)/max(len(q),1))**.5,[round(x,3) for x in a],e.by.map(PN).value_counts().to_dict())); return p
q=R[R.to<4]; print('strings missing %.4f; steals of home %d with %d errors, left out'%(R.none.mean(),(R.to==4).sum(),((R.to==4)&(R.by>0)).sum()))
c2e=(q.to==2)&q.r3.isna(); c2t=(q.to==2)&q.r3.notna(); c3=q.to==3
for po in (True,False):
    print('pickoff breaks' if po else 'the rest'); p=[line(n,q[c&(q.po==po)]) for n,c in (('second, third empty',c2e),('second, third taken',c2t),('third',c3))]
g=q[~q.po]; e=g[g.mv]; print('errors nobody moved on, the rest: %d; runner out on the play after the steal, the rest: %d of them errors used %d'%(((g.by>0)&~g.mv).sum(),(g.ex<0).sum(),(e.ex<0).sum()))
a=e[(e.to==2)&e.r3.isna()]; b=e[(e.to==2)&e.r3.notna()]; c=e[e.to==3]; sh=lambda v,L:[round(float((v==i).mean()),4) for i in L]
def who(x): w=x.by.map(PN).value_counts(); return {k:round(v/len(x),4) for k,v in w.items()}
ok=lambda m:len(m)>=30
ST={'p':[round(x,5) for x in p[:2]]+[round(p[2] if ok(c) else len(e[e.to==2])/len(g[g.to==2]),5)],'alone':sh(a.ex[a.ex>=0],(1,2)),'third':sh(b.ex[b.ex>=0],(0,1,2)),'who':[who(e[e.to==2]),who(c if ok(c) else e)]}
print('alone n %d, third taken n %d (scored %d), steals of third n %d (scored %d)\n%s'%(len(a),len(b),(b.r3==4).sum(),len(c),(c.ex>0).sum(),json.dumps(ST)))
print('a season: the chance times MLB\'s own steals, pickoff breaks out: %.0f errors, the run from third on %.0f of them'%(len(e)*F,len(b)*F))
J=H+'/../r24-07b2pt1/arms/'; B=json.load(open('/root/w/bases747.json')); X=json.load(open(J+'joined3.json')); N=json.load(open(J+'joined3n.json')); x=[k for k in N if k not in X]; assert len(x)==1
X['ERR.bases']=B; X['ERR.steal']=ST; json.dump(X,open(H+'/arms/y7.json','w')); json.dump({**X,x[0]:N[x[0]]},open(H+'/arms/y7n.json','w')); X['ERR.bases']={k:v for k,v in B.items() if k!='fumble'}; json.dump(X,open(H+'/arms/y7f.json','w'))
