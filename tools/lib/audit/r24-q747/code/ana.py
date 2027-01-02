import json,glob,math,sys
R='/tmp/claude-0/s/436410762147/scratchpad/v747/code/runs/'
d=json.load(open('/home/user/Baseball3/tools/lib/audit/r24-07b2y3d2/arms/y7.json')); B=d['ERR.bases']; SE=d['ERR.steal']
files=sorted(glob.glob(R+'y7m*.json')); print('files',len(files))
draws={}; steal={}; who={}; nb={}
for f in files:
    j=json.load(open(f))
    for k,v in j['draws'].items(): draws[k]=draws.get(k,0)+v
    for k,v in j['steal'].items(): steal[k]=steal.get(k,0)+v
    for k,v in j['who'].items(): who[k]=who.get(k,0)+v
    for k,v in j['nb'].items(): nb[k]=nb.get(k,0)+v
tot=sum(draws.values()); print('draws',tot)
bykind={}; bystate={}
for k,v in draws.items():
    kind,o,s,i=k.split('|'); bykind[kind]=bykind.get(kind,0)+v; bystate[(kind,int(o),int(s))]=bystate.get((kind,int(o),int(s)),{}); bystate[(kind,int(o),int(s))][int(i)]=v
print('by kind',bykind)
# identical-out lists share of draws
same=sum(sum(c.values()) for (k,o,s),c in bystate.items() if B[k][0][s]==B[k][1][s])
print('draws in states whose list ignores the outs: %d of %d (%.1f%%)'%(same,tot,100*same/tot))
two=sum(sum(c.values()) for (k,o,s),c in bystate.items() if o==1); print('two-out draws',two)
same2=sum(sum(c.values()) for (k,o,s),c in bystate.items() if o==1 and B[k][0][s]==B[k][1][s]); print('two-out draws reading a list shared with under two out',same2)
cells=0; p2=0; p3=0; worst=(0,None); chi_tot=0; df_tot=0
print('biggest states: kind out state n  endings  chi2 (df)  worst z')
for key,c in sorted(bystate.items(), key=lambda x:-sum(x[1].values())):
    kind,o,s=key; L=B[kind][o][s]; n=sum(c.values())
    chi=0; wz=0
    for i,e in enumerate(L):
        p=e[0]; x=c.get(i,0); ex=n*p
        if n>=30:
            sd=math.sqrt(n*p*(1-p)) if 0<p<1 else 0
            z=(x-ex)/sd if sd>0 else (0 if x==ex else 99)
            cells+=1; p2+= abs(z)>2; p3+=abs(z)>3
            if abs(z)>abs(wz): wz=z
            if abs(z)>abs(worst[0]): worst=(z,(kind,o,s,i,x,round(ex,1)))
        if ex>0: chi+=(x-ex)**2/ex
    if n>=30: chi_tot+=chi; df_tot+=len(L)-1
    if n>=150: print(' %-8s %d %d n=%4d endings=%d chi2=%.1f (df %d) worst z=%+.2f'%(kind,o,s,n,len(L),chi,len(L)-1,wz))
print('cells in states with n>=30:',cells,'past 2 sd:',p2,'past 3 sd:',p3,'worst',worst,'chi2 total %.1f df %d'%(chi_tot,df_tot))
# impossible index
bad=sum(v for (k,o,s),c in bystate.items() for i,v in c.items() if i>=len(B[k][o][s])); print('draws with index out of list',bad)
# steals
den={0:0,1:0,2:0}; denall={0:0,1:0,2:0}; he=0; dead=0
for k,v in steal.items():
    if k.startswith('den|'):
        _,fr,th,h,live=k.split('|'); cls=2 if fr=='from1' else (1 if th=='third1' else 0)
        denall[cls]+=v
        if h=='handedEarly1': he+=v
        elif live=='live0': dead+=v
        else: den[cls]+=v
print('made steals (lead) by class',denall,'handed-early (no chance)',he,'dead (3 out / walk-off)',dead)
for c in range(3):
    x=steal.get('err-class%d'%c,0); n=den[c]; p=SE['p'][c]; sd=math.sqrt(n*p*(1-p))
    print(' class %d: errors %d of %d eligible = %.2f%% (table %.2f%%) z=%+.2f ; per all made steals %.2f%%'%(c,x,n,100*x/n,100*p,(x-n*p)/sd,100*x/denall[c]))
for base,(cls,) in (('second',((0,1),)),('third',((2,),))):
    t=SE['who'][0 if base=='second' else 1]; n=sum(v for k,v in who.items() if int(k.split('|')[0]) in cls)
    out=[]
    for pos,p in t.items():
        x=sum(v for k,v in who.items() if int(k.split('|')[0]) in cls and k.split('|')[1]==pos); sd=math.sqrt(n*p*(1-p))
        out.append('%s %d (exp %.1f, z %+.2f)'%(pos,x,n*p,(x-n*p)/sd))
    oth=sum(v for k,v in who.items() if int(k.split('|')[0]) in cls and k.split('|')[1] not in t)
    print(' who,',base,'n',n,'; '.join(out),'other',oth)
print(' bases: ',dict(sorted(nb.items())))
n0=sum(v for k,v in nb.items() if k.startswith('0|')); x2=sum(v for k,v in nb.items() if k.startswith('0|n2')); p=SE['alone'][1]
print(' alone: two bases %d of %d (exp %.1f, sd %.1f)'%(x2,n0,n0*p,math.sqrt(n0*p*(1-p))))
n1=sum(v for k,v in nb.items() if k.startswith('1|'))
for i in range(3):
    x=sum(v for k,v in nb.items() if k.startswith('1|n%d'%i)); p=SE['third'][i]; print(' third taken: n=%d: %d of %d (exp %.1f, sd %.1f)'%(i,x,n1,n1*p,math.sqrt(n1*p*(1-p))))
