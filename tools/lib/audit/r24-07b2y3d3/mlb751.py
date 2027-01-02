# 7b2y3d3 (751): 747's test on MLB's own plays, y8 beside y7 (rows747.py's cells and error rule): states with 30 plays and the five wholes. Counts only.   python3 -I -W ignore mlb751.py > out/mlb751.txt   (after arm751.py)
import sys,os,json; H1=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H1+'/../r24-07b2y3d2')
from rows747 import *
P=plays(); P=P[[fine(o,e) for o,e in zip(P.occ,P.e)]].reset_index(drop=True); g=lambda f:json.load(open(H1+'/../'+f))['ERR.bases']; W=[g('r24-07b2y3d3/arms/y8.json'),g('r24-07b2y3d2/arms/y7.json')]; A={}
D=lambda w,k,occ,o2:{(r[1],)+tuple(x or 0 for x in r[2:]):r[0] for r in w[k][o2][occ]}
for (k,occ,o2),q in P.groupby(['k','occ','o2']):
    x=[cells(D(w,k,occ,o2),occ) for w in W]; n=len(q); got=count((j,e[j]) for e in q.e for j in range(4) if j==0 or occ>>(j-1)&1)
    for nm in ((k,ON[occ],'two out' if o2 else 'under'),(k,ON[occ],'any outs'),(k,'WHOLE','')):
        a=A.setdefault(nm,{'n':0,'c':{}}); a['n']+=n
        for c in x[0]: v=a['c'].setdefault(c,[0,0,0,0]); v[0]+=n; v[1]+=got.get(c,0); v[2]+=n*x[0][c]; v[3]+=n*x[1][c]
def z(v): m,cnt=v[:2]; p=cnt/m; q=p if 0<cnt<m else (cnt+1)/(m+2); se=(q*(1-q)/m)**.5; return [(y/m-p)/se for y in v[2:]]
nm=lambda c,v,i:'%s>%s %.0f for %.0f (%+.1f)'%('B123'[c[0]],'-123H'[c[1]],100*v[2+i]/v[0],100*v[1]/v[0],z(v)[i])
for t,S in (('states with 30 plays',[k for k in A if k[1]!='WHOLE' and A[k]['n']>=30]),('wholes',[k for k in A if k[1]=='WHOLE'])):
    C=[(k,c,v) for k in S for c,v in A[k]['c'].items()]; print('%s: %d, cells %d'%(t,len(S),len(C)))
    for i,a in enumerate(('y8','y7')):
        Z=[abs(z(v)[i]) for _,_,v in C]; print('  %s: cells past one error %d, past two %d'%(a,sum(x>1+1e-6 for x in Z),sum(x>2 for x in Z)))
        for k,c,v in C:
            if abs(z(v)[i])>1+1e-6: print('      %s n %d: %s'%(' '.join(k),v[0],nm(c,v,i)))
print('worst cell of each whole, y8 | y7')
for k in K5: a=A[k,'WHOLE','']['c']; print('  %-8s n %4d  '%(k,A[k,'WHOLE','']['n'])+' | '.join(nm(c,a[c],i) for i in (0,1) for c in [max(a,key=lambda c:abs(z(a[c])[i]))]))
for k in ('dropOut','dropIn'): v=A[k,'WHOLE','']['c'][2,4]; print('the man on second home after a %s, %d runners: y8 %s | y7 %s'%(k,v[0],nm((2,4),v,0),nm((2,4),v,1)))
v=sum(np.array(a['c'][2,4]) for (k,on,o),a in A.items() if on in('12','123') and o=='any outs'); print('men on first and second, the man on second home, all kinds, n %d: MLB %.1f  y8 %.1f  y7 %.1f'%(v[0],*(100*v[1:]/v[0])))
