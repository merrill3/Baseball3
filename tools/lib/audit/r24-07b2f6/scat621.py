# 7b2f6k (621): starts about the rule, feet across and deep: ours (known) and MLB's by man, side and year; what explains it.   python3 -W ignore scat621.py
import sys; sys.argv=['x','YEARS=2024,2025,2026']; from men import *; import warnings; warnings.filterwarnings('ignore')
PS={3:'1B',4:'2B',5:'3B',6:'SS'}; CV=15/12**.5; Q=[5,10,25,50,75,90,95]; f=lambda v,k='%.1f':' '.join(k%x for x in v)
c=pd.read_pickle('/root/w/ctx.pkl').set_index('ab')
def rule(x,full=True):   # residuals across and deep (feet) about: side, men on and outs, the batter's pull, the pitcher's hand, two strikes, each fitted by man and side
    A=[np.ones(len(x)),x.tp_.values]+([x.ph.values,x.k2.values] if full else []); A=np.c_[np.array(A).T.astype(float),pd.get_dummies(x.st.astype(str)).astype(float).iloc[:,1:].values]; g=lambda y:y-A@np.linalg.lstsq(A,y,rcond=None)[0]; ra,rd=g(x.a.values),g(x.d.values); return np.radians(ra)*x.d.mean(),rd
sd=lambda v,cell=CV**2:np.sqrt(max(np.var(v)-cell,0))
if __name__=='__main__':
    d=pd.read_pickle('/root/w/s6/g8.pkl'); r=np.random.default_rng(6); print('OURS (scatter 7.5, stops at 2.5 sd): across, deep, exact | on the 15 ft squares, squares taken out | with 5 ft more put in, exact and read')
    for p in (3,4,5,6):
        k=d[(d.had+1==p)|((d.had>=6)&(np.abs(d.g-np.degrees(np.arctan2(d['x%d'%p],d['y%d'%p])))<8))]; o=[]
        for add in (0,5):
            X,Y=k['x%d'%p]+r.normal(0,add,len(k)),k['y%d'%p]+r.normal(0,add,len(k)); 
            for cells in (0,1):
                x=pd.DataFrame(dict(X=X,Y=Y)); 
                if cells: x=pd.DataFrame(dict(X=np.round(X/15)*15+r.uniform(-7.5,7.5,len(k)),Y=np.round((Y-.5)/15)*15+.5+r.uniform(-7.5,7.5,len(k))))
                x['a'],x['d']=np.degrees(np.arctan2(x.X,x.Y)),np.hypot(x.X,x.Y); x['tp_']=k.tp; x['st']=k.bases.astype(int); w=[rule(x[(k.L==s).values],False) for s in (0,1)]; o.append('%s, %s'%tuple('%.1f'%sd(np.concatenate([z[i] for z in w]),cells*2*CV**2) for i in (0,1)))
        print('  ',PS[p],len(k),' | '.join(o))
    j=load((2024,2025,2026)); j['ph']=(j.ph=='R')*1.; j['k2']=j.k2*1.; j['st']=j.bs*10+j.outs_when_up; j=j[(j.d>40)&j.ph.notna()].copy(); u=np.random.default_rng(8); X,Y=j.sx+7+0*u.random(len(j)),j.sy-6.5; j['sp']=j.sp.fillna(27.)
    c2=c.reindex(j.ab); j['pit']=c2['pitcher'].values if 'pitcher' in c2 else pd.read_pickle('/root/w/b.pkl').drop_duplicates('ab').set_index('ab').pitcher.reindex(j.ab).values if 'pitcher' in pd.read_pickle('/root/w/b.pkl') else 0
    j['club']=np.where(j.inning_topbot=='Top',j.home,-1); R=[]
    print('\nMLB, left about the rule, feet, squares out: across, deep by year 2024 2025 2026 | all: 5 10 25 50 75 90 95 across; deep (squares in: bell of this size would be +-1.64 sd) | explained of what is left, of 100')
    for p in (5,6,4,3):
        for s in (True,False):
            x=j[(j.pos==p)&(j.R==s)].copy(); 
            if p==3: x=x[~((x.bs%2==1)&(x.bs<4))]   # not holding a man on
            x['ra'],x['rd']=rule(x); x['w']=1; R.append(x[['pos','R','ra','rd','y']]); yy=[sd(x[x.y==y][q]) for q in ('ra','rd') for y in (2024,2025,2026)]
            t=[]
            for q in ('ra','rd'):
                v=x[q].values; V=max(np.var(v)-CV**2,1); g=lambda M:100*(np.var(M@np.linalg.lstsq(M,v,rcond=None)[0])-M.shape[1]*np.var(v)/len(v))/V; one=np.ones(len(x)); z=lambda a:pd.to_numeric(a,errors='coerce').fillna(pd.to_numeric(a,errors='coerce').mean()).values.astype(float)
                cn=np.c_[one,pd.get_dummies(c.strikes.reindex(x.ab).astype(str)+c.balls.reindex(x.ab).astype(str) if 'balls' in c else c.strikes.reindex(x.ab).astype(str)).astype(float).values[:,1:]]
                t.append(dict(count=g(cn),pitch=g(np.c_[one,z(x.plate_x),z(x.plate_z),z(x.release_speed)]),speed=g(np.c_[one,z(x.sp),z(x.sp)**2]),man=100*comp(v,x.id,x.game_pk)/V,pitcher=100*comp(v,x.pit,x.game_pk)/V,batter=100*comp(v,x.batter,x.game_pk)/V,game=100*comp(v,x.game_pk,x.ab)/V))
            print('  %s v %s n %5d: %s; %s | %s; %s | %s || %s'%(PS[p],'LR'[s],len(x),f(yy[:3]),f(yy[3:]),f(np.percentile(x.ra,Q),'%.0f'),f(np.percentile(x.rd,Q),'%.0f'),*[', '.join('%s %.0f'%kv for kv in q.items()) for q in t]))
    pd.concat(R).to_pickle('/root/w/res621.pkl'); print('ctx has',list(c.columns))
