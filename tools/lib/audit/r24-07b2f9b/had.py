# 7b2f9 (651): scatter of starts read one way on both sides: over the balls a man had or was charged with, his side's and state's mean out, on squares.   python3 -I -W ignore had.py ARM ..
import sys; V=sys.argv[1:]; sys.path.insert(0,'.'); sys.argv=['x','RULE=fit']; import seas7; from seas7 import *
M=their(); M['csx'],M['csy']=M.stx,M.sty
def sc(z): t,q=dg(z.csx,z.csy),np.hypot(z.csx,z.csy); k=[z.pos,z.L,state(z.bases)]; m=t.groupby(k).transform('mean'); a=(q*np.radians(t-m)); r=q-q.groupby(k).transform('mean'); return ' '.join('%s %.1f %.1f;'%(PO[p],max(0,a[z.pos==p].var()-18.75)**.5,max(0,r[z.pos==p].var()-18.75)**.5) for p in (5,6,4,3))
print('across, deep, ft (squares out): MLB ',sc(M))
for a in V: print('  %-6s'%a,sc(our(a,seed=1)))
