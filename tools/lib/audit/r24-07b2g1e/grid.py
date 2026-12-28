# 7b2g1e part 1a: why 554 reads .90 to .43 and the architect's rise558 .57 to .68: one difference at a time. Cells apart (24 cells, each hitter's side round its own middle), before > after the rise in steps; the rise's worth an inch inside the cells, and BETWEEN them (cells' levels on cells' mean rise).   python3 -W ignore grid.py
import sys; sys.path.insert(0,'../r24-07b2g1b'); from lib import *
D=mlb((2024,2025,2026),least=0); D['id']=D.batter.astype('i8')*2+D.R; D['rise']=D.pfx_z*12; D['tow']=D.pfx_x*12*np.where(D.R,-1.,1.); D=D[(D.c>0)&D[['ad','front','ins','z','rise','v','tow','bat_speed']].notna().all(axis=1)].copy(); D['cell']=(D.k*4+(~D.R)*2+(~D.same.astype(bool))*1).astype(int)
q=lambda x,n:np.quantile(x,np.linspace(0,1,n+1))+np.r_[np.zeros(n),1e-6]; S=lambda x,n:np.column_stack(steps(x,q(x,n))); HL=np.array([(j%4)//2 for j in range(24)])
def place(d,form):
    f,i,z,v=(d.front-30)/10,d.ins,d.z-2.4,(d.v-88)/10; f,i,z,v=[np.asarray(a,float) for a in (f,i,z,v)]; p=dict(plain=[f,i,z],steps=[S(d.front.values,12),S(d.ins.values,8),S(d.z.values,8)],quad=[f,i,z,f*f,i*i,z*z],cross=[f,i,z,f*f,i*i,z*z,f*i,f*z,i*z])
    P=np.column_stack(p[form.split('+')[0]]+([v,f*v] if 'v' in form.split('+')[1:] else [])+([S(d.front.values,12),S(d.ins.values,8),S(d.z.values,8)] if 'st' in form.split('+')[1:] else [])+([f**3,z**3,i**3,f*f*z,f*z*z,f*f*i,f*i*i,i*i*z,i*z*z] if '3' in form.split('+')[1:] else []))
    R=np.asarray(d.R,float)[:,None]; return np.column_stack([P,P*R]) if 'side' in form else P
def fit1(d,form,hit):
    P=place(d,form); C=np.column_stack([(d.cell==j)*1. for j in range(24)]); y=d.ad.values.astype(float); key=d.id if hit else d.R*1; g=pd.factorize(key)[0]; n=np.bincount(g); dm=lambda X:X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g]
    B=S(d.rise.values,10); w=np.bincount(d.cell,minlength=24)/len(d); yd=dm(y[:,None])[:,0]; out=[]
    def cen(c): c=c.copy(); [c.__setitem__(HL==h,c[HL==h]-(c[HL==h]*w[HL==h]).sum()/w[HL==h].sum()) for h in (0,1)]; return c
    Pd,Cd,Bd,rd=dm(P),dm(C),dm(B),dm(d.rise.values.astype(float)[:,None])
    for X in ((Pd,Cd),(Pd,Cd,Bd),(Pd,Cd,rd)): M=np.column_stack(X); b=np.linalg.lstsq(M,yd,rcond=None)[0]; out.append((cen(b[Pd.shape[1]:Pd.shape[1]+24]),b))
    wi=out[2][1][-1]; rm=(d.groupby('cell').rise.mean().reindex(range(24)).values); M=np.column_stack([Pd,dm(rm[d.cell.values][:,None]),dm((d.rise.values-rm[d.cell.values])[:,None])]); b=np.linalg.lstsq(M,yd,rcond=None)[0]; bt=b[Pd.shape[1]]
    return np.sqrt((w*out[0][0]**2).sum()),np.sqrt((w*out[1][0]**2).sum()),wi,bt,out
if __name__=='__main__':
    for Y in ((2024,2025),(2026,)):
        a=D[D.yr.isin(Y)]; print('##',Y,len(a),'touched; bat under 60 mph: %.1f%%'%(100*(a.bat_speed<60).mean()))
        for l,form,hit,least in (('the architect\'s: second order with cross terms, by side, no hitter, every swing','cross+side',0,0),('... bat 60 mph up','cross+side',0,60),('... hitter held, every swing','cross+side',1,0),('... hitter held and 60 up','cross+side',1,60),('... and speed, speed x place','cross+v+side',1,60),('... third order','cross+3+v+side',1,60),('steps and cross terms and speed','cross+st+v+side',1,60),('554\'s: steps and speed x place, hitter held','steps+v',1,60),('... no hitter','steps+v',0,60),('second order, no cross terms','quad+v+side',1,60),('plain','plain',1,60),('plain and speed x place (the engine\'s form)','plain+v',1,60)):
            d=a[a.bat_speed>=least]; d=d[d.groupby('id').v.transform('size')>=60] if hit else d; x=fit1(d,form,hit); print('  %-76s %.2f > %.2f | an inch inside %.3f, between %.3f'%(l,*x[:4]),flush=True)
