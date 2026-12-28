# 7b2r5b: the known-luck control. b9's own hits were played with .72 s seen, .34 unseen, error .2: read them as MLB's are.   python3 -W ignore known.py > out/known.txt
from hits import *
from multiprocessing import Pool
import pickle
r=pickle.load(open('/root/w9/r84.pkl','rb'))
O=pd.read_pickle('/root/w9/own85.pkl').rename(columns={'true':'tru'}); ab=O.drop_duplicates('ab').ab.values
N=build(O[['ab','id','kind','outs','occ','pos','L','v','vb','arm','tried','out','tru','est','la','p','seed','goal','nb']].assign(occ=O.occ.astype(int),full=0),tosses(ab,'own85'),r); N['m']=margin(N)
S0=dict(d=0.,S=.6,U=.3,E=.23,a=0.); J=[];K=[]
G=[('first to third, on the ground, under two out',lambda d:(d.kind=='s13')&(d.outs<2)&(d.la<10)),('first to third, in the air, under two out',lambda d:(d.kind=='s13')&(d.outs<2)&(d.la>=10)),('first to third, two out',lambda d:(d.kind=='s13')&(d.outs==2)),('second to home, on the ground, under two out',lambda d:(d.kind=='s2h')&(d.outs<2)&(d.la<10)),('second to home, in the air, under two out',lambda d:(d.kind=='s2h')&(d.outs<2)&(d.la>=10)),('second to home, two out',lambda d:(d.kind=='s2h')&(d.outs==2)),('first to home on a double, under two out',lambda d:(d.kind=='d1h')&(d.outs<2)),('first to home on a double, two out',lambda d:(d.kind=='d1h')&(d.outs==2))]
if __name__=='__main__':
    for n,c in G:
        x=D2(N[c(N)]); 
        for s in [None]+list(range(8)): K+=[(n,'h',s)]; J+=[(x,dict(E=.23),.2,s,S0)]
        K+=[(n,'f',None)]; J+=[(x,{},.2,None,S0)]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,1)))
    print('put in: seen .72, unseen .34 (b8, none: read .04 to .30 on the same reader), error .2, nothing missing, no asks')
    for n,_ in G:
        v=R[(n,'h',None)][0]; e={k:np.std([R[(n,'h',s)][0][k] for s in range(8)]) for k in 'dSUa'}; f=R[(n,'f',None)][0]
        print('  %-46s [%5d] '%(n,[j[0].n for k,j in zip(K,J) if k==(n,'h',None)][0])+' '.join('%s %+.2f (%.2f)'%(l,v[k],e[k]) for l,k in (('missing','d'),('seen','S'),('unseen','U'),('asks','a')))+' | error free: seen %.2f unseen %.2f error %.2f'%(f['S'],f['U'],f['E']))
