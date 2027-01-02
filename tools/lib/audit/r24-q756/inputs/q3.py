# Q3: survivorship. Of ALL low balls (launch under 10) with a runner on third, under 2 out, what share is in the depth table (joined to a tracked start), and does it differ when the infield is in? Counts and shares only.
import numpy as np,pandas as pd
b=pd.read_pickle('/root/w/v756in/bip_mine.pkl'); t=pd.read_pickle('/root/w/v756in/t_mine.pkl')
a=b[(b.home_team!='COL')&~b.bunt&(b.events!='catcher_interf')&b.launch_angle.notna()&(b.launch_angle<10)&b.launch_speed.notna()].copy()
a['outs']=a.outs_when_up; a['diff']=a.fld_score-a.bat_score; a['phi']=np.degrees(np.arctan2(a.hc_x-125.42,198.27-a.hc_y))
a['res']=np.where(a.events.isin(['single','double','triple']),np.where(a.hit_location.between(1,6),'infield hit','hit through'),np.where(a.events=='field_error','error',np.where(a.events=='fielders_choice','all safe',np.where(a.hit_location.between(3,6),'out, infielder',np.where(a.hit_location.between(1,2),'out, pitcher or catcher','out, other')))))
a=a.merge(t[['game_pk','at_bat_number','pos','d','dp','atp']].rename(columns={'pos':'tpos'}),on=['game_pk','at_bat_number'],how='left'); a['T']=a.d.notna(); a['Tm']=a['T']&a.tpos.isin((4,6))
r3=a[(a.occ>=4)&(a.outs<2)]; n0=a[a.occ==0]
print('all low balls, runner on third, under 2 out:',len(r3),'| in the table (any infielder\'s tracked start) %.1f of 100 | as a short or second baseman\'s %.1f'%(100*r3['T'].mean(),100*r3.Tm.mean()))
print('nobody on:',len(n0),'| in the table %.1f of 100 | short or second %.1f'%(100*n0['T'].mean(),100*n0.Tm.mean()))
print('\nA. BY WHAT BECAME OF THE BALL: plays, share in the table (runner on third under 2 out | nobody on)')
for r in ('hit through','infield hit','out, infielder','error','all safe','out, pitcher or catcher','out, other'):
    x=r3[r3.res==r]; y=n0[n0.res==r]; print('  %-24s %5d | %5.1f of 100 in the table || nobody on %6d | %5.1f'%(r,len(x),100*x['T'].mean() if len(x) else 0,len(y),100*y['T'].mean() if len(y) else 0))
# cells that are nearly all in, and nearly all back (from the table itself), open states (third alone; second and third)
a['k']=np.select([a['diff']>2,a['diff']>0,a['diff']==0,a['diff']>-3],[0,1,2,3],4); a['i']=np.select([a.inning<4,a.inning<7],[0,1],2)
o=a[a.occ.isin((4,6))&(a.outs<2)]
IN=o[((o.k==2)|(o.k==3))&(o.i==2)]; BK=o[(o.k==0)]
def cov(nm,x,zone=None):
    if zone is not None: x=x[x.phi.abs()<zone]
    m=x[x.Tm]; h=x.res.isin(['hit through','infield hit'])
    print('  %-46s %5d low balls | hits %5.1f of 100 | in the table as short/second %5.1f (error %.1f) | of the hits %5.1f (%d) | of the rest %5.1f (%d) | table plays: in %5.1f, half %4.1f, back %5.1f; hits among table plays %5.1f'%(nm,len(x),100*h.mean(),100*x.Tm.mean(),100*(x.Tm.mean()*(1-x.Tm.mean())/len(x))**.5,100*x.Tm[h].mean(),h.sum(),100*x.Tm[~h].mean(),(~h).sum(),100*(m.atp=='in').mean(),100*(m.atp=='half').mean(),100*(m.atp=='back').mean(),100*m.res.isin(['hit through','infield hit']).mean()))
print('\nB. THE CLEAN PAIR, third alone or second and third, under 2 out: the score where nearly all are IN against where nearly all are BACK')
for z in (None,30,20):
    print(' written direction within %s degrees of the middle'%z if z else ' all directions')
    cov('level or behind 1-2, 7th on (in)',IN,z); cov('ahead by 3 or more (back)',BK,z); cov('nobody on, under 2 out (back)',a[(a.occ==0)&(a.outs<2)],z)
# regression over cells: low balls in a cell = a_in*n_in + a_half*n_half + a_back*n_back
print('\nC. OVER ALL CELLS (bases group x outs x score x inning): low balls a table play stands for, by where the man stood (written direction within 30 degrees of the middle)')
def reg(x,label,B=400):
    x=x[x.phi.abs()<30].copy(); x['g']=np.where(x.occ.isin((4,6)),0,np.where(x.occ==5,1,2)); x['c']=x.g*1000+x.outs*100+x.k*10+x.i
    G=x.groupby('c'); N=G.size(); n=pd.DataFrame({k:G.apply(lambda v,k=k:(v.Tm&(v.atp==k)).sum()) for k in ('in','half','back')}); 
    def sol(idx):
        X=n.loc[idx].values.astype(float); y=N.loc[idx].values.astype(float); w=1/np.maximum(y,1); return np.linalg.lstsq(X*w[:,None]**.5,y*w**.5,rcond=None)[0]
    s=sol(N.index); rng=np.random.default_rng(7); bs=np.array([sol(rng.choice(N.index,len(N))) for _ in range(B)])
    print('  %s: %d cells, %d low balls, %d table plays | low balls per table play: in %.2f (error %.2f), half way %.2f (%.2f), back %.2f (%.2f) | in against back: ratio %.2f (error %.2f)'%(label,len(N),N.sum(),n.values.sum(),s[0],bs[:,0].std(),s[1],bs[:,1].std(),s[2],bs[:,2].std(),s[0]/s[2],(bs[:,0]/bs[:,2]).std())); return s,n
s,n=reg(a[(a.occ>=4)&(a.outs<2)],'all runner-on-third states')
s2,n2=reg(a[a.occ.isin((4,6))&(a.outs<2)],'third alone; second and third')
# what the in share would be if every table play stood for that many balls
m=t[t.pos.isin((4,6))&(t.occ>=4)&(t.outs<2)]
ST={4:'third alone',6:'second and third',5:'first and third',7:'loaded'}
print('\nD. THE IN SHARE, as the table has it | with each table play weighed by the balls it stands for (C, all states) | by the clean pair\'s ratio')
covin=IN[IN.phi.abs()<30].Tm.mean(); covbk=BK[BK.phi.abs()<30].Tm.mean(); rr=covbk/covin
for o_ in ST:
    for u in (0,1):
        x=m[(m.occ==o_)&(m.outs==u)]; pi,ph,pb=[(x.atp==k).mean() for k in ('in','half','back')]; w=pi*s[0]+ph*s[1]+pb*s[2]; w2=pi*rr+ph*(1+rr)/2+pb
        print('  %-16s %d out | in %5.1f | weighed %5.1f | by the pair (ratio %.2f) %5.1f'%(ST[o_],u,100*pi,100*pi*s[0]/w,rr,100*pi*rr/w2))
# does a table play's chance of being a hit depend on depth: and the same for ALL low balls by the clean pair
print('\nE. HITS of 100 low balls toward the middle (30 degrees), all balls tracked or not: in-cells %.1f (%d) | back-cells %.1f (%d) | difference %.1f. Among table plays only: in %.1f, back %.1f'%(100*IN[IN.phi.abs()<30].res.isin(['hit through','infield hit']).mean(),(IN.phi.abs()<30).sum(),100*BK[BK.phi.abs()<30].res.isin(['hit through','infield hit']).mean(),(BK.phi.abs()<30).sum(),100*(IN[IN.phi.abs()<30].res.isin(['hit through','infield hit']).mean()-BK[BK.phi.abs()<30].res.isin(['hit through','infield hit']).mean()),100*(m[m.atp=='in'].cls=='h').mean(),100*(m[m.atp=='back'].cls=='h').mean()))
print('   all directions: in-cells %.1f (%d) | back-cells %.1f (%d) | nobody on under 2 out %.1f'%(100*IN.res.isin(['hit through','infield hit']).mean(),len(IN),100*BK.res.isin(['hit through','infield hit']).mean(),len(BK),100*a[(a.occ==0)&(a.outs<2)].res.isin(['hit through','infield hit']).mean()))
# tracked rows that never join: is the join itself blind to depth? tracked rows alone on key by start row
A=pd.read_pickle('/root/w/v756in/oaa_mine.pkl'); A=A[A.pos.isin((4,6))&(A.way!='Back')].copy(); A['cls']=np.where(A.hit==1,'h',np.where(A.err==1,'e','o')); key='y mo id pos stand cls mph home'.split(); A['alone']=~A.duplicated(key,keep=False)
j=pd.read_pickle('/root/w/v756in/j_mine.pkl'); A=A.merge(j[key+['game_pk']].drop_duplicates(key),on=key,how='left'); A['jn']=A.game_pk.notna()&A.alone
A['dd']=np.hypot(A.sx+7,A.sy-7); A['c']=np.where(A.dd<118,'in',np.where(A.dd<135,'118 to 135','135 up'))
print('\nF. THE JOIN ITSELF, short and second, all tracked rows (any state): rows, share that joined, by start depth and result')
for c in ('in','118 to 135','135 up'):
    x=A[A.c==c]; print('  %-10s %6d rows | joined %5.1f of 100 | hits: %5d rows, joined %5.1f | outs: %6d rows, joined %5.1f | hits among all tracked rows %5.1f, among joined %5.1f'%(c,len(x),100*x.jn.mean(),(x.cls=='h').sum(),100*x.jn[x.cls=='h'].mean(),(x.cls=='o').sum(),100*x.jn[x.cls=='o'].mean(),100*(x.cls=='h').mean(),100*(x[x.jn].cls=='h').mean()))
