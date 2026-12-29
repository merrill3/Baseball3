# 7b2f9 (651), part 3's check: is a square's number its middle or its corner? By three marks that don't use hc. And outs against hits by the bat, in each frame.   python3 -I -W ignore grid.py
import pandas as pd,numpy as np,json,glob
j=pd.read_pickle('/root/w/jb.pkl'); j=j[(j.pos<7)&~j.bunt]; N={3:'1B',4:'2B',5:'3B',6:'SS'}; print('last places of the numbers over 15: ',{c:(j[c]%15).value_counts(normalize=True).round(3).to_dict() for c in ('sx','sy','ix','iy')})
print('1. the shift rule: starts by the number in x (share of 100)'); 
for p,s in ((4,'R'),(4,'L'),(6,'L'),(6,'R')): v=j[(j.pos==p)&(j.stand==s)].sx.value_counts(normalize=True).sort_index(); print('   %s v %s: '%(N[p],s)+' '.join('%d:%.1f'%(k,100*x) for k,x in v.items() if abs(k)<40 and x>.0005))
print('   if a number is its square\'s middle, -7 is all left of second base; if its corner, -7 is the square across it (-7.5 to 7.5)')
o=[]
for f in glob.glob('/root/w/pos/*'):
    try: d=json.load(open(f))
    except Exception: continue
    o+=[dict(y=x['season'],s=f.split('-')[-3],pid=str(x['pos_id']),fid=x['fielder_id'],n=float(x['n']),x=x['avg_norm_start_pos_x'],yy=x['avg_norm_start_pos_y']) for x in d.get('positionData',[]) if x.get('avg_norm_start_pos_x') is not None]
o=pd.DataFrame(o); o['pos']=pd.to_numeric(o.pid,errors='coerce'); o=o[o.pos.between(3,6)]; print('2. the positioning pages (another grid, 10 ft), the same man, season, side: their mean less the mean of his numbers here, ft: x ; y (men with 60 plays or more)')
g=o.groupby(['y','s','pos','fid'])[['x','yy','n']].apply(lambda z:pd.Series(dict(x=np.average(z.x,weights=z.n),yy=np.average(z.yy,weights=z.n)))).reset_index(); g['fid']=g.fid.astype(float); m=j.groupby(['y','stand','pos','fid'])[['sx','sy']].agg(['mean','size']); m.columns=['sx','n','sy','n2']; m=m.reset_index().rename(columns={'stand':'s'}); m['fid']=m.fid.astype(float); m=m[m.n>=60].merge(g,on=['y','s','pos','fid'])
print('   all: %+.1f (%.1f) ; %+.1f (%.1f), men %d'%((m.x-m.sx).mean(),(m.x-m.sx).std()/len(m)**.5,(m.yy-m.sy).mean(),(m.yy-m.sy).std()/len(m)**.5,len(m)),'|',' '.join('%s v %s %+.1f %+.1f'%(N[p],s,(z.x-z.sx).mean(),(z.yy-z.sy).mean()) for (p,s),z in m.groupby(['pos','s'])))
print('3. symmetry: the third baseman v R against the first baseman v L, number x: %.1f, %.1f ; short v R against second v L %.1f, %.1f'%tuple(j[(j.pos==p)&(j.stand==s)&(j.bases==0)].sx.mean() for p,s in ((5,'R'),(3,'L'),(6,'R'),(4,'L'))))
# outs against hits: at one direction, launch, speed, pitch, the bat must say the same for an out and a hit in the true frame
b=j[(j.launch_angle<10)&(j.launch_angle>-20)&(j.mph>=75)&j.wp.notna()&((j.wp-j.tp).abs()<=25)&j.attack_direction.notna()&j.plate_x.notna()&j.release_speed.notna()&((j.hit==0)|(j.pos_>=7))]
def C(q): la,ev=q.launch_angle/10,(q.mph-90)/10; return np.c_[np.ones(len(q)),la,la**2,ev,ev**2,la*ev,q.plate_x,q.plate_z,q.release_speed/10,q.plate_x*la]
print('4. outs off the hits by the bat at one place, degrees of field (error): written | tracked; and how far the written frame itself parts them (outs\' written less tracked, less hits\')')
Z={'R':((5,-42,-27),(6,-24,-10),(4,2,20),(3,26,40)),'L':((5,-34,-16),(6,-14,2),(4,14,30),(3,30,44))}
for s in 'RL':
    for p,lo,hi in Z[s]:
        t='   %s %s '%(s,N[p])
        for c in ('wp','tp'): k=b[(b.stand==s)&(b[c]>=lo)&(b[c]<hi)]; pc=k[c]-k[c].mean(); h=1.*(k.hit==0); A=np.c_[C(k),pc,pc**2,pc**3,h]; q=np.linalg.lstsq(A,k.attack_direction,rcond=None)[0]; e=k.attack_direction-A@q; se=(np.linalg.inv(A.T@A)[-1,-1]*e.var())**.5; sl=q[-4]; t+=' %+.1f (%.1f) |'%(-q[-1]/sl,se/abs(sl))
        k=b[(b.stand==s)&(b.tp>=lo)&(b.tp<hi)]; d=k.wp-k.tp; print(t,'%+.1f'%(d[k.hit==0].mean()-d[k.hit==1].mean()))
