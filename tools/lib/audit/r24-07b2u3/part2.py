# 7b2u3 part 2: MLB's runners: the lead, the gain, who tries, what a jump is worth. Runner-seasons 2024 to 2026 from Savant's tables. No names.   python3 -I -W ignore part2.py > out/part2.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib661 import *; rng=np.random.default_rng(661)
def build(b):
    a=tab('run',b); a['t']=a.n_sb+a.n_cs; h=tab('run',b,'Hold')[['id','y','n_init','L1','L2','G']].rename(columns=dict(n_init='nh',L1='H1',L2='H2',G='HG')); a=a.merge(h,on=['id','y'],how='left')
    for m,k in (('Advance','A'),('Out','O')): w=tab('run',b,m); w=w[(w.n_sb+w.n_cs)>0][['id','y','n_init','T1','TG']].rename(columns=dict(n_init='n'+k,T1=k+'1',TG=k+'G')); a=a.merge(w,on=['id','y'],how='left')
    a['v']=[speed(i,y) for i,y in zip(a.id,a.y)]; return a[a.v.notna()].reset_index(drop=True)
def main():
  for b in ('2B','3B'):
    a=build(b); Q=a[a.n_init>=162]; print('\n==== TARGET %s: runner-seasons %d, of 162 opportunities or more %d; tries %d, out of 100 %.1f (error %.1f)'%(b,len(a),len(Q),a.t.sum(),100*a.n_cs.sum()/a.t.sum(),100*(a.n_cs.sum()/a.t.sum()*(1-a.n_cs.sum()/a.t.sum())/a.t.sum())**.5))
    r=100*Q.t/Q.n_init; print(' tries of 100 opportunities, 10 50 90: %s'%pc(r,'%.2f'))
    mt=5 if b=='2B' else 3
    print(' -- the lead, ft. (Hold: the pitches he stayed on, so no try is in it; tries: %d or more)'%mt)
    for nm,c,n,q in (('first move, all','L1','n_init',Q),('release, all','L2','n_init',Q),('gain, all','G','n_init',Q),('first move, Hold','H1','nh',Q),('release, Hold','H2','nh',Q),('gain, Hold','HG','nh',Q),('first move, tries','T1','t',Q[Q.t>=mt]),('release, tries','T2','t',Q[Q.t>=mt]),('gain, tries','TG','t',Q[Q.t>=mt])):
        q=q[q[c].notna()]; al=a[a[c].notna()&(a[n]>0)&((a.t>0) if c[0]=='T' else True)]; B,Wv=noise(al[c],al[n]); w=q[n].values.astype(float); s,i=np.polyfit(q.v,q[c],1,w=np.sqrt(w)); res=q[c]-s*q.v-i
        j=q.assign(res=res)[['id','y',c,'res',n]]; j=j.merge(j.assign(y=j.y-1),on=['id','y'],suffixes=('','x')); B2,_=noise(res,q[n]); se=np.std([np.corrcoef(j[c].values[k],j[c+'x'].values[k])[0,1] for k in (rng.integers(0,len(j),len(j)) for _ in range(200))])
        print('   %-18s [%4d] mean %.2f | 10 50 90: %s | true sd between runners %.2f (one pitch %.2f) | per ft/s %+.2f, r with speed %+.2f | next year r %.2f (%.2f) [%d], beyond speed %.2f'%(nm,len(q),np.average(q[c],weights=w),pc(q[c]),B,Wv,s,wcorr(q[c],q.v,w),np.corrcoef(j[c],j[c+'x'])[0,1],se,len(j),np.corrcoef(j.res,j.resx)[0,1]))
    z=Q[(Q.t>=mt)&Q.TG.notna()&Q.HG.notna()]; print('   ties between runners: Hold lead with Hold gain %+.2f; Hold lead with tries\' lead %+.2f; Hold gain with tries\' gain %+.2f; tries\' lead with tries\' gain %+.2f'%tuple(np.corrcoef(z[x],z[y])[0,1] for x,y in (('H1','HG'),('H1','T1'),('HG','TG'),('T1','TG'))))
    print(' -- who tries: tries of opportunities, a normal habit by runner-season in log odds (a fit)')
    q=Q[Q.H1.notna()&Q.HG.notna()].copy(); S=spd(q.v); one=S[:,:1]; h1=(q.H1-q.H1.mean()).values[:,None]; hg=(q.HG-q.HG.mean()).values[:,None]; l1=(q.L1-q.L1.mean()).values[:,None]; lg=(q.G-q.G.mean()).values[:,None]; base=None
    for nm,X,col in (('nothing',one,()),('speed',S,()),('speed, Hold lead',np.hstack([S,h1]),(5,)),('speed, Hold gain',np.hstack([S,hg]),(5,)),('speed, Hold lead and gain',np.hstack([S,h1,hg]),(5,6)),('the same as given (all)',np.hstack([S,l1,lg]),(5,6))):
        c,s,f,se=bn(q.t,q.n_init,X); base=s if nm=='speed' else base; print('   %-26s habit sd %.3f (%.3f)%s %s'%(nm,s,se[-1],'' if base is None else ', of its square explained %2.0f of 100'%(100*(1-s*s/base/base)),' '.join('%+.2f (%.2f) a ft'%(c[k],se[k]) for k in col)))
    print('   by season, beyond speed: '+' '.join('%.2f'%bn(q.t[q.y==y],q.n_init[q.y==y],S[(q.y==y).values])[1] for y in Y))
    # tries' own lead and gain from ANOTHER season
    k=a[(a.t>=mt)&a.TG.notna()][['id','y','T1','TG']]; o=pd.concat([k.assign(y=k.y+d) for d in (-1,1)]).groupby(['id','y']).mean().add_prefix('o').reset_index(); u=q.merge(o,on=['id','y']); S2=spd(u.v); d1=(u.oT1-u.oT1.mean()).values[:,None]; dg=(u.oTG-u.oTG.mean()).values[:,None]; c0,s0,_,_=bn(u.t,u.n_init,S2); c,s,_,se=bn(u.t,u.n_init,np.hstack([S2,d1,dg])); print('   by the lead and gain on tries of the season beside it (%d tries or more there) [%d]: habit %.3f to %.3f; lead %+.2f (%.2f), gain %+.2f (%.2f) a ft'%(mt,len(u),s0,s,c[5],se[5],c[6],se[6]))
    print(' -- what a jump is worth: men caught of 100 tries')
    e=a[(a.t>0)&a.TG.notna()].copy(); c,s,f,se=bn(e.n_cs,e.t,spd(e.v)[:,:2],.2); print('   speed: %+.3f (%.3f) log odds a ft/s; spread beyond speed and chance, log odds %.2f (%.2f), so %.1f points (sd), by runner-season'%(c[1],se[1],s,se[-1],s*100*(m0:=e.n_cs.sum()/e.t.sum())*(1-m0)))
    g=e.assign(vt=e.v*e.t,zg=e.TG*e.t,zl=e.T1*e.t).groupby('id')[['n_cs','t','vt','zg','zl']].sum(); g['v']=g.vt/g.t; g['TG']=g.zg/g.t; g['T1']=g.zl/g.t
    for nm,d in (('runner-seasons',e),('runners, three seasons',g)):
        V=np.column_stack([np.ones(len(d)),d.v-27.5]); G=(d.TG-np.average(d.TG,weights=d.t)).values[:,None]; L=(d.T1-np.average(d.T1,weights=d.t)).values[:,None]; c0,s0,f0,se0=bn(d.n_cs,d.t,V,.2); 
        for x,X in (('gain',np.hstack([V,G])),('lead',np.hstack([V,L])),('both',np.hstack([V,G,L]))): c,s,f,se=bn(d.n_cs,d.t,X,.2); print('   %-24s [%d] %-5s: %s log odds a ft; spread left %.2f (before %.2f (%.2f)); likelihood up %.1f'%(nm,len(d),x,' '.join('%+.3f (%.3f)'%(c[i],se[i]) for i in range(2,X.shape[1])),s,s0,se0[-1],f0-f))
    def thirds(d,col,k,t,w='t'):
        d=d.sort_values(col); cu=d[w].cumsum()/d[w].sum(); z=np.minimum((cu*3).astype(int),2); V=np.column_stack([np.ones(len(d)),d.v-27.5]); c,_,_,_=bn(d[k],d[t],V,.2,False); p=1/(1+np.exp(-V@c)); o=[]
        for i in range(3): m=(z==i).values; n=d[t][m].sum(); r=d[k][m].sum()/n; o.append('%.1f (%.1f) at %.1f ft, less speed %+.1f'%(100*r,100*(r*(1-r)/n)**.5,np.average(d[col][m],weights=d[w][m]),100*(r-(p[m]*d[t][m]).sum()/n)))
        return ' | '.join(o)
    print('   thirds by the gain on the same tries, low to high (5 tries or more): '+thirds(e[e.t>=mt],'TG','n_cs','t')); print('   thirds by the lead on the same tries: '+thirds(e[e.t>=mt],'T1','n_cs','t'))
    u=e.merge(o,on=['id','y']); print('   thirds by the gain on tries of the season beside it: '+thirds(u,'oTG','n_cs','t')); print('   thirds by the lead on tries of the season beside it: '+thirds(u,'oT1','n_cs','t'))
    V=np.column_stack([np.ones(len(u)),u.v-27.5,u.oTG-u.oTG.mean(),u.oT1-u.oT1.mean()]); c,s,f,se=bn(u.n_cs,u.t,V,.2); print('   a fit on the season beside it [%d, %d tries]: gain %+.3f (%.3f), lead %+.3f (%.3f) a ft'%(len(u),u.t.sum(),c[2],se[2],c[3],se[3]))
    u=e[e.HG.notna()&(e.n_init>=162)]; print('   thirds by the gain on pitches he stayed on (Hold): '+thirds(u,'HG','n_cs','t')); print('   thirds by the lead on pitches he stayed on (Hold): '+thirds(u,'H1','n_cs','t'))
    print(' -- within one runner-season: his tries that made it against his tries he was out on (no pick-offs)'); w=a[(a.n_sb>0)&(a.n_cs>0)&a.AG.notna()&a.OG.notna()]
    for nm,x,y in (('gain','AG','OG'),('first lead','A1','O1')): d=w[x]-w[y]; wt=1/(1/w.n_sb+1/w.n_cs); m=np.average(d,weights=wt); print('   %-10s safe less out %+.2f ft (%.2f) [%d runner-seasons, %d and %d tries]'%(nm,m,(((d-m)**2*wt**2).sum()**.5)/wt.sum(),len(w),w.n_sb.sum(),w.n_cs.sum()))
    # single tries: runner-seasons with one try, by the pitcher's hand
    x=pd.concat([tab('run',b,'All-'+h_).assign(hand=h_) for h_ in 'LR']); x['t']=x.n_sb+x.n_cs; x['v']=[speed(i,y) for i,y in zip(x.id,x.y)]; x=x[x.v.notna()]
    n=x.groupby('hand')[['n_init','t','n_cs','n_pk']].sum(); f=lambda c,k:' '.join('%s %.2f'%(i,np.average(d[c][d[c].notna()],weights=d[k][d[c].notna()])) for i,d in x.groupby('hand'))
    print(' -- by the pitcher\'s hand: opportunities %s; tries of 100: %s; out of 100: %s; lead all %s; gain all %s; tries: lead %s, gain %s'%(n.n_init.to_dict(),(100*n.t/n.n_init).round(2).to_dict(),(100*n.n_cs/n.t).round(1).to_dict(),f('L1','n_init'),f('G','n_init'),f('T1','t'),f('TG','t')))
    s1=x[(x.t==1)&x.TG.notna()&(x.TG.between(-5,40))]; V=np.column_stack([np.ones(len(s1)),s1.v-27.5,s1.TG-s1.TG.mean(),s1.T1-s1.T1.mean(),s1.hand=='L']); c,_,_,se=bn(s1.n_cs,s1.t,V,.2,False); print('   single tries (one try in a runner-season against a hand) [%d, out %.1f of 100]: gain sd %.2f ft, 10 50 90 %s; %+.3f (%.3f) log odds a ft; lead sd %.2f: %+.3f (%.3f)'%(len(s1),100*s1.n_cs.mean(),s1.TG.std(),pc(s1.TG),c[2],se[2],s1.T1.std(),c[3],se[3]))
    qg=pd.qcut(s1.TG,5,labels=False); print('     by fifths of the gain, out of 100: '+' '.join('%.0f at %.1f ft'%(100*s1.n_cs[qg==i].mean(),s1.TG[qg==i].mean()) for i in range(5)))
if __name__=='__main__': main()
