# 7b2u: tries and outs, MLB beside ours, by state.   python3 -I -W ignore cells.py > out/cells.txt     (after mlb658.py and ours658.py)
import pickle,numpy as np,pandas as pd
M=pickle.load(open('/root/w/M.pkl','rb')); O=pickle.load(open('/root/w/O.pkl','rb')); NM,NO=3,4
for D in (M,O):
    q=D['C'][D['C'].base==1].v.quantile([.2,.4,.6,.8]).values; D['q']=q
    D['T']['tr']=1; D['T']=D['T'][D['T'].code.isin(['SB','CS','POCS'])]
def cuts(D,d,v,pitch):
    L=np.select([d.lead<=-4,d.lead<=-2,d.lead==-1,d.lead==0,d.lead==1,d.lead<=3],['a -4 or worse','b -3,-2','c -1','d level','e +1','f +2,+3'],'g +4 or more'); I=np.select([d.inn<=3,d.inn<=6,d.inn<=9],['1-3','4-6','7-9'],'extra')
    r={'all':pd.Series('all',index=d.index),'men on':d.occ.map({1:'1st alone',2:'2nd alone',3:'1st+2nd',4:'3rd alone',5:'1st+3rd',6:'2nd+3rd',7:'full'}),'outs':d.outs.astype(str),'score':pd.Series(L,index=d.index),'innings':pd.Series(I,index=d.index),'pitcher':d.left.map({0:'right',1:'left'}),
     'speed fifth':pd.Series(np.where(v.isna(),'?',np.digitize(v,D['q'])+1),index=d.index).astype(str),'speed ft/s':pd.cut(v,[0,25.5,26.5,27.5,28.5,29.5,40],labels=['a <25.5','b 25.5-26.5','c 26.5-27.5','d 27.5-28.5','e 28.5-29.5','f 29.5+'],right=False).astype(str)}
    r['late, by score']=pd.Series(np.where(d.inn>=7,L,'-'),index=d.index)
    if pitch: r['count']=d.b.astype(str)+'-'+d.s.astype(str); r['full count']=pd.Series(np.where((d.b==3)&(d.s==2),'full, '+d.outs.map({0:'under two',1:'under two',2:'two'}).astype(str)+' out','other'),index=d.index)
    return r
def rate(y,x,S):   # of 100, its error, by season
    n=len(x); p=x.mean() if n else np.nan; e=np.sqrt(max(p*(1-p),1e-9)/max(n,1)); g=x.groupby(y).mean().reindex(S); s=g.std()/len(S)**.5 if S[0]>=651 and g.notna().all() else 0
    return 100*p,100*max(e,s),' '.join('%.1f'%(100*q) for q in g)
SM,SO=(2024,2025,2026),(651,652,653,654); K={}
for base,nm in ((1,'SECOND'),(2,'THIRD'),(3,'HOME')):
    print('\n==== TRIES OF',nm)
    c=[D['C'][D['C'].base==base].reset_index(drop=True) for D in (M,O)]; t=[D['T'][D['T'].base==base].reset_index(drop=True) for D in (M,O)]; p=[]
    for D in (M,O):
        x=D['P']; x=x[(x.occ.values>>(base-1)&1>0)&((base==3)|(x.occ.values>>base&1==0))].reset_index(drop=True); p.append(x)
    cc=[cuts(D,d,d.v,0) for D,d in zip((M,O),c)]; ct=[cuts(D,d,d.v,1) for D,d in zip((M,O),t)]; cp=[cuts(D,d,d['v%d'%base],1) for D,d in zip((M,O),p)]
    print('%-28s | %-46s | %-7s %-15s | %-7s %-6s | %-13s | %s'%('','MLB: chances, tried of 100 (error) by year','ours ch','tried of 100','a season','','of 1000 pitches','out of 100 tries: MLB (error) by year, ours'))
    for k in cp[0]:
        for z in sorted(set(map(str,cp[0][k]))|set(map(str,cp[1][k]))):
            if z in ('-','nan','?'): continue
            row=[]
            if k in cc[0]:
                a=[rate(d.y[m[k]==z],d.tr[m[k]==z],S) for d,m,S in zip(c,cc,(SM,SO))]; n=[(m[k]==z).sum() for m in cc]
            else: a=[(np.nan,np.nan,'')]*2; n=[0,0]
            ti=[(m[k]==z) for m in ct]; N=[ti[0].sum()/NM,ti[1].sum()/NO]; pn=[(m[k]==z).sum() for m in cp]; pr=[1000*(d.onpitch[i].sum())/max(q,1) for d,i,q in zip(t,ti,pn)]
            o=[rate(d.y[i],d.out[i],S) if i.sum() else (np.nan,np.nan,'') for d,i,S in zip(t,ti,(SM,SO))]
            print('%-12s %-15s | %6d %5.2f (%.2f) %-24s | %6d %5.2f (%.2f) | %6.1f %6.1f | %5.2f %5.2f | %5.1f (%.1f) %-16s, %5.1f (%.1f)'%(k,z,n[0],*a[0],n[1],a[1][0],a[1][1],*N,*pr,*o[0],o[1][0],o[1][1]))
            K[base,k,z]=dict(n=n,pn=pn,a=[x[:2] for x in a],N=N,pr=pr,o=[x[:2] for x in o],no=[i.sum() for i in ti])
pickle.dump(K,open('/root/w/K.pkl','wb'))
print('\n==== TWO AT ONCE, a season (a play counted once), and how it ended: nobody out, the lead man out, another out')
for n,D,Y in (('MLB',M,3),('ours',O,4)):
    t=D['T'][D['T'].two==1]; g=t.sort_values('base').groupby(['pa','b','s','occ']); q=pd.DataFrame(dict(o=g.out.max(),lead=g.out.last(),base=g.base.last(),outs=g.outs.first())).reset_index()
    for oc,nm in ((3,'1st+2nd'),(5,'1st+3rd'),(7,'full'),(6,'2nd+3rd')):
        x=q[q.occ==oc]; st=D['C'][(D['C'].occ==oc)].pa.nunique()
        if len(x): print('  %-5s %-8s %6.1f a season, %.2f of 100 plate appearances begun so; nobody out %.1f, somebody out %.1f of 100; by outs %s'%(n,nm,len(x)/Y,100*len(x)/st,100*(x.o==0).mean(),100*x.o.mean(),x.outs.value_counts().sort_index().div(Y).round(1).to_dict()))
print('fifths of speed cut at (MLB, ours):',M['q'].round(1),O['q'].round(1))
t=M['T']; print('\n==== HOW IT BEGAN (MLB), of 100 tries; out of 100 of each'); 
for b in (1,2,3):
    x=t[t.base==b]; w=np.select([x.code=='POCS',x['pick']==1,x.dirt==1,x.wild==1,x.onpitch==0],['picked off first (POCS)','on a throw over, SB or CS','ball in the dirt','wild pitch in the code','no pitch known'],'on a clean pitch')
    for z in sorted(set(w)): i=w==z; print('  base %d %-28s %5.1f (%s)  out %5.1f (%.1f) [%d]'%(b,z,100*i.mean(),' '.join('%.1f'%(100*i[x.y==y].mean()) for y in SM),100*x.out[i].mean(),100*np.sqrt(x.out[i].mean()*(1-x.out[i].mean())/i.sum()),i.sum()))
