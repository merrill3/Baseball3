# 7b2u5 part 1: is Hold something we already have? What a pitcher lets a runner on first gain (Savant, 2024 to 2026) against his hand and his other measures. No names.   python3 -I -W ignore part1.py > out/part1.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u3']
from lib661 import *; rng=np.random.default_rng(663); X='/root/w/x/'
def load(b='2B'):
    p=tab('pit',b); p['t']=p.n_sb+p.n_cs; h=tab('pit',b,'Hold')[['id','y','n_init','L1','G']].rename(columns=dict(n_init='nh',L1='H1',G='HG')); p=p.merge(h,on=['id','y'],how='left'); r=[]
    for y in Y:
        c=pd.read_csv(X+'cust-%d.csv'%y,encoding='utf-8-sig'); e=pd.read_csv(X+'ext-%d.csv'%y,encoding='utf-8-sig')[['player_id','release_extension','release_pos_z','arm_angle']]
        c=c.drop(columns='release_extension').merge(e,on='player_id',how='left'); r.append(pd.DataFrame(dict(id=c.player_id,y=y,left=(c.pitch_hand=='L')*1.,velo=c.fastball_avg_speed,fb=c.n_fastball_formatted,ext=c.release_extension,start=c.p_starting_p/c.p_game,k=c.k_percent,bb=c.bb_percent,relz=c.release_pos_z,arm=c.arm_angle,pa=c.pa,on1=c.single+c.walk,po=c.p_pickoff_attempt_1b,age=c.player_age,g=c.p_game)))
    return p.merge(pd.concat(r),on=['id','y'],how='left')
NM=dict(velo='fastball speed, mph',fb='fastballs, % of pitches',ext='extension, ft',start='share of games started',k='strikeouts, % of batters',bb='walks, % of batters'); MORE=dict(relz='release height, ft',arm='arm angle, degrees',age='age',po1='throws to first of 100 opportunities')
def wls(A,y,w): s=w**.5; return np.linalg.lstsq(A*s[:,None],y*s,rcond=None)[0]
def Z(d,c): return np.column_stack([np.ones(len(d))]+[d[k]-d[k].mean() for k in c]+([d['start']**2-(d['start']**2).mean()] if 'start' in c else []))
def share(d,c,y,n):  # what the measures explain (weighted, degrees of freedom paid) over the share of the raw spread that LASTS (the next year's r): so, of 100 of the lasting spread. (Splitting off one pitch's noise by moments, 661's noise(), swings from -220 to +100 by season here: not used.)
    w=d[n].values.astype(float); yv=d[y].values; A=Z(d,c); r=yv-A@wls(A,yv,w); m=np.average(yv,weights=w); R=1-(w*r*r).sum()/(len(d)-A.shape[1])/((w*(yv-m)**2).sum()/(len(d)-1)); return R,r
def boot(d,f,n=200):
    ix=[v for v in d.reset_index(drop=True).groupby('id').indices.values()]; d=d.reset_index(drop=True); return np.nanstd([f(d.iloc[np.concatenate([ix[i] for i in rng.integers(0,len(ix),len(ix))])].reset_index(drop=True)) for _ in range(n)],axis=0)
def nxt(d,c): j=d[['id','y',c]]; j=j.merge(j.assign(y=j.y-1),on=['id','y'],suffixes=('','x')); f=lambda q:np.corrcoef(q[c],q[c+'x'])[0,1]; return f(j),boot(j,f),len(j)
if __name__=='__main__':
  for b in ('2B','3B'):
    p=load(b); p['po1']=100*p.po/p.n_init; al=list(NM); print('\n==== TARGET %s: pitcher-seasons %d, joined to his other measures %d'%(b,len(p),p.velo.notna().sum()))
    for lab,y,n,q in (('GAIN ALLOWED ON PITCHES THE RUNNER STAYED ON (Hold), 162 opportunities or more','HG','nh',p[(p.n_init>=162)&p.HG.notna()]),('GAIN ALLOWED ON TRIES, 5 tries or more','TG','t',p[(p.t>=(5 if b=='2B' else 3))&p.TG.notna()]),('FIRST LEAD ALLOWED, Hold','H1','nh',p[(p.n_init>=162)&p.H1.notna()]))[:3 if b=='2B' else 1]:
        q=q.dropna(subset=al+['relz','arm']).reset_index(drop=True); print(' --',lab)
        w=q[n].values.astype(float); m=[np.average(q[y][q.left==i],weights=w[q.left==i]) for i in (0,1)]; A=np.column_stack([np.ones(len(q)),q.left]); ra=q[y].values-A@wls(A,q[y].values,w); T,_=noise(q[y],w); W,_=noise(ra,w)
        f=lambda d:np.average(d[y][d.left==0],weights=d[n][d.left==0])-np.average(d[y][d.left==1],weights=d[n][d.left==1])
        print('   hand: right %.2f less left %.2f = %+.2f ft (%.2f); true sd over all pitchers %.2f, inside a hand %.2f: his hand explains %.0f of 100'%(m[0],m[1],m[0]-m[1],boot(q,f),T,W,100*(1-W*W/T/T)))
        for i,nm in ((0,'right'),(1,'left')):
            d=q[q.left==i].reset_index(drop=True); w=d[n].values.astype(float)
            if len(d)<60: continue
            s,r=share(d,al,y,n); se=boot(d,lambda e:share(e,al,y,n)[0]); s2,_=share(d,al+['relz','arm','age'],y,n); se2=boot(d,lambda e:share(e,al+['relz','arm','age'],y,n)[0],100); d['res']=r; a,ae,npair=nxt(d,y); b0=d[y].std()*max(a,0)**.5
            print('   %s-handers [%d pitcher-seasons, %d pitchers] 10 50 90: %s | lasting sd %.2f'%(nm,len(d),d.id.nunique(),pc(d[y],'%.2f'),b0))
            for k,l in list(NM.items())+list(MORE.items()):
                g=lambda e:wcorr(e[k].values,e[y].values,e[n].values.astype(float)); o=wls(Z(d,[k])[:,:2],d[y].values,w)[1]; print('      %-38s r %+.2f (%.2f); from its 10th to its 90th %+.2f ft'%(l,g(d),boot(d,g,100),o*(np.percentile(d[k],90)-np.percentile(d[k],10))))
            c,ce,_=nxt(d,'res'); print('      ALL SIX TOGETHER explain %.0f of 100 (%.0f) of the spread as read, %.0f (%.0f) of what lasts. With release height, arm angle, age: %.0f (%.0f) as read'%(100*s,100*se,100*s/a,100*se/a,100*s2,100*se2))
            print('      next year r: as it is %.2f (%.2f); with the six taken out %.2f (%.2f) [%d pairs]; what is left, 10 50 90: %s'%(a,ae,c,ce,npair,pc(r,'%+.2f')))
            print('      by season, share explained as read: '+' '.join('%d: %.0f'%(yy,100*share(d[d.y==yy].reset_index(drop=True),al,y,n)[0]) for yy in Y))
            q.loc[q.left==i,'res']=r
        if y=='HG':
            q['fit']=q.HG-q.res; q['fit']-=q.groupby('left').fit.transform('mean'); V=np.column_stack([np.ones(len(q)),q.left,q.res,q.fit]); c,s,_,se=bn(q.t,q.n_init,V); _,s0,_,_=bn(q.t,q.n_init,V[:,:2]); print('   tries against him, log odds a ft: of the gain NOT explained by the six %+.2f (%.2f), of the part they explain %+.2f (%.2f); habit %.2f to %.2f'%(c[2],se[2],c[3],se[3],s0,s))
            u=q[(q.t>=5)&q.TG.notna()]; print('   gain on tries against the same pitcher\'s gain on Hold, hand held: r %+.2f (%.2f) [%d]'%((g:=lambda e:wcorr((e.HG-e.groupby('left').HG.transform('mean')).values,(e.TG-e.groupby('left').TG.transform('mean')).values,e.t.values.astype(float)))(u),boot(u,g),len(u)))
            # selection
            q['h']=q.HG-q.groupby('left').HG.transform('mean'); C=['velo','fb','ext','start','k','bb']; w=q.pa.values.astype(float)
            for l,v in (('opportunities a man he put on first (singles and walks)',np.log(q.n_init/q.on1)),('opportunities a batter faced',np.log(q.n_init/q.pa)),('batters faced a game',np.log(q.pa/q.g)),('men he put on first a batter faced',np.log(q.on1/q.pa))):
                q['v']=v; G=lambda e:100*wls(np.column_stack([Z(e,C),e.left,e.h]),e.v.values,e.pa.values.astype(float))[-1]; print('   SELECTION: %-58s %+.1f of 100 (%.1f) a foot of gain allowed, his other measures held'%(l,G(q),boot(q,G,100)))
            a=q[q.y<2026].merge(p[['id','y','n_init']].assign(y=p.y-1).rename(columns=dict(n_init='nx')),on=['id','y'],how='left'); a['back']=(a.nx.fillna(0)>=162)*1; i=np.digitize(a.h,np.quantile(a.h,[1/3,2/3])); print('   back the next year with 162 opportunities or more, by thirds of gain allowed, low to high: '+' '.join('%.0f (%.0f)'%(100*(v:=a.back[i==k].mean()),100*(v*(1-v)/(i==k).sum())**.5) for k in range(3)))
