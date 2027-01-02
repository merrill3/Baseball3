# my own count: for each of the 75 rows (717's plan), how many of the plays it counts have the bases full. Counts and shares only.
import pandas as pd, numpy as np, json
m=pd.read_pickle('/root/w/f48-MLB.pkl'); m.attrs={}
v=lambda s:np.asarray(s,bool)
print('plays',len(m),'years',sorted(m.y.unique()))
print('bases codes (count):',{int(k):int(c) for k,c in m.bases.value_counts().sort_index().items()})
print('outs codes:',{int(k):int(c) for k,c in m.outs.value_counts().sort_index().items()})
full=v(m.bases==7); f2=full&v(m.outs<2)
print('bases full, all outs: %d of %d = %.2f%%; under two out %d = %.2f%%'%(full.sum(),len(m),100*full.mean(),f2.sum(),100*f2.mean()))
EV=((0,75),(75,90),(90,999)); en=('under 75','75 to 90','90 up'); LA=((-99,-10),(-10,0),(0,10)); ln=('under -10','-10 to 0','0 up')
ST=((-99,-27),(-27,-9),(-9,9),(9,27),(27,99)); SB=((0,26),(26,27),(27,28),(28,99)); MEN=((3,'first'),(4,'second'),(5,'third'),(6,'short')); MP=MEN+((1,'pitcher'),)
R=[]; al=np.ones(len(m),bool)
def add(g,n,k,x,q): R.append((g,n,k,v(x)&v(q),v(q)))
for i,(a,b) in enumerate(EV):
    for j,(s,t) in enumerate(LA): add('A','hits, %s mph, %s'%(en[i],ln[j]),1000,m.hit,(m.ev>=a)&(m.ev<b)&(m.la>=s)&(m.la<t))
for a,b in ST: add('A','hits, %d to %d degrees'%(a,b),1000,m.hit&(m.g>=a)&(m.g<b),al)
for a,b in SB: add('A','infield hits, sprint %d to %d'%(a,b),100,m.hit&m.end.between(1,6),(m.bs>=a)&(m.bs<b))
for p,n in MP: add('B','hits, '+n,1000,m.hit&(m.end==p),al)
F=v(m.fd); f4=F&v(m.end.between(3,6)); g4=f4&v(m.gone)
for p,n in MEN: add('C','gone, '+n,100,m.gone,F&v(m.end==p))
for i,(a,b) in enumerate(EV): add('C','gone, the four, '+en[i],100,m.gone,f4&v((m.ev>=a)&(m.ev<b)))
for i,n in enumerate(('slow','middle','fast')): add('C','gone, the four, %s runner'%n,100,m.gone,f4&v(m.rt==i))
for p,n in MEN: add('C','out at second of gone, '+n,100,m.o2,g4&v(m.end==p))
add('C','failed of gone, the four',100,m.fl,g4); add('C','runner past second of failed',100,m.fp,g4&v(m.fl))
for p,n in MEN: add('D','double plays, '+n,100,m.turn,F&v(m.end==p))
add('D','double plays, the four',100,m.turn,f4)
for i,(a,b) in enumerate(EV): add('D','double plays, the four, '+en[i],100,m.turn,f4&v((m.ev>=a)&(m.ev<b)))
for p,n in ((4,'second'),(6,'short')): add('D','himself of gone, '+n,100,m.self,g4&v(m.end==p))
for i,n in enumerate(('himself, one out','feed, one out','second first, one','second first, two','himself then second')): add('D','first: '+n,100,m.k5==i,m.k5>=0)
P=F&v(m.end==1); C=F&v(m.end==2)
add('E','pitcher gone',100,m.gone,P); add('E','pitcher, out at second of gone',100,m.o2,P&v(m.gone)); add('E','pitcher, turned of outs at second',100,m.turn,P&v(m.o2)); add('E','pitcher, double plays',100,m.turn,P); add('E','catcher gone',100,m.gone,C); add('E','catcher, double plays',100,m.turn,C)
for c,t in (('G','own glove'),('T','throw'),('K','words, kinds ours makes')):
    for p,n in MP: R.append(('F','%s, %s'%(t,n),100,v(m['%s%d'%(c,p)]),v(m.end==p)))
assert len(R)==75
out=[]
print('row | level | out of | out of with bases full (all outs) | share | out of, full under two out | share | counted | counted with bases full under two out | share of counted')
for g,n,k,x,q in R:
    N=q.sum(); lv=k*x.sum()/N; nf=(q&full).sum(); nf2=(q&f2).sum(); cx=x.sum(); cf2=(x&f2).sum()
    print('%s %-36s | %7.2f | %6d | %5d | %5.2f%% | %5d | %5.2f%% | %5d | %4d | %5.2f%%'%(g,n,lv,N,nf,100*nf/N,nf2,100*nf2/N,cx,cf2,100*cf2/max(1,cx)))
    out.append(dict(g=g,n=n,level=round(float(lv),3),outof=int(N),full=int(nf),full2=int(nf2),counted=int(cx),counted_full2=int(cf2)))
json.dump(out,open('share75.json','w'))
for G in 'ABCDEF':
    r=[o for o in out if o['g']==G]; print('group %s: %d rows; rows with any bases-full play in what they count: %d; largest share under two out %.2f%%'%(G,len(r),sum(o['full']>0 for o in r),max(100*o['full2']/o['outof'] for o in r)))
# what the bases-full plays look like for the four and the pitcher (under two out): where the first play went, as this frame has it (went = a play to second)
for p,n in MP:
    q=f2&v(m.end==p); 
    if q.sum(): print('bases full under two out, had by %s: %d plays; a play to second (went) %.1f of 100; errors charged: own glove %d, throw %d, words %d'%(n,q.sum(),100*v(m.went)[q].mean(),(v(m['G%d'%p])&q).sum(),(v(m['T%d'%p])&q).sum(),(v(m['K%d'%p])&q).sum()))
