# 7b2t: what the misfit hangs on. Written AFTER fit1.txt was seen; 2024 and 2025 only; none of these is the told form.   python3 -I -W ignore sens.py > out/sens.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]; os.environ['OMP_NUM_THREADS']='1'
import bench; from fitlib import *
V=[('as told, the cut mended',{},50),('the first cut rule (empty)',dict(cutlead=False),50),('cut 40 ft short',{},40),('cut 60 ft short',{},60),('luck .34 on the throw behind',dict(lk3=.34),50),('how cleanly he had it not weighed',dict(nowt=True),50),('on hits C over the game\'s ask by outs',dict(hask=True),50),('gives him up when the play behind is closer by X',dict(cmp=True),50),('the last, with luck and asks by outs',dict(cmp=True,lk3=.34,hask=True),50)]
def job(a):
    v,w,i=a; n,o,at=V[v]; bench.OPT.update(dict(lk3=0.,cmp=False,nowt=False,hask=False,cutlead=True)); bench.OPT.update(o); s=Data((2024,2025),at=at); fl=(s.side==0)*1.; u=(None,fl,1-fl)[w]; q,d=score(s,ST_[i],use=u); G,O=s.pred(q); return v,w,q,d,G,O,s.g,s.o,s.n
if __name__=='__main__':
    with Pool(4) as p: R=p.map(job,[(v,w,i) for w in (1,2,0) for v in range(len(V)) for i in (0,1)],1)
    pd.to_pickle(R,D_+'sens.pkl')
    for w,t in ((1,'FLIES ALONE (deviance on 25)'),(2,'SINGLES ALONE (on 7)'),(0,'ONE SET (on 37)')):
        print(t)
        for v in range(len(V)):
            r=min((r for r in R if r[0]==v and r[1]==w),key=lambda r:r[3]); G,O,g,o,n=r[4:]; f=lambda x,k:100*x[k].sum()/n[k].sum(); print('  %-50s %4.0f | '%(V[v][0],r[3])+' '.join('%s %.2f'%x for x in zip(NM_,r[2]))+(' | goes: left short %.0f (%.0f) mid %.0f (%.0f), right short %.0f (%.0f), center mid %.0f (%.0f); outs from second %.1f (%d), first %.1f (%d)'%(*[y for i in (0,1,6,4) for y in (f(G,[i]),f(g,[i]))],O[:9].sum(),o[:9].sum(),O[9:15].sum(),o[9:15].sum()) if w!=2 else '')+(' | singles under two %.0f (%.0f), two out %.0f (%.0f); outs %.0f (%d), %.0f (%d)'%(f(G,slice(15,18)),f(g,slice(15,18)),f(G,slice(18,21)),f(g,slice(18,21)),O[15:18].sum(),o[15:18].sum(),O[18:].sum(),o[18:].sum()) if w!=1 else ''))
