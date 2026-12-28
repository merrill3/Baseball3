# 7b2f6i (598), part 2: from the bench of MLB's balls (P0-F) to our seasons' own balls (P0-sF), through of 1,000, step by step: one thing of our seasons laid on MLB's (weights by a model of which file a ball is from), each order's end the same; and the legs' answer to the same ball.   python3 -W ignore eleven.py [ARM=v0]
import sys; ARMN=next((a[4:] for a in sys.argv if a[:4]=='ARM='),'P0'); sys.argv=['x','v0','YEARS=2024,2025']; from lib66 import *; from sklearn.ensemble import HistGradientBoostingClassifier as GB
s=season43('g4',(545,546,547)); s=s[s.b>=0].reset_index(drop=True)
def fr(o,ev,la,g,R,b): return pd.DataFrame(dict(ev=ev,la=la,g=g,R=np.asarray(R,int),b=np.asarray(b,int),t=((o.who>=6)&(o.who<=8)).values*1.,i=o.i.values))
a=pd.DataFrame(np.fromfile('/root/w/t/%s-F.f32'%ARMN,'f4').reshape(-1,28).astype('f8'),columns=OC); q=pd.read_pickle('/root/w/q.pkl'); a=a[a.foul==0]; i=a.i.astype(int).values; k=np.isin(q.y.values[i],(2024,2025)); a,i=a[k],i[k]; A=fr(a,q.ev.values[i],q.la.values[i],q.q.values[i],q.R.values[i],np.nan_to_num(q.b.values[i]))
o=pd.DataFrame(np.fromfile('/root/w/t/%s-%s.f32'%(ARMN,'sF' if ARMN=='P0' else 'sT'),'f4').reshape(-1,28).astype('f8'),columns=OC); o=o[o.foul==0]; j=o.i.astype(int).values; B=fr(o,s.ev.values[j],s.la.values[j],s.q.values[j],s.R.values[j],s.b.values[j])
CUT_=9.5; full=B; hi=B[B.la>=CUT_]
print(ARMN,'MLB la whole degrees: %.3f of rows; most %.1f; seasons most %.2f. Seasons\' balls from 9.5 to 10: %.1f of 100, through %.0f of 1,000; without them the seasons read %.1f, not %.1f'%((A.la%1==0).mean(),A.la.max(),B.la.max(),100*len(hi)/len(B),1000*hi.t.mean(),1000*B[B.la<CUT_].t.mean(),1000*B.t.mean()))
cum=lambda d,x:(d.la<x).mean(); print('  share of low balls by launch, one degree each, 4 to 9 (MLB; seasons rounded to whole):',f5([100*(A.la==z).mean() for z in range(3,10)],'%.2f'),'|',f5([100*(np.floor(B[B.la<CUT_].la+.5)==z).mean() for z in range(3,10)],'%.2f'))
B=B[B.la<CUT_].reset_index(drop=True); rr=np.random.default_rng(1); u=rr.uniform(-.5,.5,int(A.i.max())+1); u2=rr.uniform(-.05,.05,int(A.i.max())+1); A['la']=A.la+u[A.i.astype(int)]; A['ev']=A.ev+u2[A.i.astype(int)]
print(ARMN,'bench through %.0f, balls %d; seasons %.0f, %d'%(1000*A.t.mean(),len(A),1000*B.t.mean(),len(B)))
def w(cols,seed=0):   # weight on the bench's balls that gives them the seasons' mix of cols (out of fold by ball)
    X=np.r_[A[cols].values,B[cols].values]; y=np.r_[np.zeros(len(A)),np.ones(len(B))]; W=np.r_[np.full(len(A),1/len(A)),np.full(len(B),1/len(B))]*len(y)/2; g=np.r_[A.i.values,B.i.values].astype(int)%5; p=np.zeros(len(A))
    for f in range(5): m=GB(max_iter=150,max_leaf_nodes=31,min_samples_leaf=200,learning_rate=.1,random_state=seed).fit(X[g!=f],y[g!=f],sample_weight=W[g!=f]); z=g[:len(A)]==f; p[z]=m.predict_proba(X[:len(A)][z])[:,1]
    r=p/(1-p); return r/r.mean()
th=lambda v:1000*np.average(A.t,weights=v); base=1000*A.t.mean()
for order in (['R','b','ev','la','g'],['g','la','ev','b','R'],['ev','la','R','g','b']):
    p=base; r=[]
    for n in range(1,6): v=th(w(order[:n])); r.append('%s %+.1f'%(order[n-1],v-p)); p=v
    print('  order',' '.join(order),': bench %.0f |'%base,' | '.join(r),'| all five laid on: %.1f | what the same balls still differ by %+.1f'%(p,1000*B.t.mean()-p))
print('means and spread: ev, la, |direction|:'); [print('  ',n,'ev',f5(np.percentile(d.ev,[10,25,50,75,90])),'la',f5(np.percentile(d.la,[10,25,50,75,90])),'dir',f5(np.percentile(d.g,[10,25,50,75,90])),'R %.3f'%d.R.mean(),'bases 0 1 more %s'%f5([100*(d.b==0).mean(),100*(d.b==1).mean(),100*(d.b>1).mean()])) for n,d in (('MLB',A),('seasons',B))]
m=GB(max_iter=200,min_samples_leaf=200).fit(A[['ev','la','g','R','b']],A.t); B['e']=m.predict_proba(B[['ev','la','g','R','b']])[:,1]; print('seasons less what the bench says for the same ball, of 1,000 in the band:')
for c,bn in (('ev',(0,60,70,80,88,95,102,125)),('la',(-90,-40,-20,-10,-5,0,5,10)),('g',(-46,-34,-21,-8,0,12,25,46)),('b',(0,1,2,8)),('R',(0,1,2))): print('  ',c,' | '.join('%g: %+.0f (n %.0f)'%(l,1000*(x.t-x.e).mean(),len(x)) for l,h in zip(bn,bn[1:]) for x in [B[(B[c]>=l)&(B[c]<h)]] if len(x)>300))
