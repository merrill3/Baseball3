# The architect's test of a cause for 561's +.42 s on a throw home (561a): does the defense let the run score to hold other runners?
# Savant's running plays (third to home and second to third on a caught fly; second to home on a single), joined to the pitch files for the bases
# and the fly's distance. If a runner tagging from third goes and is safe more often at the same depth when others are on base, part of the
# "slow throw home" is a throw that was never made.
import pandas as pd,numpy as np,glob
B=pd.read_pickle('/root/w/brall.pkl')
P=[]
for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-20*.tsv.gz')):
    p=pd.read_csv(f,sep='\t',usecols=['game_date','game_pk','at_bat_number','batter','events','outs_when_up','on_1b','on_2b','on_3b','hit_distance_sc','hc_x','hc_y','bb_type','launch_angle','launch_speed'],low_memory=False)
    P.append(p[p.events.notna()&p.bb_type.notna()])
P=pd.concat(P); P['game_date']=P.game_date.astype(str).str[:10]; B['game_date']=B.game_date.astype(str).str[:10]
for c in ('hc_x','hc_y','hit_distance_sc','outs_when_up'): P[c]=pd.to_numeric(P[c],errors='coerce').astype(float)
P['ang']=np.degrees(np.arctan2(P.hc_x-125.42,198.27-P.hc_y)); P['field']=np.where(P.ang<-15,'left',np.where(P.ang>15,'right','center'))
def join(sit,ev,base):  # brall's "batter" is the runner: joined on the day and on who stood on that base; kept where one play only fits
    b=B[B.sit.isin(sit)]; p=P[P.events.isin(ev)&P[base].notna()].copy(); p['batter']=p[base].astype(float).astype(int)
    k=['game_date','batter']; pc=p.groupby(k).size().rename('np').reset_index(); bc=b.groupby(k).size().rename('nb').reset_index()
    m=b.merge(pc,on=k).merge(bc,on=k); m=m[(m.np==1)&(m.nb==1)].merge(p.drop(columns=[]),on=k).reset_index(drop=True); return m,len(b)
def show(name,m,by,cuts,col='hit_distance_sc'):
    print(name)
    for lo,hi in cuts:
        s=[]
        for lab,w in by:
            e=m[w.reindex(m.index).fillna(False)&(m[col]>=lo)&(m[col]<hi)]; n=len(e); t=e.att.sum(); o=(e.res=='Out').sum()
            se=(t/max(n,1)*(1-t/max(n,1))/max(n,1))**.5; s.append('%s: %4d plays, %3.0f tried (%.0f), %4.1f out of 100 tries (%d)'%(lab,n,100*t/max(n,1),100*se,100*o/max(t,1),o))
        print('  %3d to %3d ft | '%(lo,hi)+' | '.join(s))
m,n=join(['Runner 3B, Fly Out, First out','Runner 3B, Fly Out, Second out'],['field_out','sac_fly','sac_fly_double_play','double_play'],'on_3b'); print('third to home on a caught fly: %d of %d joined'%(len(m),n))
alone=m.on_1b.isna()&m.on_2b.isna(); o1=m.on_1b.notna()&m.on_2b.isna(); o2=m.on_2b.notna()
cuts=[(150,220),(220,250),(250,280),(280,310),(310,420)]
show(' all outs',m,[('third only',alone),('first too',o1),('second too',o2)],cuts)
for out in (0,1): show(' %d out'%out,m[m.outs_when_up==out],[('third only',alone),('others on',~alone)],cuts)
for f in ('left','center','right'): show(' '+f,m[m.field==f],[('third only',alone),('others on',~alone)],cuts)
m,n=join(['Runner 2B, Hold 3B / Go HP, <2 outs','Runner 2B, Hold 3B / Go HP, =2 outs'],['single'],'on_2b'); print('second to home on a single: %d of %d joined'%(len(m),n))
a2=m.on_1b.isna()&m.on_3b.isna()
for out in (0,1,2): show(' %d out'%out,m[m.outs_when_up==out],[('second only',a2),('first too',m.on_1b.notna()),('third too, not first',m.on_3b.notna()&m.on_1b.isna())],[(0,150),(150,200),(200,250),(250,400)])
