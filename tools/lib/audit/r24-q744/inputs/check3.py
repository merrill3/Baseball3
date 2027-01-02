import sys,os,json,copy
SP='/tmp/claude-0/s/436410762147/scratchpad/v744/inputs'
sys.path.insert(0,SP); sys.path.insert(0,SP+'/code/r24-07b2y3d'); sys.path.insert(0,SP+'/code/r24-07b2y3a')
from lib729 import *
import shares744 as Z
F=mlb(); M=Z.kinds(F); W=json.load(open('/home/user/Baseball3/tools/lib/audit/r24-07b2y3d/arms/y6.json'))['ERR.bases']
def dist(w,occ,outs,r2alt=None):
    out=[]
    for bat in (1,2,3,4):
        pb=w['bat'][bat-1]
        if pb==0: continue
        st=[(pb,bat,(None,None,None),True)]
        for i in range(3):
            nx=[]
            for p,beh,e,forced in st:
                if not (occ>>i)&1: nx.append((p,beh,e,False)); continue
                ww=w['run'][i][1 if bat>1 else 0]; row=ww[(2 if forced else 0)+(1 if outs==2 else 0)] if isinstance(ww[0],list) else ww
                if i==1 and r2alt is not None and (occ&1) and bat==1: row=r2alt
                for t,pt in enumerate(row):
                    if pt==0: continue
                    to=min(4,max(i+1+t,beh+1 if beh<4 else 4)); ee=list(e); ee[i]=to; nx.append((p*pt,to,tuple(ee),forced))
            st=nx
        out+=[(p,bat,e) for p,beh,e,fo in st]
    return out
T=[0,0.,0.,0.]
print('man on second with a man on first behind: home of 100 | n | MLB | the row | the row if the word were "given the man behind took one base" (MLB count)')
for k in ('fumble','wild','catch','dropOut','dropIn'):
    d=M[(M.K==k)&((M.occ.astype(int)&3)==3)]; s=d[d.bt.eq(1)&d.r1.eq(2)]; alt=[float(((s.r2-2)==i).mean()) for i in (0,1,2)] if len(s) else None
    a=b=c=0.
    for occ,outs,r2 in zip(d.occ.astype(int),d.o.astype(int),d.r2):
        a+=sum(p for p,bb,e in dist(W[k],occ,outs) if e[1]==4); c+=sum(p for p,bb,e in dist(W[k],occ,outs,alt) if e[1]==4); b+=r2==4
    T[0]+=len(d); T[1]+=b; T[2]+=a; T[3]+=c
    print('  %-8s n %3d  MLB %5.1f (%d)  row %5.1f (%.1f)  conditional word %5.1f  [that word counted on %d plays: %s]'%(k,len(d),100*b/len(d),b,100*a/len(d),a,100*c/len(d),len(s),[round(x,3) for x in alt]))
n,b,a,c=T; se=np.sqrt(b/n*(1-b/n)/n); print('  all five n %d  MLB %.1f (%d)  row %.1f (%.1f)  conditional %.1f ; the row over MLB %+.1f points = %+.1f count errors; %.1f runners home too many a season'%(n,100*b/n,b,100*a/n,a,100*c/n,100*(a-b)/n,(a-b)/n/se,(a-b)/3))
