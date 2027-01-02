# Q2 and Q4: bases loaded, under 2 out, a ground ball an infielder, the pitcher or the catcher had: did the first throw (or step) go home? My own reader of the search files' words (no Retrosheet). Counts and shares only.
import numpy as np,pandas as pd
b=pd.read_pickle('/root/w/v756in/bip_mine.pkl'); t=pd.read_pickle('/root/w/v756in/t_mine.pkl')
q=b[(b.home_team!='COL')&~b.bunt&(b.events!='catcher_interf')&b.launch_angle.notna()&(b.launch_angle<10)&(b.occ==7)&(b.outs_when_up<2)&b.hit_location.between(1,6)].copy()
print('loaded, under 2 out, launch under 10, fielded by 1 to 6, no bunt, not Denver:',len(q),'| bb_type',q.bb_type.value_counts().to_dict(),'| words say in the air',q.air_w.sum())
q=q[(q.bb_type=='ground_ball')].copy(); q['pos']=q.hit_location.astype(int); q['outs']=q.outs_when_up; q['ev']=q.launch_speed; q['diff']=q.fld_score-q.bat_score
print('ground balls by Savant\'s own type:',len(q),q.groupby('y').size().to_dict(),'| fumbles (fielding error)',(q.terr=='f').sum(),'| throwing errors',(q.terr=='t').sum(),'(base named by the words:',((q.terr=='t')&(q.to>0)).sum(),') | who by the words differs from hit_location',((q.fw!=q.pos)&(q.fw>0)).sum(),'| words name nobody',(q.fw==0).sum())
print('first act, all: ',q.to.value_counts().sort_index().to_dict(),'(4 home, 3, 2, 1, 0 hit or fumble, -1 all safe, -2 wild throw, base not said)')
print('runner out at home (words):',q.hout.sum(),'| of them first act home',((q.hout==1)&(q.to==4)).sum(),'| first act home, nobody out at home',((q.hout==0)&(q.to==4)).sum())
q=q[q.terr!='f'].copy(); q['hm']=(q.to==4)*1
q=q.merge(t[['game_pk','at_bat_number','pos','d','dp','atp','under','cls']].rename(columns={'pos':'tpos'}),on=['game_pk','at_bat_number'],how='left')
print('with a tracked start:',q.d.notna().sum(),'| tracked man is not the one with the ball (dropped from the depth cells)',(q.d.notna()&(q.tpos!=q.pos)).sum())
q.loc[q.tpos!=q.pos,['d','dp','atp']]=np.nan
q.to_pickle('/root/w/v756in/L_mine.pkl')
N={1:'pitcher',2:'catcher',3:'first',4:'second',5:'third',6:'short'}
def row(n,x):
    k=len(x); h=x.hm.sum(); w=(x.to==-1).sum(); p=h/k if k else float('nan')
    print('  %-44s %4d plays | home first %3d = %5.1f of 100 (error %.1f) | all safe %2d | with .44 of the all-safe %5.1f %s'%(n,k,h,100*p,100*(p*(1-p)/k)**.5 if k else 0,w,100*(h+.44*w)/k if k else 0,'  << UNDER 30' if k<30 else ''))
for u in (0,1):
    a=q[q.outs==u]; print('\n%d OUT'%u); row('all',a)
    for y in (2024,2025,2026): row('  %d'%y,a[a.y==y])
    for p in N: row('  '+N[p],a[a.pos==p])
    row('  pitcher and catcher',a[a.pos<3])
    m=a[a.pos.isin((4,6))]
    for c in ('in','half','back'): row('  short or second, %s (packet rule)'%c,m[m.atp==c])
    row('  short or second, half way mine (118 to 135 ft)',m[(m.d>=118)&(m.d<135)]); row('  short or second, 135 ft and deeper',m[m.d>=135]); row('  short or second, no start',m[m.d.isna()])
    for p in (6,4):
        for c in ('in','half','back'): row('    %s, %s'%(N[p],c),a[(a.pos==p)&(a.atp==c)])
    f=a[a.pos==3]; row('  first, under 97 ft',f[f.dp<97]); row('  first, 97 ft and deeper',f[f.dp>=97]); row('  first, no start',f[f.d.isna()])
    h=a[a.pos==5]; row('  third, under 90 ft',h[h.dp<90]); row('  third, 90 to 105 ft',h[(h.dp>=90)&(h.dp<105)]); row('  third, under 105 ft',h[h.dp<105]); row('  third, 105 ft and deeper',h[h.dp>=105]); row('  third, no start',h[h.d.isna()])
    row('  first or third in (first under 97, third under 105)',a[((a.pos==3)&(a.dp<97))|((a.pos==5)&(a.dp<105))])
# the packet's adjusted numbers by its own formula, from my counts
print('\nTHE LEVER\'S NUMBERS by the packet\'s formula from my counts (the .44 of the all-safe choices put with those who are in)')
mid=t[t.pos.isin((4,6))&(t.occ==7)&(t.outs<2)]
for u in (0,1):
    z=q[q.outs==u]; W=mid[mid.outs==u]; Pin=(W.atp=='in').mean(); Pih=(W.atp!='back').mean()
    x=z[z.pos.isin((4,6))]; f=.44*(x.to==-1).sum()/(Pin*len(x)); r=[x[x.atp==c].hm.mean() for c in ('back','half','in')]; print('  %d out short/second: back %.3f half %.3f in %.3f -> in with the all-safe %.3f (f %.3f)'%(u,r[0],r[1],r[2],r[2]*(1-f)+f,f))
    cor=z[z.pos.isin((3,5))&z.d.notna()].copy(); cor['c']=np.where(cor.pos==3,cor.dp<97,cor.dp<105)
    for p in (3,5):
        xx=cor[cor.pos==p]; a_=xx[xx.c]; pooled=len(a_)<29; a_=a_ if not pooled else cor[cor.c]; bk=xx[~xx.c]; al=z[z.pos==p]; f=.44*(al.to==-1).sum()/(Pih*len(al)); i=a_.hm.mean()*(1-f)+f
        print('  %d out %s: back %.3f (%d plays) | in raw %.3f (%d plays%s) -> with the all-safe %.3f'%(u,N[p],bk.hm.mean(),len(bk),a_.hm.mean(),len(a_),', pooled with the other corner' if pooled else '',i))
    x=z[z.pos<3]; print('  %d out pitcher and catcher: %.3f (%d plays)'%(u,(x.hm.sum()+.44*(x.to==-1).sum())/len(x),len(x)))
