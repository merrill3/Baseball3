# 7b2g9 parts 1 and 3: the hung collision with MLB's own swings in. Two reads. "Can't": MLB's launches above the highest the model gives that very swing at ANY place on the bat. "Replay": each swing takes the place of a like ball (depth, height, side, climb, hard or soft pitch; not tilt nor pointing), launch out. The direction (words of dir9's out/lead.json) makes them foul or fair.   python -I -W ignore model9.py [forms]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *; from multiprocessing import Pool
N=40000; SC=(9.,58.); LJ=json.load(open(H9+'/out/lead.json')) if os.path.exists(H9+'/out/lead.json') else {}
def take():
    D=swings(); D=D[D.la.notna()&D.ev.notna()&(D.haa.abs()<12)]; return [D[D.yr==y].sample(N,random_state=4).reset_index(drop=True) for y in Y]
def cellp(q): return (((np.digitize(q.front,[23,28,33,38])*3+np.digitize(q.z,[2.1,2.8]))*3+np.digitize(q.ins,[-.35,.25]))*3+np.digitize(q.aa,[5,13]))*2+q.kind.isin(KN[:3]).values

def donors(c,r):
    d=np.arange(len(c))
    for k in np.unique(c): j=np.flatnonzero(c==k); d[j]=j[r.permutation(len(j))]
    return d
def say(la,ceil,q,foul,old=None):   # the shares and shapes of one set of launches
    ex=np.round(la)-ceil; f=np.digitize(q.h,[24,28,32,36,40]); A=[q.h.values[f==i].mean() for i in range(6)]; sl=[-np.polyfit(A,[np.quantile(la[f==i],z) for i in range(6)],1)[0] for z in (.95,.99)]; o=ex>0; o5=ex>5; g=lambda k,n:[100*o5[k==i].mean() for i in range(n)]
    ex_=(np.round(la)-q.aa.values)-(90-q.h.values); fi=lambda c:np.digitize(q[c],q[c].quantile([.2,.4,.6,.8]).values)
    return np.r_[100*o.mean(),100*o5.mean(),100*(ex>10).mean(),100*o[foul].mean(),100*o[~foul].mean(),100*o5[foul].mean(),100*o5[~foul].mean(),100*foul[o5].mean() if o5.sum()>20 else np.nan,sl,g(np.digitize(q.ad,[-16,-8,-1,6,14,22]),7),g(np.digitize(q.ins,[-.7,-.3,.1,.5]),5),g(fi('h'),5),g(fi('aa'),5),100*(ex_>5).mean(),100*foul.mean()]
HD='over 0 5 10 | fouls\' and fair\'s over 0 | over 5 | fouls of those over 5 | tail falls 95 99 | over 5 by pointing (-16 -8 -1 6 14 22) | side away to in | tilt, fifths | climb, fifths | old line by 5 | fouls of all'
def show(n,m): m=np.asarray(m); p=np.nanmean(m,0); s=lambda a,b,f='%.1f':T(p[a:b],f); print('  %-44s %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s  (years over 0: %s; over 5: %s)'%(n,s(0,3),s(3,5),s(5,7),s(7,8,'%.0f'),s(8,10,'%.2f'),s(10,17),s(17,22),s(22,27),s(27,32),s(32,33),s(33,34),T([x[0] for x in m]),T([x[1] for x in m])))
def words(p,q): return np.clip(p[0]+p[1]*(q.front.values-30)/10+p[2]*q.ins.values,-20,45)
def replay(a):   # one set of launches from a form: (swings, words of the collision, sd, places drawn also inside the pitch's own speed); and the highest it can reach
    q,k,sd,sp=a; k=dict(k); w=k.pop('words',None); r=np.random.default_rng(sd)
    if w is not None: k['lead']=words(w,q)
    if k.get('flat'): k['flat']=np.full(len(q),float(k['flat']))
    o=solve9(q,q.la.values+r.uniform(-.5,.5,len(q)),**k); g=cellp(q)*9+(np.digitize(q.vbp,[74,78,82,86]) if sp else 0); d=donors(g,r); return np.round(run9(q,o[1][d],**k)[0]),o[2],d
def leds(): return [('led a b c, in the plane',dict(words=LJ['plane|a b c, no middle'])),('led a b c, round the vertical',dict(words=LJ['up|a b c, no middle'],how='up'))]
def form(a):
    q,k,mid,cam,seed=a; k=dict(k); w=k.pop('words',None); hb=k.pop('haab',0); r=np.random.default_rng(seed); th=k.get('how','plane')
    if w is not None: k['lead']=words(w,q)
    if hb: k['haa']=q.haa.values
    fl=k.get('flat',0.); k['flat']=np.full(len(q),fl) if np.ndim(fl)==0 and fl else fl
    lj=q.la.values+r.uniform(-.5,.5,len(q)); di,x,pk,xp,_=solve9(q,lj,**{z:v for z,v in k.items() if not(z=='flat' and np.ndim(v)==0)}); cant=[100*(q.la.values>pk+e).mean() for e in (.5,5,10)]; cf=[100*(q.la.values[(q.r==c).values]>pk[(q.r==c).values]+5).mean() for c in (2,3)]
    d=donors(cellp(q),r); xx=x[d]; lost=np.clip(1-q.ev.values/(1.23*q.bat.values+.2116*q.v.values),0,.7)[d]; L,Di,Sp=run9(q,xx,**k); p=Di+mid+r.normal(size=len(q))*(SC[0]+SC[1]*np.maximum(lost-.08,0)); foul=(abs(land_(p,L))>45)|(abs(Di-q.ad.values)>90); s=q
    if cam: s=q.copy(); n=len(q); s['aa']+=r.normal(0,3.6,n); s['ad']+=r.normal(0,3.8,n); s['ins']=q.ins
    c=ceil_(s.aa.values,s.h.values) if cam else q.ceil.values; out=say(L,c,s,foul); cw=None
    if cam:   # what the tracker's errors alone put past the model's own peak
        k2=dict(k); 
        if w is not None: k2['lead']=words(w,s)
        pk2=solve9(s,np.round(L),**{z:v for z,v in k2.items() if not(z=='flat' and np.ndim(v)==0)})[2]; cw=[100*(np.round(L)>pk2+e).mean() for e in (.5,5,10)]
    return out,cant,cf,cw
if __name__=='__main__':
    S=take(); print(HD); show('MLB',[say(q.la.values,q.ceil.values,q,(q.r==2).values) for q in S]); M=13.; g=lambda h,f:LJ.get('%s|%s'%(h,f)); F=[('kept .714 along the bat',{},M),('nothing kept',dict(bk=0.),M),('.714, the pitch\'s own way sideways',dict(haab=1),M),('.714, barrel 3 flatter',dict(flat=3.),M),('  5 flatter',dict(flat=5.),M),('  8 flatter',dict(flat=8.),M),('  13 flatter',dict(flat=13.),M)]
    if g('plane','a, no middle'): F+=[('lead a, in the plane',dict(words=g('plane','a, no middle')+[0,0]),0.),('lead a b c, in the plane',dict(words=g('plane','a b c, no middle')),0.),('lead a, round the vertical',dict(words=g('up','a, no middle')+[0,0],how='up'),0.),('lead a b c, round the vertical',dict(words=g('up','a b c, no middle'),how='up'),0.),('lead a b c and a middle, in the plane',dict(words=g('plane','a b c and a middle')[:3]),g('plane','a b c and a middle')[3])]
    J=[(q,k,m,cam,9) for n,k,m in F for cam in (0,1) for q in S]
    with Pool(4) as P: R=P.map(form,J,chunksize=1)
    for i,(n,k,m) in enumerate(F):
        a,b=R[6*i:6*i+3],R[6*i+3:6*i+6]; show(n,[x[0] for x in a]); show('   the tracker\'s errors on',[x[0] for x in b]); print('      can\'t: MLB\'s launches past the model\'s highest for that swing by .5 5 10: %s (by 5, by year %s; fouls %.2f fair %.2f) | made by the tracker\'s errors alone in the model\'s own balls: %s'%(T(np.mean([x[1] for x in a],0),'%.2f'),T([x[1][1] for x in a],'%.2f'),*np.mean([x[2] for x in a],0),T(np.mean([x[3] for x in b],0),'%.2f')))
