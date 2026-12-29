# 7b2g9 part 7: what each form of the bat can't reach at any place, by where the balls come; and the controls (made-up balls of one form read by another; the tracker's errors doubled).   python -I -W ignore left9.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *; from model9 import *
W=lambda k,q:({**{a:b for a,b in k.items() if a!='words'},**({'lead':words(k['words'],q)} if 'words' in k else {}),**({'flat':np.full(len(q),float(k['flat']))} if k.get('flat') else {})})
def cant(a): q,la,k=a; return la>solve9(q,la,**W(k,q))[2]+5
def world(a): q,k,m,sd=a; w=q.copy(); la=replay((q,k,sd,0))[0]; r=np.random.default_rng(sd+1); n=len(q); w['la']=la; w['aa']+=r.normal(0,3.6*m,n); w['ad']+=r.normal(0,3.8*m,n); w['front']+=r.normal(0,3.1*m,n); w['ceil']=ceil_(w.aa.values,w.h.values); return w
if __name__=='__main__':
    S=take(); P0=LJ; F=[('square to its travel',{}),('led a, in the plane',dict(words=P0['plane|a, no middle']+[0,0]))]+leds()+[('led a b c, in the plane, 3 flatter',dict(words=P0['plane|a b c, no middle'],flat=3.)),('led a b c, round the vertical, 3 flatter',dict(words=P0['up|a b c, no middle'],how='up',flat=3.)),('square, 5 flatter',dict(flat=5.))]; print('words of the lead:',{n:[round(x,2) for x in k['words']] for n,k in F if 'words' in k})
    with Pool(4) as P:
        R=P.map(cant,[(q,q.la.values,k) for n,k in F for q in S],chunksize=1); Z=pd.concat(S,ignore_index=True)
        print('### MLB\'s balls more than 5 past the highest the form gives that swing, of 100 touched: by year (error); by pointing to -16 -8 -1 6 14 22; side away to in; front to 17 23 30 38 46; kind; fouls, fair')
        for i,(n,k) in enumerate(F):
            c=np.concatenate(R[3*i:3*i+3])*100.; y=[x.mean()*100 for x in R[3*i:3*i+3]]; g=lambda b:T([c[b==j].mean() for j in np.unique(b)]); print('  %-42s %s (%.2f) | %s | %s | %s | %s | %s'%(n,T(y,'%.2f'),se3(y),g(np.digitize(Z.ad,[-16,-8,-1,6,14,22])),g(np.digitize(Z.ins,[-.7,-.3,.1,.5])),g(np.digitize(Z.front,[17,23,30,38,46])),T([c[Z.kind==j].mean() for j in KN]),g(Z.r.values))); 
            if c.sum()>5e4: 
                j=c>0; K=(Z.ev/(1.2*Z.bat+.2*Z.vbp)); o=(Z.ex>5).values&~j; print('       those balls: speed over (1.2 bat + .2 pitch) %.2f, other balls over by 5 %.2f; climb %.1f ; %.1f; pointing %.1f ; %.1f; tilt %.1f ; %.1f'%(K[j].median(),K[o].median(),*[f(z) for c_ in ('aa','ad','h') for f in (np.median,) for z in (Z[c_][j],Z[c_][o])]))
        print('### controls: made-up balls of one form, the tracker\'s errors on, read by each: out of reach by 5; share over by 0 5 10 the reader\'s replay gives (truth\'s own first)')
        for tn,tk,m in (('square',F[0][1],1),('square, errors doubled',F[0][1],2),('led a b c, in the plane',F[2][1],1),('led a b c, round the vertical',F[3][1],1)):
            w=P.map(world,[(q,tk,m,3) for q in S]); so=lambda x,la:np.mean([[100*(l-q.ceil.values>e).mean() for e in (0,5,10)] for q,l in zip(x,la)],0); print('  truth: %-32s %s'%(tn,T(so(w,[q.la.values for q in w]))))
            for n,k in (F[0],F[2],F[3]): c=P.map(cant,[(q,q.la.values,k) for q in w]); la=[x[0] for x in P.map(replay,[(q,k,7,0) for q in w])]; print('      read by %-30s out of reach %.2f | %s'%(n,100*np.mean(c),T(so(w,la))))
