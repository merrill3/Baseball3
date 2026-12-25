# Where along the plate does Savant read plate_x and plate_z, by year: each pitch flown from its own start, speeds and pulls to every depth (state.md 509e).   python3 -I plateplane.py
import pandas as pd,numpy as np,glob; W='pitch_type plate_x plate_z release_pos_x release_pos_z release_extension vx0 vy0 vz0 ax ay az vaa sz_top sz_bot'.split()
for Y in range(2024,2027):
    f=sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-0[5-6]*'%Y))
    if not f: print(Y,'no file'); continue
    h=pd.read_csv(f[0],sep='\t',nrows=0).columns; d=pd.concat(pd.read_csv(p,sep='\t',usecols=[c for c in W if c in h],nrows=60000,low_memory=False) for p in f[:2])
    for c in d.columns[1:] if d.columns[0]=='pitch_type' else [c for c in d if c!='pitch_type']: d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d.dropna(subset=['plate_z','vy0','ay','release_pos_x','release_pos_z','release_extension'])
    # from y = 50: the position there is the release carried back along the same flight
    t=lambda y:(-d.vy0-np.sqrt(d.vy0**2-2*d.ay*(50-y)))/d.ay
    r=t(60.5-d.release_extension); px=d.release_pos_x-(d.vx0*r+.5*d.ax*r*r); pz=d.release_pos_z-(d.vz0*r+.5*d.az*r*r); o=[]
    for y in(0,.35,.708,1.06,1.417,1.7): q=t(y); ez=(pz+d.vz0*q+.5*d.az*q*q-d.plate_z)*12; ex=(px+d.vx0*q+.5*d.ax*q*q-d.plate_x)*12; o.append('%.3f ft: %.2f/%.2f'%(y,ez.abs().median(),ex.abs().median()))
    print(Y,len(d),'pitches, middle miss in inches up/sideways, by feet from the back tip:',' | '.join(o)); k=d.pitch_type.isin(['CU','KC']); q1,q2=t(1.417),t(.708); print('     a curve falls between the front and the middle: %.2f in; a four-seamer %.2f'%tuple((((d.vz0*q1+.5*d.az*q1**2)-(d.vz0*q2+.5*d.az*q2**2))*12)[m].mean() for m in(k,d.pitch_type=='FF')), '| zone top %.3f bottom %.3f'%(d.sz_top.mean(),d.sz_bot.mean()) if 'sz_top' in d else '')
