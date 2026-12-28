# 7b2g1 part 1.3: does a ball met off its middle come from a bat farther off its usual place? By how far off middle (launch less climb): share, middle and spread of the place in front (kind and hitter-side taken out), the direction's and climb's rest given the place.   python3 -W ignore stretch.py Q.json
from sim46 import *
m=real(); d=prep(ours('r2','104 105')); x=replay(d,json.load(open(sys.argv[1]))); x=x[x.fair]; E=[-91,-60,-45,-30,-20,-10,0,10,20,30,40,50,91]
for n,e in (('MLB',m),('told',x)):
    for R in (True,False):
        e_=S(e,R).copy(); 
        for c in ('front','ad','aa'): e_['d'+c]=e_[c]-e_.groupby(['k','same'])[c].transform('mean')
        A=np.polyfit(e_.dfront,e_.dad,1); K=np.polyfit(e_.dfront,e_.daa,1); e_['ra']=e_.dad-np.polyval(A,e_.dfront); e_['rk']=e_.daa-np.polyval(K,e_.dfront); g=e_.groupby(np.digitize(e_.la-e_.aa,E)); iq=lambda s:(s.quantile(.9)-s.quantile(.1))/2.563
        print('%-5s %s share %s\n   front mean %s\n   front sd   %s | 10-90 %s\n   dir rest   %s mean %s\n   climb rest %s mean %s\n   slope dir on front %s, climb on front %s'%(n,'RL'[not R],T(100*g.size()/len(e_),'%5.1f'),T(g.dfront.mean(),'%5.1f'),T(g.dfront.std(),'%5.1f'),T(g.dfront.apply(iq),'%5.1f'),T(g.ra.std(),'%5.1f'),T(g.ra.mean(),'%5.1f'),T(g.rk.std(),'%5.1f'),T(g.rk.mean(),'%5.1f'),T([np.polyfit(v.dfront,v.dad,1)[0] for _,v in g],'%5.2f'),T([np.polyfit(v.dfront,v.daa,1)[0] for _,v in g],'%5.2f')))
