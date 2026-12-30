# 7b2u15: 676's reader for this folder's arms, then the added rows: by the pitcher's hand on ordinary tries, the ordinary jump at release, tries by plate appearance and by kind, how a chance is counted.   python3 -W ignore new680.py ARM[,ARM] SEED ..
import sys; from lib680 import *; import runpy; ARMS=sys.argv[1].split(','); S=[int(x) for x in sys.argv[2:]]
if not os.environ.get('SHORT'): sys.argv=['new676.py',','.join(ARMS)]+[str(s) for s in S]; runpy.run_path(H8+'/../r24-07b2u13/new676.py',run_name='__main__')
MT=lists(); O={a:oursT(a,S) for a in ARMS}; pid=lambda k:pd.factorize(k.p.astype(str)+'/'+k.y.astype(str))[0]; hr=lambda k:hrows(k.T2,k.d,k.left,pid(k),np.ones(len(k)))
def hand(k): q=k[k.left.notna()]; y=[hr(z) for _,z in q.groupby('y')]; a=hr(q); return a,{x:np.std([z[x] for z in y],ddof=1)/len(y)**.5 for x in a}
print("\nBY THE PITCHER'S HAND, ordinary tries (under 6 ft past MLB's mean at release); errors by years or seasons"); MLBcs={0:(23.0,.5),1:(18.8,.9)}
for a,k in dict(MLB=MT,**O).items():
    r,e=hand(k); o=k[k.T2-OM['mean']<6]; c=[(100*z.mean(),100*(z.mean()*(1-z.mean())/len(z))**.5) for h in (0,1) for z in [o.out[o.left==h]]]
    print('  %-4s feet to go right %.2f, left %.2f, left less right %+.2f (%.2f) | at release left less right %+.2f (%.2f) | caught right %.1f (%.1f), left %.1f (%.1f), less %+.1f (%.1f)'%(a,r['dR'],r['dL'],r['dhand'],e['dhand'],r['relhand'],e['relhand'],*c[0],*c[1],c[1][0]-c[0][0],np.hypot(c[0][1],c[1][1])))
    print('       ordinary at release: sd %.2f (%.2f); 5 10 25 50 75 90 95 from their mean %s; mean %.2f; pitchers lasting %.2f'%(r['relsd'],e['relsd'],' '.join('%+.1f'%r['rel %d'%q] for q in PQ),o.T2.mean(),r['holdT2']))
L6=sys.modules['lib662'] if 'lib662' in sys.modules else __import__('lib662'); MC=L6.mlbcells(); print('TRIES BY PLATE APPEARANCE, of 100 (read only)')
for a in ARMS:
    o=L6.ours(DD,a,S); c=L6.cells(o); T=o['Tall']; n=lambda q:q.sum()/len(S); P=o['P']; b1=T.base==1
    print('  %-4s '%a+' | '.join('%s MLB %.2f, ours %.2f'%(b,MC[b,'all'][0],c[b,'all'][0]) for b in ('second','third'))+' | tries a season: second with first alone %.0f, with first and third %.0f, other %.0f; third %.0f; home %.0f'%(n(b1&(T.occ==1)),n(b1&(T.occ==5)),n(b1&~T.occ.isin([1,5])),n(T.base==2),n(T.base==3)))
    print('       chances a season (a pitch thrown with first alone occupied, as Savant): ours %.0f, MLB %.0f; with first and third too, ours %.0f'%(n(P.occ==1),sum(OM['w'])/3,n(P.occ.isin([1,5]))))
