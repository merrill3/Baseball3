# 7b2u11 part 1.3 and 1.4: every chance of c4's eight seasons put through the race with one part off; tries drawn by his chance to go, NR sets. NOT an arm: nothing is judged.   python3 -W ignore emu673.py > out/emu673.txt
from lib673 import *; import copy
from concurrent.futures import ProcessPoolExecutor as Pool
NR=int(os.environ.get('NR',160)); L0=lev('c4'); A=L0['after'][0]
def chances():
    f='/root/w/ch673.pk'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    c=load(DD,'c4',ALL)[0]; c=c[(c.base==1)&~((c.b==3)&(c.s==2)&(c.outs<2))].reset_index(drop=True); c['g']=pd.factorize(c.c.astype(str)+'/'+c.y.astype(str))[0]; pickle.dump(c,open(f,'wb')); return c
VAR={'as played':{}} if os.environ.get('THIN') else {'as played':{}, 'seen 0':dict(seen=0.), 'seen all':dict(seen=.999), 'hold 0':dict(hold=0.), 'adapt 0':dict(adapt=0.), 'lead and jump spread 0':dict(feet=1e-6), 'flight the same':'fl', 'catchers dealt at random':'deal', 'catchers all alike in the pitchers they get and his try drawn blind to it':'blind'}
def one(a):
    nm,seed0,n=a; c=chances(); ch=VAR[nm]; l=dict(copy.deepcopy(L0),**(ch if isinstance(ch,dict) else {})); rng=np.random.default_rng(7000+seed0)
    if ch=='fl': c['fl']=c.fl.mean(); c['dfl']=0.
    if ch=='deal':          # a catcher-season's stints (one game) handed to other games of the same season, whole
        k=c.y*100000+c.G; m=c.groupby([c.y,c.G,c.half]).agg(g=('g','first')).reset_index()
        q=c.groupby('g')[['xfer','thr','thrT','cov']].first(); idx=c.y.astype(str)+'/'+c.G.astype(str)+'/'+c.half.astype(str); u=pd.factorize(idx)[0]; fg=pd.Series(c.g.values).groupby(u).first().values; yy=pd.Series(c.y.values).groupby(u).first().values; new=fg.copy()
        for y in np.unique(yy): i=np.flatnonzero(yy==y); new[i]=rng.permutation(fg[i])
        c['g']=new[u]
        for z in ('xfer','thr','thrT','cov'): c[z]=q[z].values[c.g.values]
    e=E0.emu(c,l,1); w=np.clip(e['g0']*mult(l['when'],c,0)*float(os.environ.get('THIN',1)),0,1)
    if ch=='blind': w=w*0+w.mean()
    m=-norm.ppf(np.clip(e['pout'],1e-12,1-1e-12))*A; S=100*norm.pdf(m/A)/A; o=[]
    for r in range(n):
        i=np.flatnonzero(rng.random(len(w))<w); k=pd.DataFrame(dict(g=pd.factorize(c.g.values[i])[0],y=c.y.values[i],pout=e['pout'][i],pop=e['pop'][i],d=e['d'][i],sp=c.v.values[i],m=m[i])); k['out']=(rng.random(len(k))<k.pout)*1.; z=[row(k)[j] for j in (0,2)]; p=[row(k,'pout')[j] for j in (0,2)]; s=S[i].mean(); b=-row(k,'m',x=1.)[0]; h=[row(q.assign(g=pd.factorize(q.g)[0]))[0] for q in (k[k.y<679],k[k.y>678])]; ys=[row(q.assign(g=pd.factorize(q.g)[0]))[0] for _,q in k.groupby('y')]
        o.append(z+p+[s,b,s*b]+h+[len(k),100*k.out.mean(),split(k,r)[1] if r<20 else np.nan]+ys)
    return nm,np.array(o)
if __name__=='__main__':
    chances(); T=[(nm,s,NR//8) for nm in VAR for s in range(8)]
    with Pool(4) as p: R0=list(p.map(one,T))
    print('%d drawn sets a line, eight seasons each; sd: between sets\n%-34s | row on outs (sd)  tenth | row on the chance (sd)  tenth | slope, sec a foot, ARITHMETIC | chance row less arithmetic | tries, caught | lasting share of distance'%(NR,'part off'))
    for nm in VAR:
        o=np.concatenate([x for q,x in R0 if q==nm]); m=np.nanmean(o,0); s=np.nanstd(o,0,ddof=1); se=s/len(o)**.5; print('%-34s | %5.2f (%.2f) %5.2f | %5.2f (%.2f) %5.2f | %5.1f %.4f %5.2f | %+.2f | %5.0f %.1f | %.2f'%(nm[:34],m[0],s[0],m[1],m[2],s[2],m[3],m[4],m[5],m[6],m[2]-m[6],m[9],m[10],m[11]))
        if nm=='as played':
            Y=o[:,12:20]; print('  the error of four seasons pooled, true: %.2f and %.2f; of one season %.2f; an sd of four seasons over root 4, 10 25 50 75 90 of the sets: %s; sets where one four reads .80 or more: %.0f of 100; .44 or less: %.0f; one of each: %.0f'%(s[7],s[8],Y.std(0,ddof=1).mean(),pcs(e4:=np.concatenate([Y[:,:4].std(1,ddof=1)/2,Y[:,4:].std(1,ddof=1)/2])),100*np.mean(e4>=.8),100*np.mean(e4<=.44),100*np.mean(((a:=Y[:,:4].std(1,ddof=1)/2)>=.8)&((b:=Y[:,4:].std(1,ddof=1)/2)<=.44)|(b>=.8)&(a<=.44))))
