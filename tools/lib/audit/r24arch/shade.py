# How far MLB's fielders move for a hitter (2025, nobody on, Savant's batter positioning, 30 right- and 30 left-handed hitters of 350+ plate appearances), and whether it follows how much he pulls (state.md 506c).   python3 -I shade.py DIR_OF_JSON
import json,glob,sys,re,collections,numpy as np,pandas as pd
NAME={'3':'1B','4':'2B','5':'3B','6':'SS','7':'LF','8':'CF','9':'RF'}; P=collections.defaultdict(dict); N=collections.defaultdict(dict)
for f in glob.glob(sys.argv[1]+'/*.json'):
    m=re.search(r'(\d+)-([RL])\.json',f); d=json.load(open(f))['positionData'] or []; A=collections.defaultdict(lambda:[0,0.,0.])
    for q in d: # one row a plate appearance and fielder, feet (rounded by Savant)
        if q.get('start_pos_x') not in(None,''): x,y=float(q['start_pos_x']),float(q['start_pos_y']); a=A[NAME.get(str(q['pos_id']),'x')]; a[0]+=1; a[1]+=x; a[2]+=y
    for p,(n,x,y) in A.items():
        if n>=60: P[m.group(2),int(m.group(1))][p]=(np.degrees(np.arctan2(x,y)),np.hypot(x,y)/n,n)
W='batter stand events launch_angle hc_x hc_y inplay bunt'.split()
b=pd.concat([pd.read_csv(f,sep='\t',usecols=W,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-2025-*'))])
for c in W:
    if c not in('stand','events'): b[c]=pd.to_numeric(b[c],errors='coerce').astype(float)
b=b[(b.inplay==1)&(b.bunt!=1)].dropna(subset=['hc_x','launch_angle']); b['pull']=np.degrees(np.arctan2(b.hc_x-125.42,198.27-b.hc_y))*np.where(b.stand=='R',-1,1)
g=b[b.launch_angle<10].groupby(['stand','batter']).pull.mean(); a=b[b.launch_angle.between(10,50)].groupby(['stand','batter']).pull.mean()
print('hitters',len(P),'| degrees: mean (+ right field), hitters apart (one SD); feet: mean, SD; r with how much he pulls his grounders (infield) or air balls (outfield)')
for h in 'RL':
    for p in('LF','CF','RF','3B','SS','2B','1B'):
        r=[(v[p][0],v[p][1],(a if p in('LF','CF','RF') else g).get(k,np.nan)*(-1 if h=='R' else 1)) for k,v in P.items() if k[0]==h and p in v]; r=np.array([x for x in r if np.isfinite(x[2])])
        if len(r)>8: print(h,p,len(r),'%6.1f %4.1f  %5.0f %4.1f  r %+.2f, %.2f degrees a degree'%(r[:,0].mean(),r[:,0].std(ddof=1),r[:,1].mean(),r[:,1].std(ddof=1),np.corrcoef(r[:,0],r[:,2])[0,1],np.polyfit(r[:,2],r[:,0],1)[0]))
