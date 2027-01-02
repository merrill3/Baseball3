# 7b2f57 (745): the 75 rows, one line each: what MLB's side reads, the words, the reader's line; then old, without "deflected by", and t16f's (722). Counts only.   python3 -I -W ignore rows57.py
import os,sys,re; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2f48')
from lib48 import *; import lib40; H=os.path.dirname(os.path.abspath(__file__))
m=M48(); T=table(m); z=m.copy(); z['end']=m.man; lib40._m=z; h=hisM(); z['k5']=-1; z.loc[h.index[~h.index.duplicated()],'k5']=h.k; z['fd']=z.index.isin(FD(z).index)
st=(z.end==3)&z.turn&(z.men==2); z['gone']=z.went&~st; z['o2']=z.out2&z.gone; z['fl']=z.gone&(z.e=='fielders_choice'); z['fp']=z.fl&(z.cls>0)&z.far; fe=z.e=='field_error'
for p_,_n in MP: z['G%d'%p_]=(z.end==p_)&fe&(z.ch==p_)&~z.thrw.astype(bool); z['T%d'%p_]=(z.end==p_)&fe&(z.ch==p_)&z.thrw.astype(bool)
N=table(z); S=open(H+'/../r24-07b2f48/lib48.py').read().split('\n'); ln=lambda s:next(i+1 for i,l in enumerate(S) if s in l)
q={}
for l in open(H+'/../r24-07b2f50/out/rows50.txt'):
    c=l.split('|')
    if len(c)>=4 and re.match(r'[A-F]  ',l): a=[re.match(r'\s*(-?[\d.]+) \(.*?\) ([\d.]+)\s*([+-][\d.]+)?',x) for x in c[1:4]]; q[c[0][0],c[0][1:].strip()]=(float(a[2][1]),float(a[2][2]),a[2][3])
def cl(g,n):
    if g=='A' and 'degrees' in n: return 'b+c','-',ln("add('A','hits, %d to")
    if g=='A' and 'infield' in n: return 'd','deflected',ln("add('A','infield")
    if g=='A': return 'd','-',ln("add('A','hits, %s mph")
    if g=='B': return 'd','deflected',ln("add('B'")
    w='deflected, lines/flies/pops'
    if 'himself' in n or n.startswith('first:'): w+='; men named'
    if 'past second' in n: w+='; "to 3rd", "scores", "error" (the thing counted)'
    if g=='F': return 'd','deflected; "error by", "throwing" (the thing counted)',ln('for c,t in')
    k={'C':"add('C','gone, '+n",'D':"add('D','double plays, '+n",'E':"add('E','pitcher gone'"}[g]; return 'd',w,ln(k)
O=open(H+'/out/rows57.txt','w'); O.write('a: the mark\'s depth; b: its direction only; c: the tracked point; d: neither. "bunt" leaves every row (lib24.py:12). Line: r24-07b2f48/lib48.py. Then MLB old (error), MLB without "deflected by", t16f (error).\n'); cnt={}; mv=[]
for i,(g,n) in enumerate(zip(T['g'],T['n'])):
    c,w,L=cl(g,n); cnt[c]=cnt.get(c,0)+1; u=q.get((g,n)); k=(N['lv'][i]-T['lv'][i])/T['er'][i]; O.write('%s %-38s | %-3s | %s | :%d | %.2f (%.2f) | %.2f %+.1f | %s\n'%(g,n,c,w,L,T['lv'][i],T['er'][i],N['lv'][i],k,'%.2f (%.2f)'%u[:2] if u else '-'))
    if abs(k)>1 and u:
        f=lambda M,e:(u[0]-M)/np.hypot(u[1],e); a,b=f(T['lv'][i],T['er'][i]),f(N['lv'][i],N['er'][i]); mv.append('%s %s %.2f>%.2f (%+.1f); t16f %.2f: %+.1f>%+.1f %s'%(g,n,T['lv'][i],N['lv'][i],k,u[0],a,b,'nearer' if abs(u[0]-N['lv'][i])<abs(u[0]-T['lv'][i]) else 'farther'))
O.write('\nwithout "deflected by", past one error:\n'+'\n'.join(mv)+'\n'); print(cnt,'t16f rows read',len(q)); print('\n'.join(mv))
