# 7b2g2b 2b: why far-out balls keep less: MLB against today's (g8), by place met: bat's direction, swing's speed, how far off center (launch less climb), kept when met near center.   PLACE=1 python3 -W ignore far.py
import sys,os; HB_=os.path.dirname(os.path.abspath(__file__)); s_=open(HB_+'/fit2.py').read().split("if __name__=='__main__'")[0].replace('ARG_=list(sys.argv); ',''); exec(compile(s_,HB_+'/fit2.py','exec'))
p=json.load(open(HB_+'/../r24-07b2g2a/out/fit-place.json')); x=fair(bench(p,'r')); m=fair(d); FB=[8,23,28,33,38,43,48,60]
for n,y in (('MLB',m),('d1',x)):
    o=y.la-y.aa; print(n,'share',T([100*y.front.between(a,b).mean() for a,b in zip(FB,FB[1:])],'%.1f'))
    for l,v in (('direction',y.ad),('bat',y.bat_speed if n=='MLB' else y.bat),('climb',y.aa),('off center 10',None),('off center 50',None),('off center 90',None)):
        q=dict(zip(('off center 10','off center 50','off center 90'),(.1,.5,.9))).get(l,.5); v=o if v is None else v; print('  %-14s'%l,T([v[y.front.between(a,b)].quantile(q) for a,b in zip(FB,FB[1:])],'%.1f'))
    for lo,hi in ((-60,-15),(-15,-5),(-5,5),(5,15),(15,30),(30,70)): print('   kept, off center %d to %d'%(lo,hi),T([y.kp[y.front.between(a,b)&o.between(lo,hi)].median() if (y.front.between(a,b)&o.between(lo,hi)).sum()>60 else np.nan for a,b in zip(FB,FB[1:])],'%.3f'),'share',T([100*o[y.front.between(a,b)].between(lo,hi).mean() for a,b in zip(FB,FB[1:])],'%.0f'))
    DB=[-50,-25,-15,-5,5,15,25,35,60]; c=o.between(-5,15); print('   by direction',DB,'near center:',T([y.kp[y.ad.between(a,b)&c].median() for a,b in zip(DB,DB[1:])],'%.3f'),'90th',T([y.kp[y.ad.between(a,b)&c].quantile(.9) for a,b in zip(DB,DB[1:])],'%.3f')); 
    for a,b in ((28,33),(33,38),(38,43),(43,60)): print('   met %d to %d, by direction, near center 90th'%(a,b),T([y.kp[y.front.between(a,b)&y.ad.between(s,t)&c].quantile(.9) if (y.front.between(a,b)&y.ad.between(s,t)&c).sum()>60 else np.nan for s,t in zip(DB,DB[1:])],'%.3f'))
