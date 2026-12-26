# The same MLB ball twice: Savant's own seconds and feet to it (range.pkl) beside our flight and spots in a toss: does the outfielder have MLB's time and way?  By launch and field angle (state.md 521).   SCR=.. python3 pair25.py BALLS TOSS.f32
import sys; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); sys.path.insert(0,'tools/lib/audit/r24-04b25'); from spare import *
B=sys.argv[1]; b=balls(B); r=mlb(); b['i']=b.index; b['a']=np.where(b.stand=='R',-b.pull,b.pull); r['a']=np.degrees(np.arctan2(r.lx,r.ly)); b['out_']=(b.k==0)&(b.events!='field_error')
m=r.merge(b[['game_pk','i','a','la','ev','k','out_','hit_distance_sc','release_speed','pull','stand']].rename(columns={'game_pk':'pk','a':'ba'}),on='pk'); m=m[(m.out==1)==m.out_]; m['da']=(m.a-m.ba).abs(); m['dr']=(m.r-m.hit_distance_sc).abs(); m=m[(m.da<5)&(m.dr<14)&m.la.between(8,65)&(m.k<4)]
m['s']=m.da/2+m.dr/6; m=m.sort_values('s').drop_duplicates('i').drop_duplicates('play').set_index('i'); m['tb']=m.t-53./(m.release_speed*1.4667*.955); m['z']=m.tb-need(m.d,F.side(m)); print('matched',len(m))
t=ours(sys.argv[2],b).drop_duplicates('i').set_index('i'); j=m.join(t[['d','T','z','out','wall','lx','ly','sx','sy','k']],rsuffix='o',how='inner')
j['g']=np.where(j.pull.abs()<12,'middle',np.where(j.pull>0,'pull','other')); j['f']=pd.cut(j.ba,[-45,-34,-20,-7,7,20,34,45],labels=['LF line','left','left-c','center','right-c','right','RF line'])
print('seconds after contact, feet to go, seconds to spare: ours less MLB (mean); caught MLB, ours; balls')
for lo,hi in((8,15),(15,20),(20,25),(25,35),(35,50)):
    for n in('f','g'):
        for k,q in j[j.la.between(lo,hi,inclusive='left')].groupby(n,observed=True): print('  %2d..%-2d %-8s'%(lo,hi,k),'time %+.2f  feet %+5.1f  spare %+.2f  landing %+5.1f ft out | caught %.3f %.3f | %d'%((q['T']-q.tb).mean(),(q.do-q.d).mean(),(q.zo-q.z).mean(),(np.hypot(q.lxo,q.lyo)-q.r).mean(),q.out.mean(),q.outo.mean(),len(q)))
