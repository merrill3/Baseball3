# 7b2g3 parts 3 and 4: hitters' own misses at the same bat and pitch; which of 596's four parts are the bat's place; what a miss and a foul follow in MLB and in ours.   python -W ignore cause.py
import io,contextlib; exec(open('weigh.py').read().split("if __name__")[0]); PF=['t','pr','ins','z','v','gap','vz','tow','strikes','balls']
def tr(d,f,y): return HG(max_iter=200,learning_rate=.08,max_leaf_nodes=63,min_samples_leaf=200,l2_regularization=5,categorical_features=[0,1],early_stopping=False,random_state=0).fit(d[f].values,y)
def cross(d,f,y,k): p=np.zeros(len(y)); a,b=tr(d[k],f,y[k]),tr(d[~k],f,y[~k]); p[~k]=a.predict_proba(d[~k][f].values)[:,1]; p[k]=b.predict_proba(d[k][f].values)[:,1]; return p
def spr(b,e,least): g=pd.DataFrame(dict(b=b,e=e)).groupby('b').e.agg(['mean','var','size']); g=g[g['size']>=least]; s=g['mean'].var(); t=max(0,s-(g['var']/g['size']).mean()); q=g['mean'].mean()+(g['mean']-g['mean'].mean())*np.sqrt(t/s); return np.sqrt(t),q.quantile(Q5).values,len(g)
bx=(X.batter.astype(int).astype(str)+'-'+X.yr.astype(str)).values; hx_=((X.yr*2+X.game.astype(int)%2)%2==0).values; mx=(X.c.values==0)*1; F2=[f for f in F if f!='avgb']; px=cross(X,F2,mx,hx_); ppx=cross(X,PF,mx,hx_)
print('HITTERS: misses of 100, sd (10 25 50 75 90), seasons of 300 swings up: whole | at the same pitch | at the same pitch and bat (usual bat speed not told)')
def line(n,b,y,a,c): o=[spr(b,100*(y-v),300) for v in (0,a,c)]; print('  %-6s'%n,' | '.join('%.2f (%s)'%(s,T(q-q[2],'%+.1f')) for s,q,_ in o),'n',o[0][2],flush=True)
line('ours',bx,mx,ppx,px); K={}
for y in (2024,2025,2026):
    m=M[M.yr==y].reset_index(drop=True); ym=(m.c.values==0)*1; h=(m.game_pk%2==0).values; a,b=cross(m,PF,ym,h),cross(m,F2,ym,h); line(y,m.batter.values,ym,a,b); K[y]=m
print('\nBY THE BAT\'S SPEED: ours less what MLB would do with the very same swing (all of the bat and pitch told), missed | foul of touched. usual bat under 69.5, 69.5 to 72.5, past; own speed under -4, -4 to 0, 0 to 4, past')
W={}
for y in (2024,2025,2026):
    q=tree(K[y]).predict_proba(X[F].values); W[y]=q; A_,B_=np.digitize(X.avgb,[69.5,72.5]),np.digitize(X.dv,[-4,0,4]); d=100*(mx-q[:,0]); t=X.c.values>0; e=100*((X.c.values==1)*1.-q[:,1]/(q[:,1]+q[:,2])); print(' ',y,' / '.join(T([d[(A_==i)&(B_==j)].mean() for j in range(4)],'%+.1f') for i in range(3)),'|',' / '.join(T([e[t&(A_==i)&(B_==j)].mean() for j in range(4)],'%+.1f') for i in range(3)))
print('\n596\'S FOUR PARTS: ours less MLB, misses of 100, at the same pitch | at the same pitch and bat')
HP={}
for y in (2024,2025,2026): m=K[y]; HP[y]=tr(m,PF,(m.c.values==0)*1).predict_proba(X[PF].values)[:,1]
GR={'four-seam, 0 1 2 strikes':[(X.t==0)&(X.strikes==i) for i in range(3)],'change and splitter, strikes':[(X.t>5)&(X.strikes==i) for i in range(3)],'breaking, strikes':[X.t.between(3,5)&(X.strikes==i) for i in range(3)],'change-ups by rise (3 6 9 12 in)':[(X.t==6)&(np.digitize(X.vz,[3,6,9,12])==i) for i in range(5)],'sliders by rise (-2 1 4 7)':[(X.t==3)&(np.digitize(X.vz,[-2,1,4,7])==i) for i in range(5)],'change-ups by gap (6 9 12 mph)':[(X.t==6)&(np.digitize(X.gap,[6,9,12])==i) for i in range(4)],'curves by gap (11 14 17)':[(X.t==5)&(np.digitize(X.gap,[11,14,17])==i) for i in range(4)],'four-seam by height (1.9 2.4 2.9 3.4)':[(X.t==0)&(np.digitize(X.z,[1.9,2.4,2.9,3.4])==i) for i in range(5)]}
for n,g in GR.items():
    print('  %-38s'%n,' || '.join('%d %s | %s'%(y,T([100*(mx-HP[y])[i.values].mean() for i in g],'%+.1f'),T([100*(mx-W[y][:,0])[i.values].mean() for i in g],'%+.1f')) for y in (2024,2025,2026)))
print('\nWHAT A MISS AND A FOUL FOLLOW at the same pitch: ours less MLB on our own swings, by the bat')
for n,c,e in (('climb','aa',ED_:=[-4,2,10,17,24]),('direction','ad',[-21,-11,0,13,25]),('depth met','front',[17,23,30,38,46]),('height','z',[1.5,1.9,2.4,2.9,3.4])):
    g=np.digitize(X[c],e)
    for y in (2024,2025,2026): q=W[y]; t=X.c.values>0; ff=q[:,2]/(q[:,1]+q[:,2]); print('  %-10s %s %d missed less %s | fair of touched MLB %s ours less %s'%(n,e,y,T([100*(mx-q[:,0])[g==i].mean() for i in range(6)],'%+.1f'),T([100*ff[t&(g==i)].mean() for i in range(6)],'%.0f'),T([100*((X.c.values==2)-ff)[t&(g==i)].mean() for i in range(6)],'%+.1f')))
# climb and direction each past what the depth and the pitch say: slopes of the chance
def left(d,c):
    A=np.c_[np.ones(len(d)),d.front-30,(d.front-30)**2/100,d.ins,d.z-2.4,d.vz/10,(d.v-88)/10,(d.front-30)*(d.z-2.4),pd.get_dummies(d.t).values[:,1:]*1.,pd.get_dummies(d.pr).values[:,1:]*1.]; return d[c].values-A@np.linalg.lstsq(A,d[c].values,rcond=None)[0]
print('\nBAT PAST WHAT DEPTH AND PITCH SAY: missed of 100, and fair of touched, by the left-over climb and direction (-8 -4 0 4 8)')
for l,d in [('ours',X)]+[(y,K[y]) for y in K]:
    o=[]
    for c in ('aa','ad'): r=left(d,c); g=np.digitize(r,[-8,-4,0,4,8]); cc=d.c.values; o.append('%s sd %.1f missed %s fair of touched %s'%(c,r.std(),T([100*(cc[g==i]==0).mean() for i in range(6)],'%.0f'),T([100*(cc[(g==i)&(cc>0)]==2).mean() for i in range(6)],'%.0f')))
    print('  %-5s'%l,' | '.join(o))
print('\nMISSED OF 100 BY DEPTH (17 23 30 38 46) AND HEIGHT (under 1.9, to 2.9, past)')
for l,d in [('ours',X)]+[(y,K[y]) for y in K]: g,h=np.digitize(d.front,[17,23,30,38,46]),np.digitize(d.z,[1.9,2.9]); print('  %-5s'%l,' / '.join(T([100*(d.c.values[(g==i)&(h==j)]==0).mean() for i in range(6)],'%.0f') for j in range(3)))
print('\nTOUCHED BALLS BY LAUNCH (under -20, to 0, 10, 25, 40, past): share of 100 touched; fair of each')
for l,d in [('ours',X)]+[(y,K[y]) for y in K]: d=d[(d.c>0)&d.la.notna()]; g=np.digitize(d.la,[-20,0,9.5,25.5,40.5]); print('  %-5s %s | %s'%(l,T([100*(g==i).mean() for i in range(6)],'%.1f'),T([100*(d.c.values[g==i]==2).mean() for i in range(6)],'%.0f')))
