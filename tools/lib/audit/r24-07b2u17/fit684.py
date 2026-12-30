# 7b2u17: e4 and e4h from e2's seasons (plan.md): the level of tries by how often alone; the hand's cost on feet at release.   python3 -u -W ignore fit684.py e2 SEED ..
from lib684 import *; import copy
from scipy.optimize import brentq,minimize_scalar
arm=sys.argv[1]; S=[int(x) for x in sys.argv[2:]]; l0=lev5(arm); C,t=load(DD,arm,S); c=C[C.base==1].reset_index(drop=True); c3=C[C.base==2].reset_index(drop=True); H,A=prep(c); A.attrs['nc']=len(c); pw,nc,_=played_who(arm,S)
pk=pd.factorize(A.p.astype(str)+'/'+A.y.astype(str))[0]; left=A.left.values.astype(int); nh=np.bincount(c.left.values.astype(int)); HABIT=.7344; LEAD=.23; AIMREL=.34
BK=['band %d'%i for i in range(5)]; M={k:(x[0],x[1]) for k,x in zip(BK,OM['bands']['all tries'])}
def LR(w): a=np.bincount(left,w); return a[1]/nh[1]/(a[0]/nh[0])
def third(l): return (E0.emu(c3,l,2)['g0']*mult(l['when'],c3,1)).sum()*KAP/len(S)
def rel(l): e,w=goes(c,H,A,l); return hrows(e['T2'],e['d'],A.left,pk,w)['relhand']
def cost(w): r=who_goes(A,w,KAP,nc); return sum(((r[k]-M[k][0])/M[k][1])**2 for k in BK)
def read(l):
    e,w=goes(c,H,A,l); r=who_goes(A,w,KAP,nc); m=lambda x,q:(w*x)[q].sum()/w[q].sum(); L,R=left==1,left==0; h=hrows(e['T2'],e['d'],A.left,pk,w); lead=e['T2']-e['gain']
    r.update(LR=LR(w),out=100*m(e['pout'],w>=0),outL=100*m(e['pout'],L),outR=100*m(e['pout'],R),gainL=m(e['gain'],L),gainR=m(e['gain'],R),leadLR=m(lead,L)-m(lead,R),relhand=h['relhand'],relAll=m(e['T2'],L)-m(e['T2'],R),dhand=h['dhand'],tries=w.sum()*KAP/len(S),third=third(l)); return r
def hand(l,k,r,v): l=copy.deepcopy(l); l['when']['hand'][k][r]=float(v); return l
def leftfor(l):                 # the left-hander's share at .78 (goes are in proportion to it, but for the handed starts)
    f=lambda v: LR(goes(c,H,A,hand(l,0,1,v))[1])-.78; return hand(l,0,1,brentq(f,.1,9.,xtol=1e-4))
T0=third(l0); l=copy.deepcopy(l0); l['habit']=HABIT; print('e2, its habit at .7344 and nothing else:',{k:round(float(v),3) for k,v in read(l).items() if k in BK+['tries','third','out']})
q=T0/third(l); l['when']['hand'][1]=[x*q for x in l['when']['hand'][1]]; print('third: total of goes %.1f, factor %.4f'%(T0,q))
o=minimize_scalar(lambda v:cost(goes(c,H,A,leftfor(hand(l,0,0,v)))[1]),bounds=(.4,1.1),method='bounded',options=dict(xatol=5e-4)); l=leftfor(hand(l,0,0,o.x)); print('e4: right %.4f, left %.4f; the five bands cost %.2f'%(*l['when']['hand'][0],o.fun))
def save(l,out):
    rd=lambda x:[rd(y) for y in x] if isinstance(x,(list,tuple)) else {k:rd(y) for k,y in x.items()} if isinstance(x,dict) else round(float(x),4); hd=l.pop('handed'); l=rd(l); l['handed']=hd; b=json.load(open(HA+'/../r24-07b2u15/arms/e2.json'))
    b.update({'CPU.steal.when':l['when'],'CPU.steal.habit':l['habit']}); [b.update({'STEAL.'+k:l[k]}) for k in ('leftCost','leftLead') if l.get(k)]; json.dump(b,open(HA+'/arms/%s.json'%out,'w')); json.dump(l,open(HA+'/arms/l%s.json'%out,'w')); return l
l4=save(l,'e4'); lh=dict(copy.deepcopy(l4),leftLead=LEAD); rl=read(leftfor(dict(lh)))
k=brentq(lambda x: rel(leftfor(dict(lh,leftCost=x)))-AIMREL,1e-4,.12,xtol=1e-4); lh=save(leftfor(dict(lh,leftCost=k)),'e4h'); print('e4h: leftLead %.2f, leftCost %.4f, left %.4f'%(LEAD,lh['leftCost'],lh['when']['hand'][0][1]))
R=[read(l0),read(lev5('e3h')),read(l4),rl,read(lh)]; print('  %-12s %8s %8s %8s %8s %8s'%('emulated','e2','e3h','e4','lead only','e4h')); print('\n'.join('  %-12s '%k+' '.join('%8.3f'%r[k] for r in R) for k in R[0]))
