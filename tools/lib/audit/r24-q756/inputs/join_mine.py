# my own join of the tracked plays to the search files. One play must answer to one on my key. Counts only.
import numpy as np,pandas as pd,sys
a=pd.read_pickle('/root/w/v756in/oaa_mine.pkl'); a=a[a.pos.between(3,6)].copy()
b=pd.read_pickle('/root/w/v756in/bip_mine.pkl')
a['cls']=np.where(a.hit==1,'h',np.where(a.err==1,'e',np.where(a.out==1,'o','x')))
b['cls']=np.where(b.events.isin(['single','double','triple']),'h',np.where(b.events=='field_error','e','o'))
b['home']=(b.inning_topbot=='Top')*1
print('tracked infield rows',len(a),'| way Back',(a.way=='Back').sum(),'| way None',a.way.isna().sum(),'| by class',a.cls.value_counts().to_dict())
bb=b[~b.bunt&b.launch_speed.notna()&(b.events!='catcher_interf')]
LA=float(sys.argv[1]) if len(sys.argv)>1 else 15
def cands(rnd):
    L=[]
    for p in (3,4,5,6):
        q=bb[(bb.launch_angle<LA)&((bb.cls=='h')|(bb.hit_location==p))][['game_pk','at_bat_number','y','mo','stand','cls','home','launch_speed','fielder_%d'%p]].rename(columns={'fielder_%d'%p:'id'}); q['pos']=p; L.append(q)
    q=pd.concat(L); q['mph']=rnd(q.launch_speed); return q
key='y mo id pos stand cls mph home'.split()
u=lambda d:d[~d.duplicated(key,keep=False)]
A=a[a.way!='Back']   # the packet leaves out balls the man went back for; I keep that to compare, and count them
for nm,rnd in (('half up',lambda v:np.floor(v+.5)),('half even',lambda v:np.round(v)),('floor',lambda v:np.floor(v))):
    q=cands(rnd); j=u(A).merge(u(q),on=key)
    print('rounding %-9s: tracked (not back) %d, alone on key %d, search rows alone %d of %d, joined %d (%.1f of 100 tracked) | by class %s'%(nm,len(A),len(u(A)),len(u(q)),len(q),len(j),100*len(j)/len(A),j.cls.value_counts().to_dict()))
q=cands(lambda v:np.floor(v+.5)); j=u(A).merge(u(q),on=key)
# with the Back rows kept too
j2=u(a).merge(u(q),on=key); print('with balls they went back for kept: joined',len(j2))
j=j.merge(b[['game_pk','at_bat_number','hc_x','hc_y','launch_angle','hit_location','events','bb_type']],on=['game_pk','at_bat_number'])
# direction check: tracked place (cell centre, x+7, y-7) against the search files' written place
j['tp']=np.degrees(np.arctan2(j.ix+7,j.iy-7)); j['wp']=np.degrees(np.arctan2((j.hc_x-125.42),(198.27-j.hc_y)))
d=(j.tp-j.wp)
for c in 'oeh':
    x=d[(j.cls==c)&j.wp.notna()]; print('class %s: n %d, tracked less written direction: mean %.1f, sd %.1f, |diff|>15 deg %.1f of 100, >25 deg %.1f of 100 | correlation %.3f'%(c,len(x),x.mean(),x.std(),100*(x.abs()>15).mean(),100*(x.abs()>25).mean(),j.tp[x.index].corr(j.wp[x.index])))
j['dd']=d; j['n']=j.groupby(['game_pk','at_bat_number']).pos.transform('size'); print('plays with two tracked men',(j.n>1).sum())
j.drop(columns=['file']).to_pickle('/root/w/v756in/j_mine.pkl'); print('saved',len(j))
# compare with the packet's join file on disk (counts only)
try:
    p=pd.read_pickle('/root/w/j.pkl'); print('packet join rows',len(p)); m=j.merge(p[['game_pk','at_bat_number','pos','sx','sy']],on=['game_pk','at_bat_number','pos'],how='outer',suffixes=('','_p'),indicator=True); print('mine against the packet file on disk (its date may differ from the packet):',m._merge.value_counts().to_dict(),'| same start where both %.4f'%((m.sx==m.sx_p)&(m.sy==m.sy_p))[m._merge=='both'].mean())
except Exception as e: print('no packet join',e)
