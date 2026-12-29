# 7b2u: whose outs: how far runners, pitchers and clubs differ in outs of 100 tries of second beyond speed, over what chance gives; both sides the same way.   python3 -I -W ignore outs.py > out/outs.txt
import io,numpy as np,pandas as pd
src=open(__file__.replace('outs.py','runner.py')).read().split('B={}')[0]; exec(src)
for n,D in (('MLB',M),('ours',O)):
    T=D['T']; T=T[(T.base==1)&T.code.isin(['SB','CS','POCS'])&T.v.notna()&~((T.b==3)&(T.s==2))].copy(); T['tr']=T.out; T['e']=np.clip(np.polyval(np.polyfit(T.v,T.out,2),T.v),.02,.9)
    for k in ('who','p','club')+(('opp',) if n=='MLB' else ()):
        g=mom(T,[k,'y'],'e'); s=[max(var(mom(T[T.y==y],[k],'e')),0)**.5*100*T.out.mean() for y in sorted(T.y.unique())]; print('%-4s %-5s sd of outs of 100 tries beyond speed and chance: %.1f by season %s (error %.1f); all %.1f of 100 [%d]'%(n,k,100*T.out.mean()*max(var(g),0)**.5,' '.join('%.1f'%x for x in s),np.std(s,ddof=1)/len(s)**.5,100*T.out.mean(),len(T)))
