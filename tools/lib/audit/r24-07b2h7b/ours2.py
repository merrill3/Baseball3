# part 2: the same fits on our flown feet and seconds, six deals; then 732's gates, the hook, the pulled row.   python -W ignore ours2.py
from lib7b import *
P1,W=pd.read_pickle(TMP+'/p1.pkl'); wm=lambda q,h:np.mean([w.g[q&(w.hr==h).values].mean() for w in W]); assert len(P1)==len(D)
YS=(('24+26',lambda d:(d.y!=2025).values),('2025',lambda d:(d.y==2025).values)); F=lambda m,s,k:' '.join('%+.*f (%.*f)'%(k,u,k,w) for u,w in zip(m,s)); HK=(D.ev0.between(95,105)&D.la0.between(25,35)).values; out={}
for nm,q in [(n,z) for n,z in FL.items() if len(sys.argv)<2 or n.split()[0] in sys.argv[1:]]:
    u=[fb(draws(D,2000+i),D,**q) for i in range(6)]; v=[fb(draws(S,2000+i),S,**q) for i in range(6)]; a,b=sum(u)/6,sum(v)/6; print('\n#### '+nm,'| lost balls',int(a.r.isna().sum()),int(b.r.isna().sum()),'| off target, 999th',round(float(abs(u[0].dir-D.p).quantile(.999)),2))
    for t,d,Y,k in (('feet',D,np.column_stack([x.r for x in u]),2),('seconds at like distance',S,np.column_stack([x.t-SL*x.r for x in v]),3)):
        for la,hi in ((30,46),(20,30)):
            z=(ok(d,la,hi)&np.isfinite(Y).all(1)).values; x=d[z]; print('# %s, launch %d to %d, %d balls: six sides | opposite less middle | pull less middle (spread over six deals)'%(t,la,hi-1,len(x)))
            for var in VN:
                for how in ('plain','place','within'):
                    if how=='within' and not(t=='feet' and la==30): continue
                    r=six(x,Y[z],var,how)[0]; m,s=r.mean(1),r.std(1,ddof=1); print('%-15s %-6s'%(VN[var],how),F(m[:6],s[:6],k),'|',F(m[6:7],s[6:7],k),'|',F(m[7:],s[7:],k),flush=True)
    for y,h in YS:
        A,B=h(D),h(S); f,z,w,g=feet(a,A),secs(b,B),five(a,A),hang(b,B); n=lambda x,g:int(np.nansum(abs(x)>g)); print('gates %-5s out: feet %d of 9, secs %d of 9, sides %d of 5, hang %d of 5 | feet'%(y,n(f,3.045),n(z,.0505),n(w,1.55),n(g,.0505)),T(f,'%+4.1f'),'| secs',T(z,'%+5.2f'),'| sides',T(w,'%+4.1f'),'| hang',T(g,'%+5.2f'))
    e=(a.r-D.dist).clip(-90,90); L=((D.la0>=30)&(D.la0<50)).values; hot=(D.ev0>=95).values; print('mean feet by six sides, launch 30 to 49, 95 up, all years:',T([e[L&hot&(D.d==j)].mean() for j in range(6)],'%+5.1f'),'| 88 up:',T([e[L&(D.ev0>=88)&(D.d==j)].mean() for j in range(6)],'%+5.1f'))
    p=(L&hot&(D.d==5)).values if hasattr(L&hot&(D.d==5),'values') else L&hot&(D.d==5); hr=(D.hr==1).values; print('pulled row less the made world (today\'s): homers %+.1f (raw %+.1f, %d), stayed in %+.1f (raw %+.1f, %d)'%(e[p&hr].mean()-wm(p,1),e[p&hr].mean(),(p&hr).sum(),e[p&~hr].mean()-wm(p,0),e[p&~hr].mean(),(p&~hr).sum()))
    hk=pd.concat([pd.Series(x.r.values*np.sin(np.radians(D.p.values-x.s0.values)),index=D.index) for x in u],axis=1).mean(axis=1); print('hook, ft:',' | '.join('%d/%d %+.0f'%(i,j,hk[HK&(D.p>=i)&(D.p<j)].mean()) for i,j in ((-45,-35),(-5,5),(35,45.1))),flush=True)
    st=S.p-b.s0
