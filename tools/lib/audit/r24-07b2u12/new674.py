# 7b2u12 part 3: the new rows (673a), the 22 judged and the guard of rule670.json, where the spread is, and the one-number question. No verdict.   python3 -W ignore new674.py DIR ARM SEED .. > out/ARM-read.txt      (Savant's lists and tables; no names)
from lib674 import *
BIN=[-4,-2,0,2,4,6]; rg=lambda k:k.assign(g=pd.factorize(k.g)[0])
def new(k):                     # {row: (value, sampling error)}, k without delayed steals
    x=(k.d-k.d.mean()).values; o=k.out.values*1.; w=within(k); r={'the foot between tries of one catcher':(w[0],w[1])}
    for c in BIN: q=(x>=c-1)&(x<c+1); p=o[q].mean(); r['caught, %+d ft from the mean'%c]=(100*p,100*(p*(1-p)/q.sum())**.5)
    p=(x>=6).mean(); r['tries 6 ft or more behind, of 100']=(100*p,100*(p*(1-p)/len(x))**.5)
    for q in Q: z=np.percentile(k.d,q); f=((np.abs(k.d-z)<.5).mean()); r['feet to go, %dth'%q]=(z,(q/100*(1-q/100)/len(k))**.5/f)
    r['feet to go, sd']=(k.d.std(),k.d.std()/(2*len(k))**.5); r['feet at release, sd']=(k.T2.std(),k.T2.std()/(2*len(k))**.5)
    r['read: the foot at release, between tries']=within(k.assign(d=k.T2)); return r
def pool(k,by):                 # error: the larger of sampling and the years' (seasons') sd over the root of their number
    a=new(k); b=[new(rg(q)) for _,q in k.groupby(by)]; return {x:(a[x][0],max(a[x][1],float(np.std([z[x][0] for z in b],ddof=1)/len(b)**.5)),[z[x][0] for z in b]) for x in a}
def say(M,X):
    p=[]
    for x in M: z=off(M[x],X[x]); p.append((abs(z),x)); print('  %-42s MLB %6.2f (%.2f) | ours %6.2f (%.2f) | %+5.1f %-3s | MLB by year %s | ours by season %s'%(x.strip(),*M[x][:2],*X[x][:2],z,'***' if abs(z)>3 else '**' if abs(z)>2 else '',' '.join('%.1f'%v for v in M[x][2]) if len(M[x])>2 else '',' '.join('%.1f'%v for v in X[x][2])))
    return p
if __name__=='__main__':
    D,arm=sys.argv[1:3]; S=[int(s) for s in sys.argv[3:]]; O=oursT(arm,S); MT=lists(); print('==== %s, seeds %s. THE NEW ROWS (delayed steals out)'%(arm,' '.join(map(str,S)))); m,o=pool(MT,'y'),pool(O,'y'); say(m,o)
    L=json.load(open(H4+'/../r24-07b2u9/rule670.json')); X=ourrows(D,arm,S); print('THE 22 JUDGED ROWS (errors as 671)'); p=say(L['rows'],X); print('  past two: %s; past three: %s'%(', '.join(x.strip() for z,x in p if z>2) or 'none',', '.join(x.strip() for z,x in p if z>3) or 'none')); print('THE GUARD ROWS'); say(L['guard'],X)
    print('\nWHERE THE SPREAD IS (ours)'); [print('  %-28s %s'%(t,pq(O[c]))) for t,c in (('lead','lead'),('gain','gain'),('feet off the base at release','T2'),('feet to go at the catch','d'))]
    f=lambda x:lasting(pd.factorize(x.p)[0],x.T2.values,np.ones(len(x))); print("  pitchers' lasting spread: gain by season means, MLB %.2f, ours %.2f; feet at release by tries, MLB %.2f, ours %.2f"%(noise(seasons('pit').TG,seasons('pit').n)[0],noise(*[ourseasons(O,'p')[c] for c in ('TG','n')])[0],f(MT),f(O)))
    # one number: an error of e ft on MLB's feet at release (lead right, gain loose), laid on ours
    s=O.T2.std(); sw=(O.T2-O.groupby('g').T2.transform('mean')).std(); fo,fm=o['read: the foot at release, between tries'],m['read: the foot at release, between tries']; es=MT.T2.var()-s*s; q=fo[0]/fm[0]-1
    gm=total(seasons('run'))[1]; eg=gm*gm-O.gain.var(); R=lambda x:('%.2f ft'%x**.5) if x>0 else 'none (ours is already as wide, by %.2f ft²)'%-x
    print("ONE NUMBER? The error that would give MLB's spread at release from ours: %s (sd %.2f, ours %.2f); its gain's spread, season tables: %s (%.2f, ours %.2f); its flat foot at release between tries: %s (%.2f, ours %.2f)"%(R(es),MT.T2.std(),s,R(eg),gm,O.gain.std(),R(sw*sw*q),fm[0],fo[0]))
    for t,k in (('MLB',MT),('ours',O)): z=k[['T2','d','sp']]-k.groupby('g')[['T2','d','sp']].transform('mean'); y=100*(k.out-k.groupby('g').out.transform('mean')); b=np.linalg.lstsq(z.values,y.values,rcond=None)[0]; print('  %s: the foot at release with the feet at the catch held %.2f; the catch with release held %.2f'%(t,b[0],b[1]))
    print('RUNS: '+(next((l.strip() for l in open(H4+'/out/%s-614.txt'%arm) if 'runs a team-game' in l),'not read') if os.path.exists(H4+'/out/%s-614.txt'%arm) else 'see out/%s-614.txt'%arm))
