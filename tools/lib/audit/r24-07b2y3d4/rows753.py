# 7b2y3d4 (753): gate (d): 751's rows751.py (747's rows747b.py; 737's and 689's readers) as it stands; added at the end only: the rows of "against joinedn" printed too, and the rows past three named.   SEEDS=".." X=y8 D=/root/w/r727 python3 -W ignore rows753.py gb|st   (after reads753.py, prep.py, oaaprep.py, join.py; one at a time)
import os,builtins; g=os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2y3d2/rows747b.py'; real=builtins.compile
def mine(s,f,*a,**k):
    if str(f).endswith('rows736.py'):   # the text as 747b and 741 leave it
        e="count('%s against joinedn'%Y,X[Y],X['joined3n'],names,m,0)\n"; assert s.count(e)==1
        s=s.replace(e,e.replace(',0)\n',',1)\n')+"""    def zz(u,v): h=np.hypot(u[:,1],v[:,1]); return (u[:,0]-v[:,0])/np.where(h>0,h,1)
    p,q,w=zz(X[Y],X['joined3']),zz(X[Y],X['joined3n']),zz(X['joined3'],X['joined3n']); nm=lambda c:[names[i] for i in np.where(c)[0]]
    print('  GATE (d) here: past two against joined3 %d, against joined3n %d, the null pair %d; past three against joined3 %s, joined3n %s, both %s; largest %.2f, %.2f, null %.2f'%((abs(p)>2).sum(),(abs(q)>2).sum(),(abs(w)>2).sum(),nm(abs(p)>3),nm(abs(q)>3),nm((abs(p)>3)&(abs(q)>3)),abs(p).max(),abs(q).max(),abs(w).max()))
""")
    return real(s,f,*a,**k)
builtins.compile=mine; __file__=g; exec(real(open(g).read(),g,'exec'))
