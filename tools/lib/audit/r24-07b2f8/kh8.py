# 7b2f8 (631), 2: the plays run again with only the hits' reading changed: MLB's rows Kd are everything tracked; Kh the same with a ball through along its WRITTEN direction. Uh, Wh: P0's and today's own plays with a ball through on its true line, for the zero of that mixed reading.   run.py kh8.py MAKE | READ
import sys; A=sys.argv[1]; Y9=sys.argv[2:]; sys.argv=['man.py','READ']; exec(open('man.py').read().split("if __name__")[0]); f3=lambda v:s4(v,'%+.1f')
q=pd.read_pickle('/root/w/q.pkl'); at=pd.Series(np.arange(len(q)),q.ab).groupby(level=0).first()
if A=='MAKE':
    for z,s in (('Kh','Kd'),('Uh','Ud'),('Wh','Wd')):
        m=pd.read_pickle('/root/w/w%s.pkl'%s); x=np.fromfile('/root/w/%s.f32'%s,'f4').reshape(-1,7); st=np.fromfile('/root/w/st%s.f32'%s,'f4').reshape(-1,16); t=(m.st==0).values; g=q.p.values[at[m.ab].values] if z=='Kh' else np.degrees(np.arctan2(m.ix_,m.iy_)).values; was=m.own.copy(); x[t,2]=g[t]; x[t,6]=200.; m.loc[t,'own']=(m.deep*np.sin(np.radians(np.clip(g-m.ds,-60,60))))[t]
        x.tofile('/root/w/%s.f32'%z); st.tofile('/root/w/st%s.f32'%z); m.to_pickle('/root/w/w%s.pkl'%z); d=(m.own-was)[t]; print(z,len(m),'balls through moved, feet: mean %.1f sd %.1f; third short second %s'%(d.mean(),d.std(),f3([d[m.pos[t]==p].mean() for p in (5,6,4)])))
    sys.exit()
for w,a in (('Uh','P0'),('Wh','v0')): print('zero,',a,'on its own plays, hits on their true line:',' ; '.join('%s %s'%('-'.join(map(str,y)),sh(read(w,a,'d',y))) for y in ((2024,2025),(2026,))))
for a in (('v0','P0','N1') if len(Y9)==0 else Y9):
    for w,n in (('Kd','everything tracked'),('Kh','hits as written')): print('MLB\'s plays, %-3s %-18s'%(a,n),' ; '.join('%s %s'%('-'.join(map(str,y)),sh(read(w,a,'d',y))) for y in ((2024,),(2025,),(2026,))))
# 4: second toward first, the same rows, by whom our ball through would be charged to: Savant's shares by direction, or whoever came nearest
m=rows('Kd'); fw=m.own.values
for a in ('v0','P0','N1'): print('second toward first on MLB\'s own plays, %-3s feet 10 15 20 25 up: '%a,' ; '.join('%s: by shares %s, nearest %s'%('-'.join(map(str,y)),*[' '.join('%+.1f (%.1f)'%read('Kd',a,c,y,(fw>=l)&(fw<h_),m)[2][:2] for l,h_ in ((10,15),(15,20),(20,25),(25,40))) for c in 'dn']) for y in ((2024,2025),(2026,))))
