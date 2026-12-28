# 7b2g1b part 1.5: hitter to hitter: is the place in front where he stands, or when he swings? Savant's batting-stance page (/root/w/st/stanceYEAR.csv: how far back his body is from the plate's front edge, inches).   python3 -I -W ignore hitters.py [2026]
import sys; sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24-07b2g1b'); from lib import *
Y=(2026,) if "2026" in sys.argv else (2024,) if "2024" in sys.argv else (2024,2025); C=mlb(Y); C=C[(C.c>0)&C.ins.notna()&C.z.notna()&C.aa.notna()&C.ad.notna()&(C.ad.abs()<60)].reset_index(drop=True)
B=steps(C.gap.values,GB)+[C.ins.values,C.z.values,C.same.values*1.]+[(C.k==k)*1. for k in range(1,6)]+[((C.balls==b)&(C.strikes==s))*1. for b in range(4) for s in range(3) if b+s]
for c in ('front','ad','aa'): C['e'+c]=fit(C[c].values.astype(float),B)[1]
C['id']=C.batter.astype('i8')*100+(C.yr-2000)*2+C.R; r=np.random.default_rng(4); C['h']=r.integers(0,2,len(C)); st=pd.concat([pd.read_csv('/root/w/st/stance%d.csv'%y,encoding='utf-8-sig').assign(yr=y) for y in Y]); st['id']=st.id.astype('i8')*100+(st.yr-2000)*2+(st.side=='R'); st=st.drop_duplicates('id').set_index('id'); N=C.groupby('id').size()
def halves(X,cols,least=100):
    a=X.groupby(['id','h'])[cols].mean().unstack(); n=X.groupby(['id','h']).size().unstack(); a=a[(n>=least/2).all(axis=1)]; k=len(cols); V=np.zeros((k,k))
    for i,c in enumerate(cols):
        for j,e in enumerate(cols): V[i,j]=(np.cov(a[c][0],a[e][1])[0,1]+np.cov(a[c][1],a[e][0])[0,1])/2
    return V,a
E=['efront','ead','eaa']; V,a=halves(C,E); s=np.sqrt(np.diag(V)); print('##',Y,len(C),'touched | hitter-sides with 100 up:',len(a),'\n  hitter to hitter, true (split halves), the pitch and count taken out: place %.2f in, direction %.2f, climb %.2f deg'%tuple(s),'| together: place-direction %.2f, place-climb %.2f, direction-climb %.2f'%(V[0,1]/s[0]/s[1],V[0,2]/s[0]/s[2],V[1,2]/s[1]/s[2]))
w=C[E]-C.groupby('id')[E].transform('mean'); W=w.cov().values; t=np.sqrt(np.diag(W)); print('  swing to swing inside a hitter: place %.2f, direction %.2f, climb %.2f | together %.2f %.2f %.2f | slope of direction on place: inside %.2f, across hitters %.2f; climb on place inside %.2f, across %.2f'%(*t,W[0,1]/t[0]/t[1],W[0,2]/t[0]/t[2],W[1,2]/t[1]/t[2],W[0,1]/W[0,0],V[0,1]/V[0,0],W[0,2]/W[0,0],V[0,2]/V[0,0]))
m=pd.DataFrame({c:a[c].mean(axis=1) for c in E}).join(st[['avg_batter_y_position','avg_batter_x_position','avg_foot_sep','avg_stance_angle','avg_intercept_y_vs_plate']],how='inner'); m['n']=N; m['back']=m.avg_batter_y_position-m.avg_batter_y_position.mean()
print('  with a stance reading: %d. How far back he stands: sd %.2f in; season-place of the body and of the bat: place (from the body) with how far back r %.2f, slope %.2f; place from the PLATE sd %.2f, with how far back r %.2f'%(len(m),m.back.std(),np.corrcoef(m.efront,m.back)[0,1],np.polyfit(m.back,m.efront,1)[0],(m.efront-m.back).std(),np.corrcoef(m.efront-m.back,m.back)[0,1]))
X=m[['back','avg_batter_x_position','avg_foot_sep','avg_stance_angle']]; Z=((X-X.mean())/X.std()).fillna(0).values
for c in E:
    b,e=fit(m[c].values,[Z[:,0]]); b2,e2=fit(m[c].values,list(Z.T)); print('  %-7s hitters\' spread %.2f; taken by how far back he stands %.3f (%+.2f an sd); by the whole stance (back, off the plate, feet apart, open) %.3f'%(c[1:],m[c].std(),1-e.var()/m[c].var(),b[1],1-e2.var()/m[c].var()))
# does his place follow his timing on fast against slow pitches? a hitter who swings early is early on both
f=C[C.g==1].groupby('id').efront.agg(['mean','size']); g=C[C.g.isin([4,5,6])].groupby('id').efront.agg(['mean','size']); j=f.join(g,rsuffix='s',lsuffix='f').dropna(); j=j[(j.sizef>=80)&(j.sizes>=80)]; vf=C[C.g==1].efront.std(); vs=C[C.g.isin([4,5,6])].efront.std(); c=np.cov(j.meanf,j.means); print('  his place on fastballs with his place on pitches 6.5 to 14 under: true r %.2f (sd %.2f and %.2f), hitters %d'%(c[0,1]/np.sqrt((c[0,0]-(vf**2/j.sizef).mean())*(c[1,1]-(vs**2/j.sizes).mean())),np.sqrt(c[0,0]-(vf**2/j.sizef).mean()),np.sqrt(c[1,1]-(vs**2/j.sizes).mean()),len(j)))
print('\n## regulars and hitters with few swings: touched balls a season with a reading; place, the pitch taken out; then raw by gap (near, 6.5-11.5, 11.5 up)')
nn=C.id.map(N)
for l,h in ((0,60),(60,200),(200,400),(400,700),(700,5000)):
    e=C[(nn>=l)&(nn<h)]; print('  %4d-%4d n %6d | %s | near %s | slow %s | slower %s'%(l,h,len(e),T(q5(e.efront)),*[T(q5(e[e.g.isin(q)].front)) for q in ([1],[4,5],[6,7,8])]))
print('\n## the same hitters season to season: place, direction, climb')
if len(Y)>1: u=C.assign(b2=C.batter.astype('i8')*2+C.R).groupby(['b2','yr'])[E].agg(['mean']).droplevel(1,axis=1); k=C.assign(b2=C.batter.astype('i8')*2+C.R).groupby(['b2','yr']).size(); u=u[k>=200].unstack().dropna(); print('  r',{c[1:]:round(np.corrcoef(u[c][Y[0]],u[c][Y[1]])[0,1],2) for c in E},'hitters',len(u))
