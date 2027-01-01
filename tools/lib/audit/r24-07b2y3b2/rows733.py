# 7b2y3b2 (733), the read 730 owed: the ground ball's 75 rows and the steal's 30, y2 against joined, beside the null pair (joined against joinedn). joined's and joinedn's levels and errors are 727's own table
#   (../r24-07b2pt2/out/gb-rows.txt and st-rows.txt, two decimals: joined plays the same, 6f906e00); y2's are read here by the same readers.    D=/root/w/r727 python3 -W ignore rows733.py gb|st >> out/rows733.txt    (after play727.sh gb y2 and st y2; writes nothing else in the repository)
import os,sys,re; K=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2pt2'); sys.dont_write_bytecode=True; from lib727 import *; sys.argv=['x']
def main():
    L=open(H+'/../r24-07b2pt2/out/%s-rows.txt'%K).read().split('\n'); i=next(j for j,l in enumerate(L) if l.startswith('row | ')); arms=L[i].split(' | ')[2:]; R=[l.rsplit(' | ',len(arms)+1) for l in L[i+1:] if l.strip()]
    num=lambda s:[float(x) for x in re.match(r'\s*(\S+) \((\S+)\)',s).groups()]; old={a:np.array([num(r[2+j]) for r in R]) for j,a in enumerate(arms)}; m=np.array([num(r[1]) for r in R]); names=[r[0].strip() for r in R]
    if K=='gb':
        proof('/root/w/s31',['y2']); sys.path.insert(0,M7+'r24-07b2f50'); import lib50
        M=lib50.T50('MLB'); t=lib50.T50('y2'); assert ['%s %s'%k for k in zip(M['g'],M['n'])]==names; print('  MLB read again against 727\'s table, largest gap %.3f'%abs(M['lv']-m[:,0]).max()); new=np.array([t['lv'],t['er']]).T
    else:
        os.environ['D']='/root/w/r727'; proof('/root/w/r727',['y2']); sys.path.insert(0,M7+'r24-07b2u18'); import lib686
        N=list(json.load(open(M7+'r24-07b2u18/rule684.json'))['rows']); assert [k.strip() for k in N]==names; x=lib686.rows30('y2',list(S4)); new=np.array([x[k][:2] for k in N],float)
    j,n=old['joined'],old['joinedn']; 
    for t,(a,b) in (('y2 against joined',(new,j)),('the null pair, joined against joinedn',(j,n)),('y2 against joinedn',(new,n))):
        s=np.hypot(a[:,1],b[:,1]); z=(a[:,0]-b[:,0])/np.where(s>0,s,1); w=np.where(abs(z)>2)[0]; print('  %s: %d of %d rows past two errors, %d past three; root mean square %.2f'%(t,len(w),len(z),(abs(z)>3).sum(),(z*z).mean()**.5))
        if t.startswith('y2 against joined') and len(t)==17:
            for q in w: print('     %-44s MLB %.2f | joined %.2f | joinedn %.2f | y2 %.2f | %+.1f errors, %s'%(names[q],m[q,0],j[q,0],n[q,0],new[q,0],z[q],'toward' if abs(new[q,0]-m[q,0])<abs(j[q,0]-m[q,0]) else 'away'))
if __name__=='__main__': print('the ground ball\'s 75 rows' if K=='gb' else 'the steal\'s 30 rows'); main()
