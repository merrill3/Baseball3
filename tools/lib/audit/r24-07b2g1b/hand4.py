# 7b2g1c point 1d: changeups' inch: is it that they move sideways like his fastball? Then the point's own form: the own-hand leftover, and hitters by their number of swings.   python3 -W ignore hand4.py [2026]
from hand import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=load(Y); d=d[d.groupby('id').v.transform('size')>=100].reset_index(drop=True); print('##',Y,len(d))
F=d[d.k<2].groupby(['pitcher','yr'])[['pfx_x','pfx_z','arm_angle','release_pos_x','release_pos_z']].mean().rename(columns=lambda c:'f'+c); d=d.join(F,on=['pitcher','yr']); d['dt']=(d.pfx_x-d.fpfx_x).abs()*12; d['dr']=(d.fpfx_z-d.pfx_z)*12; d['drel']=np.hypot(d.release_pos_x-d.frelease_pos_x,d.release_pos_z-d.frelease_pos_z)*12; d=d[d.dt.notna()].reset_index(drop=True); s=d.gap.values>4; near,slow=~s*1.,s*1.; B=ctl(d); lin=lambda *c:np.column_stack([d[x].values*q for x in c for q in (near,slow)]); CHx=((d.k==5)*1.).values; FSx=(d.pitch_type.isin(['FS','FO'])*1.).values
W=within(d,np.column_stack([B,lin('rise','tow','rs')])); y=within(d,d[['front','ad','aa']].values.astype(float)); g=np.unique(d.id.values,return_inverse=True)[1]
def go(l,X,names):
    M=np.column_stack([W]+[within(d,x) for x in X]); G=np.linalg.pinv(M.T@M); b=G@(M.T@y); e=y-M@b; n=W.shape[1]; S=np.zeros((g.max()+1,M.shape[1])); np.add.at(S,g,M*e[:,:1]); se=np.sqrt(np.diag(G@(S.T@S)@G)); print('%-44s left %.4f %.4f | %s'%(l,*e.std(0)[:2],'  '.join('%s %+.2f (%.2f), direction %+.2f, climb %+.2f'%(m,b[n+i,0],se[n+i],b[n+i,1],b[n+i,2]) for i,m in enumerate(names)))); return e
db=lambda c,b:np.column_stack(steps(d[c].values,b))*slow[:,None]; N=lambda b:['%g-'%x for x in b[1:-1]]
go('changeup',[CHx],['changeup']); go('changeup, splitter apart',[CHx,FSx],['changeup','splitter more']); 
b1=[0,3,6,9,12,16,20,50]; go('sideways break unlike his fastball\'s',[db('dt',b1)],N(b1)); go('  with changeup',[CHx,db('dt',b1)],['changeup']+N(b1))
print('inside changeups alone (place, by how unlike his fastball)'); 
for kk,l in ((5,'changeups'),(3,'sliders')):
    D=d[d.k==kk].reset_index(drop=True); D=D[D.groupby('id').v.transform('size')>=30].reset_index(drop=True); 
    for c,u in (('dt','sideways, an inch'),('dr','drop, an inch'),('drel','release point, an inch')): M=within(D,np.column_stack([D[c].values,ctl(D,['rise','break_','side'] if c!='dr' else ['break_','side'])])); yy=within(D,D.front.values.astype(float)); G=np.linalg.pinv(M.T@M); b=G@(M.T@yy); e=yy-M@b; gg=np.unique(D.id.values,return_inverse=True)[1]; S=np.zeros((gg.max()+1,M.shape[1])); np.add.at(S,gg,M*e[:,None]); print('  %-10s %-24s %+.3f (%.3f)'%(l,u,b[0],np.sqrt((G@(S.T@S)@G)[0,0])))
sm=d.same.values; H=np.column_stack([(sm&(d.R==R)&(s==q)).values*1. for R in (True,False) for q in (False,True)]); go('changeup, then own hand by side and speed',[CHx,H],['ch','R near','R slow','L near','L slow'])
nn=d.groupby('id').v.transform('size').values
for lo,hi in ((100,400),(400,900),(900,9999)):
    D=d[(nn>=lo)&(nn<hi)].reset_index(drop=True); o=effect(D,['rise']); o2=effect(D,['rise','break_','side']); print('  hitters with %d to %d touched, n %d: own hand less other, place, rise held %s | break and side too %s'%(lo,hi,len(D),T(o[0][0],'%+5.2f'),T(o2[0][0],'%+5.2f')))
