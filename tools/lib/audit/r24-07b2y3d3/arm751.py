# 7b2y3d3 (751): arm y8: each state's own MLB counts of whole endings plus TEN plays of 747's chain (rows747.py's, unchanged), both out states, all eight base states, every kind. The 10 is the architect's (747a), not fitted here. Counts only.
#   python3 -I -W ignore arm751.py > out/arm751.txt     (needs /root/w/m729.pkl; run from a mirror's 747 folder or this one; writes arms/y8.json, y8n.json, y8f.json here)
import sys,os,json; H1=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H1+'/../r24-07b2y3d2')
from rows747 import *
M10=10; A=H1+'/../'
if __name__=='__main__':
    P=plays(); P=P[[fine(o,e) for o,e in zip(P.occ,P.e)]].reset_index(drop=True); T=Tab(P); print('plays',len(P)); W={}; rows=[]
    for k in K5:
        W[k]=[[None]*8,[None]*8]
        for occ in range(8):
            ch,_=T.chain(k,occ); assert abs(sum(ch.values())-1)<1e-9 and all(fine(occ,e) for e in ch)
            for o2 in (0,1):
                c=count(T.J.get((k,occ,o2),[])); n=sum(c.values()); D={e:(c.get(e,0)+M10*ch.get(e,0))/(n+M10) for e in set(c)|set(ch)}; assert all(fine(occ,e) for e in D) and abs(sum(D.values())-1)<1e-9
                L=sorted(([round(p,7)]+[e[0]]+[e[i+1] if occ>>i&1 else None for i in range(3)] for e,p in D.items()),key=lambda r:(-r[0],[x or 0 for x in r[1:]])); L[0][0]=round(L[0][0]+1-sum(r[0] for r in L),7); assert min(r[0] for r in L)>0; W[k][o2][occ]=L
                rows.append((len(L),k,ON[occ],'two out' if o2 else 'under',n,len(c),len(set(ch)-set(c)),sum(p for e,p in D.items() if e not in c),min(r[0] for r in L),sum(r[0] for r in L if r[0]<.001)))
    Y=json.load(open(A+'r24-07b2y3d2/arms/y7.json')); o=Y['ERR.bases']; print('lists 80: endings %d (y7 %d); longest %d (y7 %d); shortest %d'%(sum(r[0] for r in rows),sum(len(l) for k in o for s in o[k] for l in s),max(rows)[0],max(len(l) for k in o for s in o[k] for l in s),min(rows)[0]))
    print('the longest five: '+'; '.join('%s %s %s: %d endings, %d plays of %d kinds of ending, %d from the chain alone with %.3f of the chance, %.4f on endings under .001, smallest %.6f'%(r[1],r[2],r[3],r[0],r[4],r[5],r[6],r[7],r[9],r[8]) for r in sorted(rows,reverse=True)[:5]))
    print('longest by kind: '+', '.join('%s %d'%(k,max(r[0] for r in rows if r[1]==k)) for k in K5)+'; states with no play %d, under 20 plays %d, 30 or more %d; smallest share in any list %.7f'%(sum(r[4]==0 for r in rows),sum(r[4]<20 for r in rows),sum(r[4]>=30 for r in rows),min(r[8] for r in rows)))
    J=A+'r24-07b2pt1/arms/'; X=json.load(open(J+'joined3.json')); N=json.load(open(J+'joined3n.json')); x=[k for k in N if k not in X]; assert len(x)==1
    X['ERR.bases']=W; X['ERR.steal']=Y['ERR.steal']; assert set(X)==set(Y) and all(X[k]==Y[k] for k in X if k!='ERR.bases')
    for n,a in (('y8',X),('y8n',{**X,x[0]:N[x[0]]}),('y8f',{**X,'ERR.bases':{k:v for k,v in W.items() if k!='fumble'}})): json.dump(a,open(H1+'/arms/%s.json'%n,'w'))
