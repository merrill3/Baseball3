import numpy as np
S='/tmp/claude-0/s/436410762147/scratchpad/v34/sweep745/'; SE=(631,632,633,634); A=[];P=[];Y=[]
for s in SE:
    a=np.fromfile(S+'s49/t16f-%d.f32'%s,'f4').reshape(-1,102)[:,:24].astype(float); p=np.fromfile(S+'s49/t16f-%d.f32.past'%s,'u1'); assert len(a)==len(p),(len(a),len(p)); A.append(a);P.append(p);Y.append(np.full(len(a),s))
a=np.concatenate(A);p=np.concatenate(P);y=np.concatenate(Y); k=(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0); a,p,y=a[k],p[k],y[k]; N=len(a)
code=a[:,3]; who=a[:,4].astype(int)+1; hit=code>=8; err=code==7; past=p.astype(int)   # past: 0 or the first man it got by, P 1 .. SS 6
def row(kk,scale=1000):
    v=[kk[y==s].mean() for s in SE]; pm=kk.mean(); e=max(np.sqrt(pm*(1-pm)/N),np.std(v,ddof=1)/2); return '%.2f (%.2f)'%(scale*pm,scale*e)
print('ours t16f: low balls',N,'by season',[int((y==s).sum()) for s in SE])
g=past>0; inf=(who>=1)&(who<=6); of=who>=7
print('of 1,000 low balls: got by a man (BALL.quick, past) %s | then an outfielder ended with it %s (hits among them %s) | then another infielder: a hit %s, an error %s, an out %s | then the same man %s'%(row(g),row(g&of),row(g&of&hit),row(g&inf&(who!=past)&hit),row(g&inf&(who!=past)&err),row(g&inf&(who!=past)&~hit&~err),row(g&(who==past))))
print('first man it got by (P 1, 1B 3, 2B 4, 3B 5, SS 6), of 1,000:',{int(m_):round(1000*(past==m_).mean(),2) for m_ in (1,2,3,4,5,6)})
print('from -> to (infielders), hits:',{int(f):{int(t):int(((past==f)&(who==t)&hit).sum()) for t in (1,3,4,5,6) if ((past==f)&(who==t)&hit).sum()} for f in (1,3,4,5,6)})
first=np.where(g&inf,past,who)   # MLB's way for a ball off one infielder to another: the first man; a ball that reached an outfielder stays the outfielder's (the word's use)
print('hits of 1,000 low balls by man, unweighted: as the reader counts ours (who ended with it) | with a ball that got by one infielder and another had given to the FIRST (MLB\'s hit_location) | move')
for pp,n in ((3,'first'),(4,'second'),(5,'third'),(6,'short'),(1,'pitcher')):
    A_=hit&(who==pp); B_=hit&(first==pp); v=[(B_[y==s].mean()-A_[y==s].mean())*1000 for s in SE]; print('  %-8s %s | %s | %+.2f (se %.2f over seasons)'%(n,row(A_),row(B_),1000*(B_.mean()-A_.mean()),np.std(v,ddof=1)/2))
for pp,n in ((1,'pitcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short')):
    b=(who==pp); fb=(first==pp); print('  %-8s balls he ended with %d; balls he ended with that first got by another infielder %.1f of 100; balls first his that another infielder ended with: %.1f of 100 of his first-touch balls'%(n,b.sum(),100*(b&g&(past!=pp)).sum()/b.sum(),100*(fb&(who!=pp)).sum()/fb.sum()))
