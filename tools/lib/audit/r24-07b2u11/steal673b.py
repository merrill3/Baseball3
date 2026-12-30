# 7b2u11, added after rows were seen: the right model against MLB with delayed steals left out, on the row and between tries of one catcher-season; what error in Savant's feet would explain the rest.   python3 -W ignore steal673b.py > out/nodelay673.txt
from mlb673 import *
k=used(mlbtries()); O=ourtries(); 
for nm,K in (('every try',k),('no delayed steals',onto(k[k.is_sba_delayed==0]))):
    pc=means(K,['pop'],1)['pop']; pc=np.where(pc>0,pc,np.nan)[K.g]; pc=np.where(np.isnan(pc),np.nanmean(pc),pc); real=row(K); wi=within(K); o=K.out.mean(); vc,sc=curve(K.d.values,K.sp.values); dd=(K.d-K.groupby('g').d.transform('mean')).std(); od=(O.d-O.groupby('g').d.transform('mean')).std(); print('%s (%d): row %.2f (%.2f), tenth %.2f (%.2f), between tries %.2f (%.2f); sd of a try\'s distance %.2f (ours %.2f)'%(nm,len(K),*real,*wi,dd,od))
    for sn,s in (("Savant's seconds",K.s.values),("the curve's",sc)):
        for ten in (real[2],real[2]-real[3],real[2]+real[3]):
            def P(A): u=pc-s; L=brentq(lambda l:ndtr(-(u+l)/A).mean()-o,-3,3); return ndtr(-(u+L)/A)
            try: A=brentq(lambda A:row(K.assign(q=P(A)),'q')[2]-ten,.09,.7)
            except ValueError: continue
            r=row(K.assign(q=P(A)),'q'); w=within(K.assign(q=P(A)),'q')[0]; print('   %-17s tenth %.1f: width %.3f, a foot %.2f, between tries %.2f; MLB between tries %+.2f%s'%(sn,ten,A,r[0],w,wi[0]-w,'; an error in the feet of %.2f ft (sd) would do it'%(dd*(1-wi[0]/w)**.5) if wi[0]<w else ''))
print('caught of 100 by feet from the side\'s mean: '); 
for nm,K in (('MLB, no delayed',k[k.is_sba_delayed==0]),('ours',O)):
    x=K.d-K.d.mean(); print('  %-16s'%nm+' | '.join('%+d %.1f (%d)'%(c,100*K.out[(x>=c-1)&(x<c+1)].mean(),((x>=c-1)&(x<c+1)).sum()) for c in range(-8,9,2)))
