import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/spread'); from common import *
m,o=mlb(),ours()
M0=own(m); U0=own(o); U1=own(o,noise=1.0)
pc=lambda v:' '.join('%.2f'%x for x in np.percentile(v,[10,25,50,75,90]))
def hitters(q,cm,w,least=200):
    sd,r,wt,i=spread(q.d.values,cm,w,ret_resid=True); u=q.unit.values[i]; f,uu=pd.factorize(u); n=np.bincount(f); sw=np.bincount(f,wt); mu=np.bincount(f,wt*r)/sw; v=np.bincount(f,wt*(r-mu[f])**2)/sw*n/np.maximum(n-1,1)
    own_=pd.Series(q.own.values[i]).groupby(f).first().values; R=pd.Series(q.R.values[i].astype(float)).groupby(f).first().values; ok=n>=least
    # between/within split (mix-weighted)
    tot=(wt*r*r).sum()/wt.sum(); wi=(wt*(r-mu[f])**2).sum()/wt.sum()
    return np.sqrt(v[ok]),mu[ok],own_[ok],R[ok],n[ok],tot,wi
for touched in (True,False):
    print('\n====','TOUCHED' if touched else 'ALL SWINGS')
    sel=(lambda q:q[(q.res>0)&q.dep.notna()].reset_index(drop=True)) if touched else (lambda q:q)
    M,U,Un=sel(M0),sel(U0),sel(U1); cf=c_touch if touched else c_all; cm,cu,cn=cf(M),cf(U),cf(Un); w,_,_=mixw(cm,cu,100 if touched else 30)
    H={}
    for nm,q,c in (('MLB',M,cm),('ours',U,cu),('ours+1.0',Un,cn)):
        s,mu,ow,R,n,tot,wi=hitters(q,c,w); H[nm]=(s,ow,R,n)
        print('%-9s hitters (200+ in cells) %d | own SD inside cells: 10 25 50 75 90: %s | mean %.2f | SD across hitters of own SD %.2f | pooled var total %.2f = within hitters %.2f + hitters\' offsets %.2f | hitters\' own mean bat speed 10..90: %s'%(nm,len(s),pc(s),s.mean(),s.std(),tot,wi,tot-wi,pc(ow)))
    # by kind of hitter: thirds of own mean bat speed (cuts from MLB), L/R, count
    cuts=np.percentile(H['MLB'][1],[100/3,200/3]); print('  bat-speed thirds cut at %.1f %.1f'%tuple(cuts))
    for nm in ('MLB','ours','ours+1.0'):
        s,ow,R,n=H[nm]; b=np.digitize(ow,cuts); print('  %-9s median own SD, slow/mid/fast hitters: %s (n %s) | R %.2f L %.2f | 200-499 in cells %.2f, 500+ %.2f | corr(own SD, own mean) %+.2f'%(nm,' '.join('%.2f'%np.median(s[b==j]) for j in range(3)),' '.join(str((b==j).sum()) for j in range(3)),np.median(s[R==1]),np.median(s[R==0]),np.median(s[n<500]),np.median(s[n>=500]) if (n>=500).any() else np.nan,np.corrcoef(s,ow)[0,1]))
    a,b,c=H['MLB'][0],H['ours'][0],H['ours+1.0'][0]
    print('  share of our hitters with own SD above MLB median: recorded %.1f, +1.0 %.1f ; above MLB 90th: %.1f, %.1f ; below MLB 10th: %.1f, %.1f'%(100*(b>np.median(a)).mean(),100*(c>np.median(a)).mean(),100*(b>np.percentile(a,90)).mean(),100*(c>np.percentile(a,90)).mean(),100*(b<np.percentile(a,10)).mean(),100*(c<np.percentile(a,10)).mean()))
    # sampling error of an own SD at this n: expected SD across hitters if all shared one spread
    for nm in ('MLB','ours'):
        s,ow,R,n=H[nm]; print('  %-5s if every hitter had one true SD, sampling alone would spread own SDs by about %.2f (observed %.2f); median n in cells %d'%(nm,np.median(s)*np.sqrt((1/(2*n)).mean())*1.35,s.std(),np.median(n)))
    if touched:
        for k,kn in enumerate(('fastballs','breaking','off-speed')):
            out=[]
            for nm,q,c in (('MLB',M,cm),('ours',U,cu),('ours+1.0',Un,cn)):
                j=(q.kind==k).values; qq=q[j].reset_index(drop=True); s,mu,ow,R,n,tot,wi=hitters(qq,c[j],w,least=100); out.append('%s %s'%(nm,pc(s)))
            print('  ',kn,'own SD 10..90 |',' | '.join(out))
