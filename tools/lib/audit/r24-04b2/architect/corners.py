import sys,glob,pandas as pd,numpy as np
d=pd.concat([pd.read_csv(f,sep='\t',usecols=['plate_x','plate_z','sz_top','sz_bot','description','swing','strikes','pitch_type'],low_memory=False) for f in glob.glob(sys.argv[1]+'/pitches-2025*')]).dropna(subset=['plate_x','plate_z','sz_top','sz_bot'])
print(len(d)); s=d.swing.astype(float)>0
r=.12
for nm,top,bot in(('own zone',d.sz_top+r,d.sz_bot-r),('fixed zone',3.5,1.6)):
  a=d.plate_x.abs()-(.7083+r); b=np.maximum(bot-d.plate_z,d.plate_z-top); m=np.maximum(a,b)
  for lab,q in(('one edge',(m>0)&(m<.3)&(np.minimum(a,b)<=0)),('two edges',(m>0)&(m<.3)&(np.minimum(a,b)>0))):
    t=q&~s&d.description.isin(['ball','called_strike','blocked_ball']); print(nm,lab,q.sum(),'swing %',round(100*s[q].mean(),1),'called strike % of takes',round(100*(d.description[t]=='called_strike').mean(),1))
  off=m>0; br=d.pitch_type.isin(['SL','ST','CU','KC','SV']); print(nm,'breaking, two strikes, off two edges of those off the plate %',round(100*(np.minimum(a,b)>0)[off&br&(d.strikes==2)].mean(),1))
