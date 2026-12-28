# 7b2g1d: does the ball turn with the rise too? Fair balls at 90 mph up, inside one hitter: spray (+ pull) and the bat's climb, an inch of rise, the place, side, height and speed held; by kind.   python3 -W ignore ball.py [2026]
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): src=open('rise.py').read().split("T0,M0=")[0]; exec(src)
kd=lambda d:np.column_stack([(d.k*4+d.pr==j)*1. for j in range(1,24)]); h=D[(D.r==3)&(D.launch_speed>=90)&D.p.notna()&(D.p.abs()<60)&D.launch_angle.notna()]
print('##',Y,len(h)); 
for l,c,E,y in (('spray, an inch of rise',[],h,'p'),('... launch held',['launch_angle'],h,'p'),('... and the direction read held',['launch_angle','ad'],h,'p'),('direction on the same balls',[],h,'ad'),('climb of the bat, fair balls',[],D[(D.c==2)&D.aa.notna()],'aa'),('climb, every swing',[],D[D.aa.notna()],'aa'),('swing length, ft',[],D,'swing_length'),('tilt',[],D,'swing_path_tilt'),('place in front, in (place not held)',[],D,'front')):
    b,s,n=fitw(E,['rise','tow']+c,y,extra=kd) if y!='front' else (lambda d:(lambda X,Y1:(np.linalg.lstsq(X,Y1,rcond=None)[0][:2],[np.nan]*2,len(d)))(*(lambda dm:(dm(np.column_stack([d.rise,d.tow,d.v,S(d.ins.values),S(d.z.values),kd(d)])),dm(d.front.values.astype(float)[:,None])[:,0]))((lambda g,n:lambda X:X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g])(pd.factorize(d.id)[0],np.bincount(pd.factorize(d.id)[0])))))(D)
    print('  %-40s rise %+.3f (%.3f) | break toward %+.3f | n %d'%(l,b[0],s[0],b[1],n))
o=[]
for k in range(6): b,s,n=fitw(h[h.k==k],['rise','tow'],'p',least=5,extra=lambda d:np.column_stack([(d.pr==j)*1. for j in range(1,4)])); o.append('%s %+.2f (%.2f)'%(KD[k],b[0],s[0]))
print('  spray by kind, an inch of rise:',' | '.join(o))
