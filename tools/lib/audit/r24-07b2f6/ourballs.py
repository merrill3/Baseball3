# 7b2f6 (567), 5: why more of our own batters' low balls get through than of MLB's: MLB's balls through our field (NAME-3), given our seasons' mix of exit speed, launch, direction (6 degrees, by the batter's hand) one at a time and together; what is left is not the mix. Then the cells that carry it.   python3 -W ignore ourballs.py ARM-3 SEASON "SEEDS" [YEARS]
import sys; NM,SN,SE=sys.argv[1:4]; sys.argv=[sys.argv[0]]; from lib66 import *
FC='ev la sp pull L aa spinZ cutZ dragZ airZ park hit foul p hr hrh r pd t wall wallh fair half _'.split(); MTL=14; r_=[]
for s in SE.split():
    f=pd.DataFrame(np.fromfile('/root/w/r8/%s-%s.fly'%(SN,s),'f4').reshape(-1,24).astype('f8'),columns=FC); w=np.fromfile('/root/w/r8/%s-%s.who'%(SN,s),'f4').reshape(-1,8).astype('f8'); f['pos']=w[:,0]+1; f['x'],f['yy']=w[:,2],w[:,3]; f['code']=w[:,4]; f=f[(f.foul==0)&(f.park!=MTL)&(f.la<10)]; f['seed']=s; r_.append(f)
s=pd.concat(r_,ignore_index=True); s['R']=s.L==0; s['thru']=s.pos>=7; sg=np.where(s.L==1,1,-1); s['pdir']=grid(s)
o=toss(NM); o['pdir']=o.q; m=real(); m['pdir']=m.q
g=[np.sign(np.corrcoef(s.pdir[s.pos>=7],np.degrees(np.arctan2(s.x,s.yy))[s.pos>=7])[0,1])]; print('direction agrees with where it was had: %s; low balls: seasons %d, tosses %d'%(g,len(s),len(o)))
E=[-1,50,60,70,75,80,85,90,95,100,105,200]; La=[-91,-45,-30,-20,-15,-10,-5,0,5,10.1]; Dd=np.r_[-60,np.arange(-42,43,6),60]
for d in (s,o): d['e']=np.digitize(d.ev,E); d['l']=np.digitize(d.la,La); d['d']=np.digitize(d.pdir,Dd)+100*d.R
print('through of 1,000: MLB %.1f; MLB\'s balls through our field %.1f; our seasons %.1f (by seed %s)'%(1e3*m.thru.mean(),1e3*o.thru.mean(),1e3*s.thru.mean(),' '.join('%.0f'%(1e3*v) for v in s.groupby('seed').thru.mean())))
def rew(c):
    k=lambda d:list(zip(*[d[x] for x in c])); a=pd.Series(k(s)).value_counts(normalize=True); b=pd.Series(k(o)).value_counts(normalize=True); w=pd.Series(k(o)).map((a/b)).fillna(0).values; return 1e3*np.average(o.thru,weights=w)
b0=1e3*o.thru.mean()
for t,c in (('exit speed',['e']),('launch',['l']),('direction and hand',['d']),('exit speed and launch',['e','l']),('exit speed and direction',['e','d']),('launch and direction',['l','d']),('all three',['e','l','d'])): print('  with our mix of %-26s %+.1f'%(t,rew(c)-b0))
def tab(t,B,f):
    print(t); G=lambda d:pd.cut(f(d),B,labels=False,right=False); a,b,c=G(m),G(o),G(s); n=len(B)-1
    print('    from       ',f5(B[:-1],'%5.0f')); 
    for q,d,k in (('MLB',m,a),('ours',s,c)): print('    share %-6s'%q,f5([100*(k==i).mean() for i in range(n)],'%5.1f'))
    for q,d,k in (('MLB',m,a),('toss',o,b),('seasons',s,c)): print('    by of 100 %-7s'%q,f5([100*d.thru[k==i].mean() if (k==i).sum()>50 else np.nan for i in range(n)],'%5.1f'))
    print('    carries, of 1,000 (share less MLB\'s x (what gets by there less the mean))',f5([1e3*((c==i).mean()-(b==i).mean())*(o.thru[b==i].mean()-o.thru.mean()) for i in range(n)],'%+5.1f'))
tab('exit speed',[0,50,60,70,75,80,85,90,95,100,105,130],lambda d:d.ev); tab('launch',La,lambda d:d.la)
P=lambda d:np.where(d.R,-d.pdir,d.pdir).clip(-47.9,47.9); tab('degrees toward the pull side',list(np.arange(-48,49,8)),P)
for R in (True,False): tab('right-handers' if R else 'left-handers',list(np.arange(-48,49,8)),lambda d,R=R:pd.Series(np.where(d.R==R,P(d),np.nan),index=d.index))
