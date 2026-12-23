# Do flat pitches also end up in worse places? MLB, by pitch type: each pitcher-season-type with 200+ pitches; each pitch's break along the type's
# quality line (r21f-targets.json; ST on the slider's) less its own mean, in tenths; the flattest tenth beside the sharpest and the middle.
# python3 -I hangloc.py CACHE_DIR YEARS    (one process a cache; prints a line a type)
import pandas as pd,numpy as np,glob,json,sys
R='/home/user/Baseball3/tools/lib/audit/r21f-targets.json'; K=json.load(open(R))['line']; K['ST']=K['SL']
c=['game_date','pitcher','p_throws','stand','pitch_type','ivb','hb','plate_x','plate_z','sz_top','sz_bot','zone','delta_run_exp','balls','strikes']
o=[]
for f in sorted(glob.glob(sys.argv[1]+'/pitches-20*.tsv.gz')):
  d=pd.read_csv(f,sep='\t',usecols=c); d['t']=d.pitch_type.replace({'KC':'CU'}); o.append(d[d.t.isin(list(K))].dropna(subset=['ivb','hb','plate_x','plate_z','sz_top','sz_bot']))
d=pd.concat(o); d['y']=d.game_date.str[:4]; g=[d.y,d.pitcher,d.t]
n=d.groupby(g).ivb.transform('size'); d=d[n>=200].copy(); g=[d.y,d.pitcher,d.t]
for k in ('ivb','hb','plate_x','plate_z'): d['d'+k]=d[k]-d.groupby(g)[k].transform('mean')
d['q']=d.divb*d.t.map({t:K[t]['dv'] for t in K})+d.dhb*d.t.map({t:K[t]['dh'] for t in K})
d['q']=d.q.astype(float); d['r']=(d.groupby(g).q.rank(method='first')-1)/d.groupby(g).q.transform('size')
d['h']=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot); d['heart']=(d.zone=='heart')*100.; d['waste']=(d.zone.isin(['chase','waste']))*100.
d['mid']=((d.plate_x.abs()<.56)&(d.h>.33)&(d.h<1.0))*100.
for k in ('heart','waste','mid','dplate_z','divb','q','h'): d[k]=d[k].astype(float).astype('float64').to_numpy()
print('type      n   units | heart% flat mid sharp | gap flat-sharp [95%] | height of zone flat mid sharp | far-off% flat sharp | up inches per inch of extra rise | corr(sharpness, heart) (sharpness, height)')
rng=np.random.default_rng(1)
for t in ('FF','SI','FC','SL','ST','CU','CH','FS'):
  x=d[d.t==t]; lo=x[x.r<.1]; hi=x[x.r>=.9]; m=x[(x.r>=.4)&(x.r<.6)]
  a=pd.DataFrame({'l':lo.groupby(['y','pitcher']).heart.mean(),'h':hi.groupby(['y','pitcher']).heart.mean(),'w':lo.groupby(['y','pitcher']).size()}); v=(a.l-a.h).values; w=a.w.values.astype(float)
  b=[]; 
  for _ in range(400): i=rng.integers(0,len(v),len(v)); b.append((v[i]*w[i]).sum()/w[i].sum())
  s=(x.dplate_z*12*x.divb).sum()/(x.divb**2).sum()
  print(f"{t} {len(x):8d} {len(a):5d} | {lo.heart.mean():.1f} {m.heart.mean():.1f} {hi.heart.mean():.1f} | {(v*w).sum()/w.sum():+.1f} [{np.percentile(b,2.5):+.1f}, {np.percentile(b,97.5):+.1f}] | {lo.h.mean():.2f} {m.h.mean():.2f} {hi.h.mean():.2f} | {lo.waste.mean():.1f} {hi.waste.mean():.1f} | {s:.2f} | {np.corrcoef(x.q.to_numpy(float),x.heart.to_numpy(float))[0,1]:+.3f} {np.corrcoef(x.q.to_numpy(float),x.dplate_z.to_numpy(float))[0,1]:+.3f}")
