# 7b2r7 part 2: MLB's runner behind the lead on an outfielder's catch, under two out.   python3 -W ignore behind.py > out/behind.txt
import pandas as pd,numpy as np
m=pd.read_pickle('/root/w9/m.pkl'); m=m[(m.y>=2024)&(m.pos>=7)&(m.outs<2)&m.events.isin(['field_out','sac_fly','sac_fly_double_play','double_play'])&~m.bunt&(m.home_team!='COL')&m.occ.isin([3,5,6,7])]
nerr=m[m.err].ab.nunique(); bad=set(m[m.end<0].ab); m=m[~m.err&~m.ab.isin(bad)]; b=m.drop_duplicates('ab').set_index('ab')
E=m.pivot(index='ab',columns='frm',values='end'); O_=m.pivot(index='ab',columns='frm',values='ob'); V=m.pivot(index='ab',columns='frm',values='v')
dbl=b.des.str.contains('doubled off'); R=[]
for occ,lead,beh in ((6,3,2),(7,3,2),(7,2,1),(5,3,1),(3,2,1)):
    i=b.index[(b.occ==occ)]; e=E.loc[i]; x=b.loc[i,['y','pos','outs','inning','diff','far','p','ev','la','des','events','batter']].copy(); x['st']={(6,2):'2nd & 3rd',(7,2):'full, from 2nd',(7,1):'full, from 1st',(5,1):'1st & 3rd',(3,1):'1st & 2nd'}[occ,beh]; L=e[lead]; B=e[beh]
    x['lead']=np.where(L>lead,'made',np.where(L==0,'out','stayed')); x['go']=((B>beh)|((B==0)&(O_.loc[i,beh]>beh)))*1.; x['bout']=((B==0)&(O_.loc[i,beh]>beh))*1.; x['off']=((B==0)&(O_.loc[i,beh]<=beh))|((L==0)&(O_.loc[i,lead]<=lead)); x['lo']=(L==0)&(O_.loc[i,lead]>lead); x['v']=V.loc[i,beh]; x['vl']=V.loc[i,lead]; x['L3']=e[3] if occ==7 else np.nan; R.append(x.reset_index())
R=pd.concat(R,ignore_index=True); ST=['2nd & 3rd','full, from 2nd','full, from 1st','1st & 3rd','1st & 2nd']; er=lambda p,n:np.sqrt(max(p*(1-p),1e-9)/max(1,n))
if __name__=='__main__':
    print('flies %d; with an error, left out %d; a runner unread, left out %d; a runner doubled off, kept apart %d'%(len(b),nerr,len(bad),R[R.off].ab.nunique())); D=R[~R.off]
    print('\nHOW OFTEN THE ONE BEHIND GOES, by what the lead did: of 100 (error) [flies]; his outs of tries')
    for s in ST:
        for l in ('stayed','made','out'):
            x=D[(D.st==s)&(D.lead==l)]; print('  %-15s lead %-6s '%(s,l)+' '.join('%5.1f'%(100*x[x.y==y].go.mean()) for y in (2024,2025,2026))+' | %5.1f (%.1f) [%d] | outs %d of %d'%(100*x.go.mean(),100*er(x.go.mean(),len(x)),len(x),x.bout.sum(),x.go.sum()))
    A=D[D.lead=='made']; cut=lambda c,ed,nm:[(n,(A[c]>=a)&(A[c]<z)) for n,a,z in zip(nm,ed[:-1],ed[1:])]
    T=[('all',[('',A.go>=0)]),('outs',[('none',A.outs==0),('one',A.outs==1)]),('field',[('left',A.pos==7),('center',A.pos==8),('right',A.pos==9)]),('depth',cut('far',[0,260,290,320,350,999],['<260','260-','290-','320-','350 up'])),('his speed',cut('v',[0,26.2,27.1,27.8,28.6,99],['<26.2','26.2-','27.1-','27.8-','28.6 up'])),('inning',cut('inning',[1,4,7,30],['1-3','4-6','7 on'])),('score',cut('diff',[-99,-2,0,1,3,99],['3+ behind','1-2 behind','tied','1-2 ahead','3+ ahead']))]
    T[-1]=('score',cut('diff',[-99,-2,0,1,3,99],['2+ behind','1 behind','tied','1-2 ahead','3+ ahead']))
    print('\nWHERE THE LEAD MADE IT: the one behind goes, 2024 2025 2026 | all (error) [flies]')
    for s in ('2nd & 3rd','full, from 2nd','full, from 1st','1st & 3rd','1st & 2nd'):
        k0=A.st==s; print(' '+s)
        for t,c in T:
            for n,k in c: x=A[k0&k]; print('   %-10s %-10s '%(t,n)+' '.join('%5.1f'%(100*x[x.y==y].go.mean()) for y in (2024,2025,2026))+' | %5.1f (%.1f) [%d]'%(100*x.go.mean(),100*er(x.go.mean(),len(x)),len(x)))
    k0=A.st.isin(ST[:2]); print('\nFROM SECOND, 3rd & full together, field by depth (<260 260- 290- 320- 350 up), then by outs')
    for o in (0,1,None):
        for p,l in ((7,'left'),(8,'center'),(9,'right')): x=[A[k0&(A.pos==p)&k&((A.outs==o)|(o is None))] for n,k in T[3][1]]; print('  %-5s %-7s '%({0:'none',1:'one',None:'both'}[o],l)+' | '.join('%5.1f [%d]'%(100*z.go.mean(),len(z)) for z in x))
    print('\nEVERY PLAY WHERE A RUNNER WAS PUT OUT ADVANCING, by who: words'); x=D[(D.bout>0)|D.lo]
    print(x.groupby(['st',np.where(x.bout>0,'the one behind','the lead')]).size().to_string())
    for _,r in x[x.bout>0].iterrows(): print('  %s outs %d lead %s | %s'%(r.st,r.outs,r.lead,r.des[:210]))
    z=D[D.lo]; print('  lead out advancing: the one behind also went and was safe %d of %d'%(((z.go==1)&(z.bout==0)).sum(),len(z)))
