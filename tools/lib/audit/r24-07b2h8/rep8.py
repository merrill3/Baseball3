# 7b2h8, part 2: filled-in records among chops: exact repeats of (speed, angle) against what their neighbors say.   python3 -I -W ignore rep8.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *
import glob; from math import lgamma
C='game_pk at_bat_number game_date events des launch_speed launch_angle hc_x hit_location home_team bat_speed hit_distance_sc estimated_ba_using_speedangle'.split()
b=pd.concat([pd.read_csv(f,low_memory=False,usecols=C) for f in glob.glob('/root/w/bip/*.csv')]).drop_duplicates(['game_pk','at_bat_number']); b=b[~b.des.fillna('').str.contains(r'\bbunt')&b.launch_speed.notna()&b.launch_angle.notna()]; b['y']=b.game_date.str[:4].astype(int); b['e']=(b.launch_speed*10).round().astype(int); b['a']=b.launch_angle.astype(int)
print('launch written with a fraction: %.4f'%(b.launch_angle%1!=0).mean())
def P(k,l): # chance of k or more
    if k==0: return 1.
    s=0.; t=np.exp(-l+k*np.log(max(l,1e-9))-lgamma(k+1)); j=k
    while t>1e-18 and j<k+200: s+=t; j+=1; t*=l/j
    return s
bad={}
for y in YS:
    d=b[b.y==y]; T=d.groupby(['a','e']).size(); c=d[d.a<-30]; g=c.groupby(['a','e']).size().sort_values(ascending=False); out=[]
    for (a,e),k in g[g>=3].items():
        n=sum(T.get((a+i,e+j),0) for i in range(-3,4) for j in range(-15,16))-T.get((a,e),0); l=max(n/(7*31-1),.02); out.append((a,e,k,l,P(k,l)))
    N=len(g); s=[o for o in out if o[4]*61*700<.05]; bad[y]=[(o[0],o[1]) for o in s]
    print('\n%d: chops under -30 %d (30 to 95 mph %d); on a pair of their own %.1f of 100; most common pairs (mph, degrees: balls, neighbors say): '%(y,len(c),c.launch_speed.between(30,94.99).sum(),100*g[g==1].sum()/len(c))+'; '.join('%.1f %d: %d, %.2f'%(e/10,a,k,l) for a,e,k,l,p in out[:12]))
    print('   stand out (chance under .05 over the whole sheet): %d pairs, %d balls, %.2f of 100 chops'%(len(s),sum(o[2] for o in s),100*sum(o[2] for o in s)/len(c))+': '+'; '.join('%.1f %d: %d'%(e/10,a,k) for a,e,k,l,p in s))
    f=d[(d.a>=-30)]; F=f.groupby(['a','e']).size().sort_values(ascending=False); print('   the rest of the sheet, for scale, most common: '+'; '.join('%.1f %d: %d'%(e/10,a,k) for (a,e),k in F.head(8).items()))
allp=sorted({p for v in bad.values() for p in v}); key=pd.Series(list(zip(b.a,b.e)),index=b.index); st=b[key.isin(allp)&(b.a<-30)]; print('\npairs standing out in any year:',len(allp),'balls',len(st))
if len(st):
    ch=b[(b.a<-30)]; print('   on them: hits of 100 %.0f, bat speed read %.0f of 100, by fielder %s; all chops: hits %.0f, bat speed read %.0f, by fielder %s'%(100*st.events.eq('single').mean(),100*st.bat_speed.notna().mean(),st.hit_location.value_counts(normalize=True).mul(100).round().to_dict(),100*ch.events.eq('single').mean(),100*ch.bat_speed.notna().mean(),ch.hit_location.value_counts(normalize=True).mul(100).round().to_dict()))
m=real(); m['pair']=list(zip(m.la.astype(int),(m.ev*10).round().astype(int))); w=m[~m.pair.isin(allp)]; print('\nPart 1\'s MLB rows, with | without them, all three years')
r=m.groupby(['la',(m.ev*10).round()]).ev.transform('size'); u=m[r==1]
for lo in (-30,-45):
    for n,x in (('all',m),('without',w),('only pairs of their own (all years)',u)):
        x=x[x.la<lo]; z=[x[x.band==k] for k in range(6)]; print('under %d %-36s n %s | hits %s | C share %s hits %s | P share %s hits %s'%(lo,n,' '.join('%4d'%len(q) for q in z),f0([100*q.hit.mean() for q in z],'%4.1f'),f0([100*(q.pos==2).mean() for q in z]),f0([100*q.hit[q.pos==2].mean() for q in z]),f0([100*(q.pos==1).mean() for q in z]),f0([100*q.hit[q.pos==1].mean() for q in z])))
print('\nBalls with no bat speed read (a second mark of a ball not tracked), chops 30 to 95 mph, share of 100 by band; hits of 100 without and with it:'); a=b[(b.a<-30)&b.launch_speed.between(30,94.99)&(b.home_team!='COL')]; a=a.assign(k=pd.cut(a.launch_speed,[30,40,50,60,70,80,95],right=False,labels=False),h=a.events.eq('single'))
for y in YS: q=a[a.y==y]; print('  ',y,f0(100*q.groupby('k').bat_speed.apply(lambda v:v.isna().mean())),'|',f0([100*q.h[(q.k==k)&q.bat_speed.isna()].mean() for k in range(6)]),'|',f0([100*q.h[(q.k==k)&q.bat_speed.notna()].mean() for k in range(6)]))
