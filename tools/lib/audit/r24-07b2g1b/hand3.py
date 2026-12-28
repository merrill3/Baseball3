# 7b2g1c point 1c: break and rise as the pitch has them, or against that pitcher's own fastball (as speed is)? Which kind carries what is left between the hands?   python3 -W ignore hand3.py [2026]
from hand import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=load(Y); d=d[d.groupby('id').v.transform('size')>=100].reset_index(drop=True); s=d.gap.values>4; print('##',Y,len(d))
F=d[d.k<2].groupby(['pitcher','yr'])[['pfx_x','pfx_z','release_pos_x']].mean().rename(columns=lambda c:'f'+c); d=d.join(F,on=['pitcher','yr']); L=np.where(d.R,-1,1); d['dt']=(d.pfx_x-d.fpfx_x)*12*L; d['dr']=(d.pfx_z-d.fpfx_z)*12; d['ft']=d.fpfx_x*12*L; d=d[d.dt.notna()].reset_index(drop=True); s=d.gap.values>4; near,slow=~s*1.,s*1.
B=ctl(d); lin=lambda *c:np.column_stack([d[x].values*q for x in c for q in (near,slow)]); CHx=((d.k==5)*1.).values
def go(l,X,show=False):
    M=within(d,np.column_stack([B]+X)); y=within(d,d[['front','ad','aa']].values.astype(float)); b=np.linalg.pinv(M.T@M)@(M.T@y); e=y-M@b; n=B.shape[1]; print('%-52s left place %.3f direction %.3f climb %.3f | worst cell place %.2f direction %.2f | place slopes %s'%(l,*e.std(0),*[max(abs(e[((d.k==k)&(d.R==R)&(d.same==S)).values,c].mean()) for k in range(6) for R in (1,0) for S in (1,0)) for c in (0,1)],T(b[n:n+10,0],'%+5.2f')))
    if show:
        for c,nm in ((0,'place'),(1,'direction'),(2,'climb')): print('     %-9s right v right %s | right v left %s | left v left %s | left v right %s'%(nm,*[T([e[((d.k==k)&(d.R==R)&(d.same==S)).values,c].mean() for k in range(6)],'%+5.1f') for R in (1,0) for S in (1,0)]))
    return e
go('nothing more',[],1); go('rise',[lin('rise')],1); go('rise, break',[lin('rise','tow')],1); go('rise, break, release side',[lin('rise','tow','rs')],1)
go('rise and break against his fastballs',[lin('dr','dt')],1); go('... release side',[lin('dr','dt','rs')],1); go('... and his fastball\'s own rise and break',[lin('dr','dt','rs','ft')],1)
go('rise, break, side, changeup',[lin('rise','tow','rs'),CHx[:,None]],1); go('rise, break, side, changeup by hand',[lin('rise','tow','rs'),np.column_stack([CHx*d.same,CHx*~d.same])],1)
ab=lambda c:np.column_stack([np.abs(d[c].values)*q for q in (near,slow)]); go('against his fastballs, side, size of break',[lin('dr','dt','rs'),ab('dt')],1)
go('kind by hand (24)',[np.column_stack([((d.k==k)&(d.same==S))*1. for k in range(6) for S in (1,0)])],0); print(d.groupby(['R','same','k']).size().unstack().to_string())
