# 7b2r7 part 3b: does noise bend the rule's numbers; the man on first; the rule on our own flies.   python3 -W ignore noise.py > out/noise.txt
from behclock import *
rg=np.random.default_rng(11); o=ourrows(); lone=o[(o.frm==2)&(o.occ&4==0)].reset_index(drop=True)
L3=o[(o.frm==3)&o.occ.isin([6,7])]; B=o[(o.frm==2)&o.occ.isin([6,7])].merge(L3[['seed','play','true','est','dare','v','end']].rename(columns={'true':'t4','est':'e4','dare':'d4','v':'vl','end':'endl'}),on=['seed','play']).reset_index(drop=True); B['went']=B.endl!=3; B['made']=B.endl==4; print('our flies, a man on second and one on third: %d; the lead goes on %.1f of 100, makes it %.1f; the one behind moves %d'%(len(B),100*B.went.mean(),100*B.made.mean(),(B.end!=2).sum()))
MED=1.37; RULE=dict(a=-.27,c=.48,one=-.20,full=.10)
def ask2(d,s4,p,ours=True): return askof(d.outs.values)+(0 if ours else 0)+ONE*(d.outs.values==1)+p['a']+p['c']*(s4-MED)+p['one']*(d.outs.values==1)+p['full']*(d.occ.values==7)
def noisy(d,kind,sd,to4=True):
    x=d.copy(); extra=0.
    if kind=='catch': x['x']=x.x+rg.normal(0,sd,len(x)); x['y_']=x.y_+rg.normal(0,sd,len(x))
    else: extra=rg.normal(0,sd,len(x))
    return geo(x,3)+extra,(geo(x.assign(v=x.vl),4) if to4 else None)
base=askof(lone.outs.values); tl=(lone.end!=2).values*1.; LV={}
for kind,G in (('catch',(20,30,40,50,60)),('his alone',(.3,.4,.5,.6))):
    w=[fit(noisy(lone,kind,s,False)[0]-base,tl)[0][1] for s in G]; LV[kind]=float(np.interp(.55,w,G)); print('noise "%s": width of our lone man at %s: %s; MLB\'s .55 needs %.2f%s'%(kind,G,' '.join('%.2f'%v for v in w),LV[kind],'' if w[-1]>=.55 else ' (the most tried; not reached)'))
M=B[B.made].reset_index(drop=True); P=RULE; ts=M.true.values; t4=M.t4.values
def plant(p): return (ts+rg.normal(0,.23,len(M))>=ask2(M,t4,p))*1.
def read(t,kind,sd): 
    s3,s4=noisy(M,kind,sd); X=np.column_stack([s4-MED,M.outs==1,M.occ==7]).astype(float); return fit(s3-askof(M.outs.values)-ONE*(M.outs.values==1),t,X)[:2]
print('CONTROL 4, planted ask -.27, per second at home .48, one out -.20, full +.10 [%d flies]'%len(M))
for kind in LV: p,e=read(plant(P),kind,LV[kind]); print(say(kind,p,e,('ask','per s at home','one out','full')))
for c in (.3,.4,.6,.7): print('   planted %.2f a second: reads '%c+', '.join('%s %.2f'%(k,read(plant(dict(P,c=c)),k,LV[k])[0][1]) for k in LV))
print('\nTHE RULE ON OUR FLIES (his seconds, the lead\'s, his error .23), where the lead goes: goes of 100, ours and MLB\'s (lead made it) [ours]'); A=pd.read_pickle('/root/w9/behind2.pkl'); A=A[A.lead=='made']
for c in (.48,.6,.75):
    t=plant(dict(P,c=c)); F_=[('2nd & 3rd',M.occ==6,A.st=='2nd & 3rd'),('full',M.occ==7,A.st!='2nd & 3rd'),('none out',M.outs==0,A.outs==0),('one out',M.outs==1,A.outs==1)]+[(l,M.pos==i,A.pos==i) for i,l in ((7,'left'),(8,'center'),(9,'right'))]+[('%d-%d'%(a,z),M.dist.between(a,z,inclusive='left'),A.far.between(a,z,inclusive='left')) for a,z in ((0,260),(260,290),(290,320),(320,350),(350,999))]
    print('  .%02d a second: '%(100*c)+' | '.join('%s %.0f, %.0f'%(n,100*t[k.values].mean(),100*A.go[g].mean()) for n,k,g in F_))
print('  spread of the seconds, 10 50 90: at third ours %s, MLB %s; the lead\'s at home ours %s, MLB %s'%tuple(' '.join('%.2f'%v for v in np.quantile(q,[.1,.5,.9])) for q in (ts,A.s3,t4,A.s4)))
print('\nTHE MAN ON FIRST: seconds at second on a throw straight there; built ask .583 x .233 = .14, no extra')
m=mlbrows(); R=beh.R[~beh.R.off]; g=m.drop_duplicates('ab')
for st,lb in (('1st & 3rd',4),('1st & 2nd',3),('full, from 1st',4)):
    b=R[(R.st==st)&(R.lead=='made')].merge(g.drop(columns=['y','outs','pos','la','v','kind','frm']),on='ab'); b=b[b.v.notna()&b.arm.notna()].reset_index(drop=True); b['s2']=geo(b,2); b['sl']=geo(b.assign(v=b.vl.fillna(27.5)),lb); p,e,l=fit(b.s2.values-.14,b.go.values,w0=.8); X=np.column_stack([b.sl-b.sl.median(),b.outs==1]).astype(float); p2,e2,l2=fit(b.s2.values-.14,b.go.values,X,w0=.8)
    print(' %s [%d, %d go]; seconds at second 10 50 90 %s'%(st,len(b),b.go.sum(),' '.join('%.2f'%v for v in b.s2.quantile([.1,.5,.9])))); print(say('ask over .14',p,e)); print(say('with the lead\'s seconds, one out',p2,e2,('ask','per s, lead','one out'))+' | better by %.1f'%(l2-l))
    print('    goes of 100 by his seconds: '+' | '.join('%s %.0f [%d]'%(n,100*b.go[k].mean(),k.sum()) for n,a,z in (('<-1',-9,-1),('-1',-1,-.5),('-.5',-.5,0),('0',0,.5),('.5',.5,1),('1',1,1.5),('1.5 up',1.5,9)) for k in [(b.s2>=a)&(b.s2<z)] if k.sum()>4))
