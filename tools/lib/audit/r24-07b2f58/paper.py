# 7b2f58 (748): the proof, then the five numbers and the 15 judging rows.   python3 -I -B -W ignore paper.py proof | fit
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib58 import *
if sys.argv[1]=='proof':
    T=tell('proof.txt'); d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number events'.split(),low_memory=False) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]); d=d[d.events.notna()].drop_duplicates(['game_pk','at_bat_number']); T('PROOF balls in play a game: MLB %.1f'%(len(d)/d.game_pk.nunique()))
    m=load(); f=m[m.st==1]; T('first only',c(f,'db1'),'| second only',c(m[m.st==2],'db2'),'| third only',c(m[m.st==4],'db3')); T('first only by seconds: '+' | '.join(n+' '+c(f[(f.tc>=a)&(f.tc<b)],'db1') for n,a,b in BANDS)); T('catches %d; no place for %d'%(len(m),m.miss.sum())); sys.exit()
m=load(); T=tell('fit.txt'); P,I=fit(m); g_=np.random.default_rng(58); J=judge(m); R=[];V=[]
for i in range(200):
    z=m.iloc[g_.integers(0,len(m),len(m))]; p,_=fit(z); R.append(p); V.append([100*ours(d,p,k).mean() if n[:2]!='15' else ours(d,p,k).sum()/3 for n,d,k in judge(z)])
e=np.std(R,0); T('NUMBERS (error): '+', '.join('%s %.2f (%.2f)'%(n,a,b) for n,a,b in zip(('sd','W','b','g','f'),P,e))+' | near %.1f far %.1f error %.1f, %.2f s apart, read %s'%(I['near'],I['far'],I['e'],I['dt'],I['read'])); ve=np.std(V,0); past=[0,0]; n_=0
for (n,d,k),s in zip(J,ve):
    o=ours(d,P,k); y=[d.y.values==t for t in (2024,2025,2026)]
    if n[:2]=='15': q=[d[k].values[t].sum() for t in y]; a=np.mean(q); ea=max(np.sqrt(d[k].sum())/3,np.std(q,ddof=1)/3**.5); b=o.sum()/3; by=[o[t].sum() for t in y]
    else: a,ea,q=sh(d,k); b=100*o.mean(); by=[100*o[t].mean() for t in y]
    z=(b-a)/np.hypot(ea,s); n_+=1; past[0]+=abs(z)>2; past[1]+=abs(z)>3
    T('%-38s n %4d%s | MLB %.1f (%s) %.1f | paper %.1f (%s) %.1f | %+.1f errors; by MLB alone %+.1f%s'%(n,len(d),' THIN' if len(d)<30 else '',a,f0(q),ea,b,f0(by),s,z,(b-a)/ea,' PAST THREE' if abs(z)>3 else ' PAST TWO' if abs(z)>2 else ''))
T('past two %d, past three %d, of %d'%(past[0],past[1],n_))
