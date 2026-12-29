# 7b2h9 part 2: Session 20's yardstick for BALL.adapt read again: infield hits of 100 balls in play by batter-season (FanGraphs' way: as named by hit_location, every ball in play), by sprint speed; and the same from the bench (its low balls; the rest of each batter's balls in play counted as no infield hit). Then errors by kind, and where infield hits are picked up.   python3 -I -W ignore yard9.py w0 a35 a0   -> out/yard.txt
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib9 import *
b=pd.read_pickle('/root/w/bb.pkl').reset_index(); b=b[~b.bunt&(b.home_team!='COL')&b.launch_speed.notna()]; N=b.groupby(['y','batter']).size().rename('n').reset_index(); sp=Q[['y','batter','v','runs']].drop_duplicates(['y','batter'])
def yard(d,c,nm,m=170):
    g=N.merge(sp,on=['y','batter']).merge(d.groupby(['y','batter'])[c].sum().rename('h').reset_index(),on=['y','batter'],how='left').fillna({'h':0}); g=g[(g.n>=m)&g.v.notna()]; g['r']=100*g.h/g.n
    for y in (YS,)+tuple((k,) for k in YS): z=g[g.y.isin(y)]; p,cv=np.polyfit(z.v,z.r,1,w=np.sqrt(z.n),cov=True); print('%-26s %-6s seasons %4d | under 26: %.2f  26-27: %.2f  27-28: %.2f  28-29: %.2f  29 up: %.2f | slope %.2f (%.2f) | players 10 25 50 75 90: %s'%(nm,'all' if len(y)>1 else y[0],len(z),*[100*k.h.sum()/k.n.sum() for k in (z[z.v<26],z[(z.v>=26)&(z.v<27)],z[(z.v>=27)&(z.v<28)],z[(z.v>=28)&(z.v<29)],z[z.v>=29])],p[0],cv[0,0]**.5,pc(z.r,'%.1f')))
print('## Infield hits of 100 balls in play, batter-seasons of 170 or more (Session 20 read 2.1 under 26 ft/s, 2.5 at 27-28, 3.6 at 29 up, +.34 a ft/s)')
m=real(); m['nam']=((m.hit==1)&(m.pos<=6))*1; yard(m,'nam','MLB as named'); yard(m,'inh','MLB like for like')
S={}
for a in sys.argv[1:]: S[a]=toss(a); yard(S[a],'inh','ours '+a)
print('\n## MLB errors by kind, slope on speed (one kind of ball); of 100 low balls')
def one(f): d=pd.read_csv(f,low_memory=False,usecols=['game_pk','at_bat_number','des']); d['ab']=d.game_pk*1000+d.at_bat_number; d['thr']=d.des.fillna('').str.contains('throwing error'); d['fld']=d.des.fillna('').str.contains('fielding error'); d['mis']=d.des.fillna('').str.contains('missed catch error'); return d[['ab','thr','fld','mis']]
t=pd.concat([one(f) for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))]).drop_duplicates('ab'); m=m.merge(t,on='ab',how='left')
for c in ('thr','fld','mis'): m['e_'+c]=((m.err==1)&m[c])*1
m['sthr']=((m.inh==1)&m.thr)*1; resid(m,('e_thr','e_fld','e_mis','sthr'))
for c in ('e_thr','e_fld','e_mis','sthr'): print(c,'%.2f'%(100*m[c].mean()),'slope',sl(m,c),'by year',*[sl(m[m.y==y],c) for y in YS])
print('\n## Where infield hits are picked up, feet from home (1B 2B 3B SS): share of 100 infield hits, and the slope of each in hits of 100 low balls')
for n,d in [('MLB',m)]+list(S.items()):
    k=d.pos.between(3,6)&(d.trk if n=='MLB' else True); r=np.hypot(d.x,d.yy); d['r']=r; C=((0,60),(60,90),(90,110),(110,125),(125,140),(140,155),(155,400)); 
    for i,c in enumerate(C): d['z%d'%i]=((d.inh==1)&k&(r>=c[0])&(r<c[1]))*1; d['o%d'%i]=((d.hit==0)&k&(r>=c[0])&(r<c[1]))*1
    resid(d,tuple('z%d'%i for i in range(7))); t=sum(d['z%d'%i].sum() for i in range(7)); print(n,'| feet 10 25 50 75 90 of hits',pc(r[k&(d.inh==1)]),'of outs',pc(r[k&(d.hit==0)&(d.err==0)]),'\n  ',' | '.join('%d-%d: %.0f, %.2f, slope %s, hits of 100 there %.0f'%(*c,100*d['z%d'%i].sum()/t,100*d['z%d'%i].mean(),sl(d,'z%d'%i),100*d['z%d'%i].sum()/max(1,d['z%d'%i].sum()+d['o%d'%i].sum())) for i,c in enumerate(C)))
