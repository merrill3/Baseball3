# 7b2f38 (707), part 0: MLB only. Errors read from the plays' words by pattern; only counts printed or kept (o: /root/w/m38.pkl, flags only).   python3 -I -W ignore part0.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib38 import *
m=mlb38(); A=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number events'.split()) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]); A=A[A.events.notna()].drop_duplicates(['game_pk','at_bat_number'])
print('PROOF MLB balls in play a game %.1f, low ones read %d'%(len(A)/A.game_pk.nunique(),len(m)))
g=lambda d:d[(d.bases%2==1)&(d.outs<2)&d.e.isin(GONE)]
MEN=[('first',[3]),('second',[4]),('third',[5]),('short',[6]),('the four',[3,4,5,6]),('pitcher',[1])]
for st,q in (('first only',[1]),('first and third',[5]),('first and second, or full (any base)',[3,7]),('every state',[1,3,5,7])):
    print('1.',st,': of 100 gone: his throw | his own glove | glove at the bag | other error | none || with an error, n: runner from first past second (first only), home, batter to second | error any, by year')
    for n,p in MEN:
        z=g(m); z=z[z.man.isin(p)&z.bases.isin(q)]; k=z.e=='fielders_choice'; G=len(z); c=[(k&(z.cls==i)).sum() for i in (1,2,3,4,0)]; E=z[k&(z.cls>0)]
        print('  %-9s %5d: '%(n,G)+' | '.join('%.2f (%d)'%(100*x/G,x) for x in c)+(' || %d: %d, %d, %d'%(len(E),E.far.sum(),(E.far&E.home).sum(),(E.far&E.b2).sum()) if q==[1] else ' || %d'%len(E))+' | '+' '.join('%.1f'%(100*((z.y==y)&k&(z.cls>0)).sum()/max(1,(z.y==y).sum())) for y in Y))
print('2. errors charged to him, of 100 balls he had (low balls): event column | + feed to second | + with the out at second made | + on hits | + on other plays | all (one error) | years')
for p in (1,3,4,5,6):
    H=m.end==p; n=H.sum(); K=[(H&m.err).sum()]+[((m.ch==p)&(m.kind==i)).sum() for i in (1,2,3,4)]; T=sum(K)
    print('  %-8s %6d: '%(nm.get(p,'pitcher'),n)+' | '.join('%.2f (%d)'%(100*x/n,x) for x in K)+' | %.2f (%.2f) | '%(100*T/n,100*np.sqrt(T)/n)+' '.join('%.2f'%(100*((H&m.err)|((m.ch==p)&(m.kind>0)))[m.y==y].sum()/(H&(m.y==y)).sum()) for y in Y))
i=m.ch.between(1,6); print('errors a season the event column misses, low balls, by men 1 to 6: '+'; '.join('%s %.0f'%(t,(i&(m.kind==k)).sum()/3) for k,t in ((1,'feed to second'),(2,'out at second made'),(3,'on hits'),(4,'other')))+'; by others (catcher in, outfield out of it) %.0f; the event column has %.0f'%(((m.kind>0)&~i).sum()/3,(m.err&m.end.between(1,6)).sum()/3))
z=m[(m.bases==1)&(m.outs<2)&m.e.isin(['force_out','grounded_into_double_play','double_play'])&m.out2]; k=z.cls>0
print('3. out at second made, first only, %d: with an error %.2f of 100 (%d); by 2B or SS %d, first baseman %d, others %d; of force outs (a relay may not have been thrown) %.2f'%(len(z),100*k.mean(),k.sum(),(k&z.ch.isin([4,6])).sum(),(k&(z.ch==3)).sum(),(k&~z.ch.isin([3,4,6])).sum(),100*k[~z.turn].mean()))
