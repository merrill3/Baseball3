# 7b2o part 2: whole shapes, where a rate plainly hangs on something. python3 -I -W ignore shapes.py > out/shapes.txt   (after extract.py, retro.py, ours.py; ours' pitches from /root/w/r637/hbf-SEED)
import pandas as pd,numpy as np,re,glob,importlib.util as iu,os
H=os.path.dirname(os.path.abspath(__file__))
def mod(n):
    s=iu.spec_from_file_location(n,H+'/'+n+'.py'); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
KD,RK=mod('kinds'),mod('retro_kinds'); x=pd.read_pickle('/root/w/x.pkl'); K=KD.kinds(x); R=pd.read_pickle('/root/w/o.pkl'); G=x.game_pk.nunique(); GO=(R.e=='end').sum(); f,fo=2430/G,2430/GO; e=x.events.fillna(''); GY=x.groupby('y').game_pk.nunique()
OC=['none','1st','2nd','1st 2nd','3rd','1st 3rd','2nd 3rd','full']; o=x.outs_when_up
def tab(m,base,lab,per=1000):
    a=pd.crosstab(x.occ[base],o[base],values=m[base],aggfunc='mean').mul(per).round(1); a.index=[OC[i] for i in a.index]; print('\n'+lab); print(a.to_string())
al=pd.Series(True,index=x.index); bunt=x.t.str.contains(r'\bbunt'); 
print('bunts a league-season by year:'); b=pd.DataFrame({'all':bunt,'sacrifice':K['sacrifice bunt'],'hit':K['bunt hit'],'out':K['bunt, an out, no sacrifice'],'foul, strike three':K['strikeout on a foul bunt'],'error or choice':bunt&~K['sacrifice bunt']&~K['bunt hit']&~K['bunt, an out, no sacrifice']&~K['strikeout on a foul bunt']}); print(b.groupby(x.y).sum().div(GY,axis=0).mul(2430).round(0).to_string())
tab(bunt,al,'bunts ended the at bat, of 1,000 plate appearances, by bases and outs'); tab(bunt,x.inning>9,'the same, extra innings')
print('\nby inning, of 1,000:',(bunt.groupby(x.inning.clip(upper=10)).mean()*1000).round(1).to_dict()); z=x[bunt&x.w.notna()]; print('price a bunt by bases, none out:',z[z.outs_when_up==0].groupby('occ').w.agg(['mean','size']).round(3).rename(index=lambda i:OC[i]).to_dict('index'))
tab(e=='intent_walk',al,'intentional walks, of 1,000')
pop=e.isin(['field_out','double_play'])&x.t.str.contains(r'pops out|flies out')&x.t.str.contains(r'<(?:P|C|1B|2B|3B|SS)>')&~x.t.str.contains('foul terr'); el=pop&(o<2)&x.occ.isin([3,7]); print('\ninfield fly: called on %d of %d fair pops caught by an infielder with first and second taken and under two out (%.0f of 100); words outside that state %d'%((el&K['infield fly']).sum(),el.sum(),100*K['infield fly'][el].mean(),(K['infield fly']&~el).sum()))
op=(R.c==1)&R.fd.isin(['P','C','1B','2B','3B','SS'])&R.bb.isin(['popup','fly'])&(R.outs<2)&R.occ.isin([3,7]); print('ours: such catches a league-season %.0f (MLB %.0f)'%(op.sum()*fo,el.sum()*f))
print('\ndeflected hits by who touched it, a league-season:',(x.t[K['deflected, a hit']].str.extract(r'deflected by <(\w+)>')[0].value_counts()*f).round(0).to_dict()); d=K['deflected, a hit']; print('by hit:',(e[d].value_counts()*f).round(0).to_dict())
ip=x.launch_speed.notna()&x.bb_type.isin(['ground_ball','line_drive']); ev=pd.cut(x.launch_speed,[0,70,80,90,95,100,105,130]); print('of 1,000 balls by exit speed'); print(pd.DataFrame({'grounder, deflected hit':d[ip&(x.bb_type=='ground_ball')].groupby(ev).mean()*1000,'liner, deflected hit':d[ip&(x.bb_type=='line_drive')].groupby(ev).mean()*1000,'grounder, out by two':K['deflected, an out by two fielders'][ip&(x.bb_type=='ground_ball')].groupby(ev).mean()*1000}).round(1).to_string())
r=R[R.x.notna()]; oe=pd.Series([q['ev'] for q in r.x],index=r.index); ce=pd.cut(oe,[0,70,80,90,95,100,105,130]); print('ours, knocked down, of 1,000'); print(pd.DataFrame({'grounder':(r.kn==1)[r.bb=='ground'].groupby(ce).mean()*1000,'liner':(r.kn==1)[r.bb=='line'].groupby(ce).mean()*1000}).round(1).to_string()); print('ours by who',(r.fd[r.kn==1].value_counts()*fo).round(0).to_dict())
x['f1']=x.t.str.extract(r'<(\w+)>')[0]; print('\nbatter out trying for more, of 1,000 of his hits by field (MLB; ours has none)')
for h in ('single','double','triple'): 
    m=e.eq(h)&x.f1.isin(['LF','CF','RF']); print('  ',h,(K['batter out trying for more on his hit'][m].groupby(x.f1).mean()*1000).round(1).to_dict(),'at',x.aB[m&K['batter out trying for more on his hit']].value_counts().to_dict())
s=e.eq('single')&x.f1.isin(['LF','CF','RF'])&(x.occ>0); print('\nbatter ends on second on an outfield single with a man on, of 100'); so=(R.code=='1B')&R.fd.isin(['LF','CF','RF'])&(R.occ>0)
for y in sorted(x.y.unique()): print('  ',y,round(100*K['batter takes second on the throw'][s&(x.y==y)].mean(),1))
q=(R.bt==2)&R.err.isna(); print('   by bases, MLB',{OC[i]:v for i,v in (100*K['batter takes second on the throw'][s].groupby(x.occ).mean()).round(1).items()}); print('   ours',{OC[i]:v for i,v in (100*q[so].groupby(R.occ).mean()).round(1).items()})
print('\nground-rule doubles, of 100 doubles by park (three years):'); m=e.eq('double')|K['ground-rule double']; print((100*K['ground-rule double'][m].groupby(x.home_team).mean()).round(0).astype(int).sort_values().to_dict())
rv=x.t.str.extract(r'(?:challenged|reviewed) \(([^)]*)\)')[0]; print('\nreviews by kind, a league-season: turned / all'); print(pd.DataFrame({'turned':K['review, call turned'].groupby(rv).sum()*f,'all':rv.groupby(rv).size()*f}).round(0).sort_values('all',ascending=False).head(14).to_string()); print('turned by year',{y:round(K['review, call turned'][x.y==y].sum()*2430/GY[y]) for y in GY.index})
T=RK.load(); Q=RK.kinds(T); po=Q['picked off, out, by the pitcher']|Q['picked off, out, by the catcher']|Q['picked off while breaking for the next base, out']; bs=T.ev.str.extract(r'PO(?:CS)?([123H])')[0]; print('\npicked off and out, by base (codes; POCS2 is the man on first):',(bs[po].value_counts()*2430/T.gid.nunique()).round(0).to_dict(),'by outs',(T.outs[po].value_counts()*2430/T.gid.nunique()).round(0).to_dict())
# wild pitches: is it where the pitches go, or the chance?
C=['plate_x','plate_z','on_1b','on_2b','on_3b','balls','strikes','description','events']
import gzip
M=pd.concat([pd.read_csv(g,usecols=C,low_memory=False) for g in sorted(glob.glob('/root/w/all/p-202[456]-0[567]-*.csv'))]); O=pd.concat([pd.read_csv(g,sep='\t',usecols=C,low_memory=False) for g in sorted(glob.glob('/root/w/r637/hbf-62[34]/pitches-*.tsv.gz'))])
gr=np.array([[.11692,.13666,.16726,.22300,.31381],[.02658,.03769,.05384,.07034,.13998],[.00095,.00552,.01987,.05338,.12841],[0,0,.004,.02354,.08484],[.00328,.00211,.00502,.0201,.09042]])
print('\npitches with a man on that a wild pitch could come from (balls and strikes that end nothing), and what the game\'s own grid makes of where they go')
for n,D in (('MLB',M),('ours',O)):
    D=D[(D.on_1b.notna()|D.on_2b.notna()|D.on_3b.notna())&D.events.isna()&D.description.isin(['ball','blocked_ball','called_strike','swinging_strike','swinging_strike_blocked'])&D.plate_x.notna()]; dz=D.plate_z-1.7208; w=D.plate_x.abs()-.8333
    i=np.searchsorted([-1.5,-1,-.5,0],dz,side='right'); j=np.searchsorted([0,.5,1,1.5],w,side='right'); core=(D.plate_x.abs()<=1)&D.plate_z.between(1.5,3.5); p=np.where(core,0,gr[i,j]); print('  %-5s pitches %d, grid sum a pitch %.5f, by depth row (share of 1,000)'%(n,len(D),p.mean()),(1000*np.bincount(i,minlength=5)/len(D)).round(0).tolist(),'by width',(1000*np.bincount(j,minlength=5)/len(D)).round(0).tolist(),'chance from each row',[round(1000*p[i==k].sum()/len(D),2) for k in range(5)])
