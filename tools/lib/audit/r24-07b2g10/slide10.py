# 7b2g10 part 4: the share of the pitch's speed kept along the bat: .60, .714, and rising once the ball slides; fast four-seamers against slow pitches with the pitch's own descent held; over the ceiling.   python -I -W ignore slide10.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib10 import *; from speed9 import pair,cells,wq; from model9 import replay,form,show,say,take,HD; from multiprocessing import Pool
KS=[('.714 throughout',{}),('.60 throughout',dict(bk=.60)),('.60, rising to .90 at 48 degrees, .95',dict(bk='rise')),('.714, rising the same',dict(bk='rise714')),('nothing kept',dict(bk=0.))]
if __name__=='__main__':
    D=swings(); D=D[D.la.notna()&D.ev.notna()&(D.haa.abs()<12)]; fast=(D.kind=='1 four')&(D.v>=95); slow=D.kind.isin(KN[3:])&D.v.between(78,83); D=D[fast|slow].reset_index(drop=True); fast=(D.kind=='1 four').values; slow=~fast; print('fast %d slow %d; the pitch\'s descent, 10 50 90: fast %s, slow %s'%(fast.sum(),slow.sum(),*(T(D.down[s].quantile([.1,.5,.9])) for s in (fast,slow)))); S=take()
    with Pool(4) as P:
        parts=np.array_split(np.random.default_rng(1).permutation(len(D)),12); M=[('MLB',D.la.values)]
        for n,kw in KS+[('.714, every pitch falling 6 degrees',dict(down=6.)),('.60 rising, every pitch falling 6',dict(down=6.,bk='rise'))]:
            f=lambda p:{**kw,**({'down':np.full(len(p),kw['down'])} if 'down' in kw else {})}; R=P.map(replay,[(D.iloc[p].reset_index(drop=True),f(p),5,1) for p in parts]); la=np.zeros(len(D)); 
            for p,r in zip(parts,R): la[p]=r[0]
            M.append((n,la))
        k=np.unique(cells(D),return_inverse=True)[1]; c2=np.zeros(len(D),int)
        for c,b in (('z',[2.1,2.7]),('ins',[-.3,.3]),('front',[24,31,38]),('ad',[-6,4,14]),('aa',[5,13]),('h',[29,35])): c2=c2*(len(b)+1)+np.digitize(D[c],b)
        near=D.down.between(5.,7.5).values; c2=np.unique(c2*5+np.digitize(D.down,[5.5,6,6.5,7]),return_inverse=True)[1]
        print('### fast less slow at one swing shape: 99th of launch less the ceiling, by year | over by 5 | the same with the pitch\'s descent held too (5 to 7.5, half degrees; wider swing cells): 99th by year, balls')
        for n,la in M:
            ex=la-D.ceil.values; o=[]; o2=[]
            for y in Y: j=(D.yr==y).values; a=pair(D,k,ex,la,fast&j,slow&j)[0]; b,na,nb=pair(D,c2,ex,la,fast&j&near,slow&j&near); o.append((a[0,7]-a[1,7],a[0,1]-a[1,1])); o2.append((b[0,7]-b[1,7],b[0,1]-b[1,1],na,nb))
            o,o2=np.array(o),np.array(o2); print('  %-40s %s (%.1f) | %s (%.2f) | held: %s (%.1f), over by 5 %s; fast %d slow %d'%(n,T(o[:,0],'%+.1f'),se3(o[:,0]),T(o[:,1],'%+.2f'),se3(o[:,1]),T(o2[:,0],'%+.1f'),se3(o2[:,0]),T(o2[:,1],'%+.2f'),o2[:,2].sum(),o2[:,3].sum()))
        print('### over the ceiling with MLB\'s swings in, a middle of 13:',HD); show('MLB',[say(q.la.values,q.ceil.values,q,(q.r==2).values) for q in S]); R=P.map(form,[(q,kw,13.,0,9) for n,kw in KS for q in S],chunksize=1)
        for i,(n,kw) in enumerate(KS): a=R[3*i:3*i+3]; show(n,[x[0] for x in a]); print('      out of reach by .5 5 10: %s; by 5, by year %s, fouls %.2f fair %.2f'%(T(np.mean([x[1] for x in a],0),'%.2f'),T([x[1][1] for x in a],'%.2f'),*np.mean([x[2] for x in a],0)))
