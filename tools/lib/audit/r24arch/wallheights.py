# MLB's fences from Savant (5 distances and heights a park, 2024 to 2026), and hits on hard flies that stay in by the wall behind them (state.md 520f).   python3 -I wallheights.py DIR_OF_PAGES OUT.json
import json,re,sys,numpy as np,pandas as pd,glob
K=['lf_line','lf_gap','cf','rf_gap','rf_line']; A={'D-backs':'AZ','Athletics':'ATH','Braves':'ATL','Orioles':'BAL','Red Sox':'BOS','Cubs':'CHC','Reds':'CIN','Guardians':'CLE','Rockies':'COL','White Sox':'CWS','Tigers':'DET','Astros':'HOU','Royals':'KC','Angels':'LAA','Dodgers':'LAD','Marlins':'MIA','Brewers':'MIL','Twins':'MIN','Mets':'NYM','Yankees':'NYY','Phillies':'PHI','Pirates':'PIT','Padres':'SD','Mariners':'SEA','Giants':'SF','Cardinals':'STL','Rays':'TB','Rangers':'TEX','Blue Jays':'TOR','Nationals':'WSH'}
W={}
for y in (2024,2025,2026):
    s=open('%s/d%d.html'%(sys.argv[1],y),encoding='utf8').read(); d=json.JSONDecoder().raw_decode(s[re.search(r'var data = ',s).end():])[0]; print(y,len(d),'rows; seasons',sorted({r['season_id'] for r in d}),[r['name_display_club'] for r in d if r['name_display_club'] not in A])
    for r in d:
        c=A.get(r['name_display_club'])
        if c and r['season_id']==y: W['%s %d'%(c,y)]={'park':r['venue_name_short'],'d':[round(float(r['distance_'+k]),1) for k in K],'h':[round(float(r['height_'+k]),1) for k in K],'top':r['height_highest'],'area':round(float(r['fence_area']))}
json.dump(W,open(sys.argv[2],'w'),indent=0); print(len(W),'club seasons')
for c in sorted(set(A.values())): print(c,' | '.join('%d: %s'%(y,' '.join('%.0f/%.0f'%q for q in zip(W['%s %d'%(c,y)]['d'],W['%s %d'%(c,y)]['h']))) for y in (2024,2025,2026) if '%s %d'%(c,y) in W and (y==2024 or '%s %d'%(c,y-1) not in W or W['%s %d'%(c,y)]['d']!=W['%s %d'%(c,y-1)]['d'] or W['%s %d'%(c,y)]['h']!=W['%s %d'%(c,y-1)]['h'])))
C='events launch_speed launch_angle hc_x hc_y hit_distance_sc inplay bunt stand home_team'.split(); D=[]
for y in (2024,2025,2026): q=pd.concat([pd.read_csv(p,sep='\t',usecols=C,low_memory=False) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]); q['k']=q.home_team+' %d'%y; D.append(q)
d=pd.concat(D); d=d[(d.inplay==1)&(d.bunt!=1)]
for c in ('launch_speed','launch_angle','hc_x','hc_y'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d['a']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d=d[(d.launch_speed>=95)&d.launch_angle.between(25,50)&d.a.abs().le(45)&(d.events!='home_run')&d.k.isin(W)].copy(); d['hit']=d.events.isin(['single','double','triple'])
X=[-45,-22.5,0,22.5,45]; near=lambda r:W[r.k]['h'][int(np.argmin([abs(r.a-x) for x in X]))]; g=d.groupby('k'); d['wh']=0.; d['wd']=0.
for k,i in g.groups.items(): a=d.loc[i,'a'].values if d.index.is_unique else None
d=d.reset_index(drop=True)
for k,i in d.groupby('k').groups.items(): a=d.loc[i,'a'].values; j=np.abs(a[:,None]-np.array(X)).argmin(1); d.loc[i,'wh']=np.array(W[k]['h'])[j]; d.loc[i,'wd']=np.interp(a,X,W[k]['d'])
L=[25,30,35,40,50.01]
print('hits when it stays in, by the wall at the nearest of the five points; launch 25 30 35 40-50')
for lo,hi in ((0,7),(7,8.3),(8.3,9.5),(9.5,11),(11,14),(14,18),(18,26),(26,40),(6,12.01)): q=d[d.wh.between(lo,hi,inclusive='left')]; print('  wall %4.1f-%4.1f ft n %6d all %.3f |'%(lo,hi,len(q),q.hit.mean()),' '.join('%.3f (%d)'%(v.hit.mean(),len(v)) for v in (q[q.launch_angle.between(x,y,inclusive='left')] for x,y in zip(L[:-1],L[1:]))))
q=d[(d.wh<12.01)&(d.home_team!='COL')]; print('  under 12 ft, not Denver: all %.4f'%q.hit.mean(),' '.join('%.3f'%q[q.launch_angle.between(x,y,inclusive='left')].hit.mean() for x,y in zip(L[:-1],L[1:])))
for lo,hi in ((300,335),(335,355),(355,375),(375,395),(395,430)): v=q[q.wd.between(lo,hi)]; print('     fence %d-%d ft: %.3f (%d)'%(lo,hi,v.hit.mean(),len(v)),' '.join('%.3f'%v[v.launch_angle.between(x,y,inclusive='left')].hit.mean() for x,y in zip(L[:-1],L[1:])))
