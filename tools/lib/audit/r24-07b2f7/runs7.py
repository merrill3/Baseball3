# 7b2f7 (624): MLB's plays run again, ours less MLB's through of 100 at third, short, second (598a's gate 1.1): put right (Kd) and as written (Kw); 2024-25's even games (no fitted row), its odd ones, each year alone, 2026; by feet aside, side, speed and hand.   run.py runs7.py ARM ..
import sys; V_=sys.argv[1:]; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0]); f3=lambda o:s4([x[0] for x in o],'%+.1f')
for w,t in (('Kd','PUT RIGHT'),('Kw','AS WRITTEN')):
    m=rows(w); ev=(m.ab.values//1000%2==0); b=m.own.abs().values; fw=m.own.values
    for a in V_:
        print('%s %s | third, short, second (error)'%(t,a))
        for y,k,n in (((2024,2025),ev,'2024-25 even'),((2026,),True,'2026'),((2024,2025),~ev,'2024-25 odd'),((2024,2025),True,'2024-25 all'),((2024,),ev,'2024 even'),((2025,),ev,'2025 even')):
            k=k&np.ones(len(m),bool); R=lambda q:f3(read(w,a,'d',y,k&q,m)); print('  %-13s %s'%(n,sh(read(w,a,'d',y,k,m=m))))
            if n in ('2024-25 even','2026'): print('     feet aside 0 5 10 15 20 up:',' / '.join(R((b>=l)&(b<h)) for l,h in ((0,5),(5,10),(10,15),(15,20),(20,99))),'\n     backhand past 4 ft',R(fw<-4),'the other',R(fw>4),'| 85 95 102 up:',' / '.join(R(((m.ev>=l)&(m.ev<h)).values) for l,h in ((85,95),(95,102),(102,140))),'| R, L',R((m.R==True).values),'/',R((m.R==False).values))
