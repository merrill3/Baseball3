# What a season with the arm should show: the same swings with the arm's own swing (rec.js with SHADOW), read beside MLB's and HU2's: strikeouts and walks summed by count, pulled share, hard contact, launch, exit speed.   told.py HE.pkl HU2_SEASON REC_HU2 REC_ARM
import sys; from ours import *; import ksum,homeedge as H
X=dict(ev=np.arange(40,121,4),la=np.arange(-70,81,10),pull=np.arange(-48,49,8))
def hist(d,k): v=d[k].values; v=v[np.isfinite(v)]; e=X[k]; h=np.histogram(np.clip(v,e[0]+1e-6,e[-1]-1e-6),e)[0]; return 100*h/h.sum()
if __name__=='__main__':
    he,sea,a,b=sys.argv[1:]; M=load('/root/b3-audit/ruled')
    with Pool(4) as P: O=pd.concat(P.map(H.one,sorted(glob.glob(sea+'/pitches-*'))))
    o,_=ksum.parts(O); m,_=ksum.parts(pd.read_pickle(he)); A,B=read(a),read(b); c=lambda d:np.minimum(d.b.values,3)*3+d.s.values; f=lambda d,y:np.bincount(c(d),y.astype(float),12)
    new=lambda D:(f(D,D.r==0)/f(D,D.r>=0)); r0,r1=new(A),new(B); fo=lambda D:f(D,D.r==1)/f(D,D.r>0); fr=o['foul']+fo(B)-fo(A)
    print('played HU2, summed',ksum.walk(o),'| told',ksum.walk({**o,'miss':o['miss']+r1-r0,'foul':fr})); print('misses by count, MLB/HU2/arm',' '.join('%d-%d %.0f/%.0f/%.0f'%(i//3,i%3,100*m['miss'][i],100*o['miss'][i],100*(o['miss']+r1-r0)[i]) for i in range(12)))
    print('fouls a contact by strikes HU2, arm',[round(100*(D.r[(D.s==j)&(D.r>0)]==1).mean(),1) for D in (A,B) for j in range(3)])
    m1=M[M.X]; ab=[D[D.r==2] for D in (A,B)]
    for k in X: h=[hist(d,k) for d in (m1,*ab)]; print(k,'gap to MLB, HU2 %.1f arm %.1f |'%tuple(abs(h[0]-q).sum()/2 for q in h[1:]),' '.join('%d:%.1f/%.1f/%.1f'%(e,*v) for e,*v in zip(X[k],*h)))
    print('pulled over 15 degrees %, 95+ % and homers-like (98+, 22 to 38 degrees) % by group x strikes, MLB/HU2/arm:')
    for i in range(3): print('  ',GN[i],' | '.join('%d '%j+' '.join('/'.join('%.1f'%(100*v) for v in w) for w in zip(*[((q.pull>15).mean(),(q.ev>=95).mean(),((q.ev>=98)&q.la.between(22,38)).mean()) for d in (m1,*ab) for q in [d[(d.g==i)&(d.s==j)]]])) for j in range(3)))
