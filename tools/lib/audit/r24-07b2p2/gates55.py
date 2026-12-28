# 7b2p2 (555): 7b2p's 55 speed gates (gates52.py's rows and out/widths.json, untouched), league by league, and the mean of the leagues' own readings, which is the one judged.
#   python3 -W ignore gates55.py ARM.TAG [OTHER.TAG ..]    (frames by frame52.py, 'yr' the seed; MLB's by frame.py; g-mlb.pkl by gates52.py read mlb)
import sys,os,json,numpy as np,pandas as pd; from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); Q=H+'/../r24-07b2p'; sys.path.insert(0,Q); import gates52 as G
def one(a):
    G.pd.to_pickle=lambda *x,**k:None; n,s=a; o=G.rows(n,(s,),boot=False); return n,s,o['v'],{G.KD[k]:v for k,v in o['x']['n'].items()},o['x']['together']
if __name__=='__main__':
    A=sys.argv[1:]; W=json.load(open(Q+'/out/widths.json')); m=pd.read_pickle('/root/w/v/g-mlb.pkl')['v']; J=[(n,int(s)) for n in A for s in sorted(pd.read_pickle('/root/w/v/f-%s.pkl'%n).yr.unique())]
    with Pool(3) as P: R=P.map(one,J,chunksize=1)
    T={n:pd.DataFrame({s:v for q,s,v,_,_ in R if q==n}) for n in A}
    for n in A:
        t=T[n]; k=t.shape[1]; mu=t.mean(axis=1); e=t.std(axis=1)/k**.5; F=[]; L={s:[] for s in t}
        print('\n#### %s: each league less MLB (* outside the gate), then the mean of the %d (its error from league to league)'%(n,k)); print('%-18s %7s %5s |'%('','MLB','gate')+' '.join('%7d'%s for s in t)+' |    mean  less MLB (err)')
        for r in t.index:
            g=W.get(r); d=t.loc[r]-m[r]; f=lambda x:g is not None and abs(x)>g
            for s in t: L[s]+=[r] if f(d[s]) else []
            F+=[r] if f(d.mean()) else []
            print('%-18s %7.2f %5s |'%(r,m[r],g if g is not None else 'read')+' '.join('%+6.2f%s'%(x,'*' if f(x) else ' ') for x in d)+' | %7.2f %+6.2f%s (%.2f)'%(mu[r],mu[r]-m[r],'*' if f(d.mean()) else ' ',e[r]))
        print('%s: the mean fails %d of %d: %s'%(n,len(F),len(W),', '.join(F) or 'none')); print('  alone: '+'; '.join('%d fails %d (%s)'%(s,len(x),', '.join(x)) for s,x in L.items()))
        kd=G.KD[1:]; print('  leagues of %d that miss somewhere in a kind: '%k+', '.join('%s %d'%(c,sum(any(('step %s '%c) in y for y in x) for x in L.values())) for c in kd)); print('  the 10th of relievers\' four-seamers: '+' '.join('%.2f'%x for x in t.loc['FF RP 10'])); print('  slider-sweeper, sweeper-curve, slider-curve together, mean r: '+' '.join('%.2f'%np.mean([g[c][0] for q,_,_,_,g in R if q==n]) for c in ('3-4','4-5','3-5')))
        print('  pitchers with 50 of the kind, a league: '+', '.join('%s %d'%(c,np.mean([x.get(c,0) for q,_,_,x,_ in R if q==n])) for c in kd))
