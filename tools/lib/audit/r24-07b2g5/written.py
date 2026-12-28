# 7b2g5, after ruling 615a: our directions exact, and written the way MLB's are (an infielder's ball, 1B to SS, on the middle of its 15 ft square and spread over it: lib72's rule). The wrong 5 degrees, balls near the lines, and the tie of direction to the pitch's height.   PYTHONPATH=../r24-07b2g4 python3 -W ignore written.py ARM ..
import sys; ARMS_=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'../r24-07b2g4'); from dd import *
M=mlb(); G=lambda v:np.round(v/15)*15; GY=lambda v:G(v-.5)+.5; ZE=[1.9,2.4,2.9]
sw=pd.read_pickle('/root/w/sw.pkl').rename(columns={'z':'plate_z'}); print('swing file columns:',[c for c in sw.columns if c in('plate_z','game_pk','at_bat_number','pitch_number','z')])
sw=sw[sw.plate_z.notna()].sort_values([c for c in ('game_pk','at_bat_number','pitch_number') if c in sw.columns]).drop_duplicates(['game_pk','at_bat_number'],keep='last')[['game_pk','at_bat_number','plate_z']]; M=M.merge(sw,on=['game_pk','at_bat_number'],how='left')
def get(a):
    o=[]
    for s in (104,105,106,107):
        d=pd.DataFrame(np.fromfile('/root/w/s9/%s-%d.f32'%(a,s),'f4').reshape(-1,9).astype('f8'),columns='ev la0 L foul park who x y g'.split()); w=pd.DataFrame(np.fromfile('/root/w/ours/%s-%d.f32'%(a,s),'f4').reshape(-1,47).astype('f8'),columns=OC+['aim','usual','lands']).rename(columns={'lands':'land'})[['ev','la','land','z','r']]
        w=w[w.r==3].reset_index(drop=True); a1,b1=(d.ev*10).round().astype(int)*10000+(d.la0*10).round().astype(int),(w.ev*10).round().astype(int)*10000+(w.la*10).round().astype(int)
        import difflib; i=j=0; I,J=[],[]; a1,b1=a1.values,b1.values   # the two records in the order played: step over what only one holds
        while i<len(a1) and j<len(b1):
            if a1[i]==b1[j]: I.append(i); J.append(j); i+=1; j+=1; continue
            for k in range(1,60):
                if i+k<len(a1) and a1[i+k]==b1[j]: i+=k; break
                if j+k<len(b1) and b1[j+k]==a1[i]: j+=k; break
            else: i+=1; j+=1
        got=len(I)/len(b1); d=d.iloc[I].reset_index(drop=True); d['z'],d['land']=w.z.values[J],w.land.values[J]; d.attrs={}; d['got']=got; o.append(d)
    d=pd.concat(o,ignore_index=True); d=d[(d.foul==0)&~d.park.isin([-1])].copy(); q=np.random.default_rng(5); i=d.who.between(2,5)&d.x.notna(); s=np.where(d.L==1,1,-1); e=d.land*np.where(d.L==1,1,-1); u=np.degrees(np.arctan2(G(d.x)+q.uniform(-7.5,7.5,len(d)),GY(d.y)+q.uniform(-7.5,7.5,len(d))))
    d['exact']=e*s; d['written']=np.where(i,u,e)*s; d['R']=d.L==0; d['la']=rnd(d.la0); d['inf']=i; return d
Y=(2024,2025,2026); md=lambda q,c,z:[q[c][np.digitize(q[z],ZE)==j].median() for j in range(4)]
for a in ARMS_:
    d=get(a); print('\n#### %s: balls of the season matched %.1f of 100; infielders\' balls %.0f of 100 hard low ones'%(a,100*d.got.mean(),100*sel(d,'low','85 up').inf.mean()))
    for l in ('low','mid','air'):
        for R in (True,False): u=sel(d,l,'85 up' if l=='low' else 'hard',R); m={y:sel(M[M.yr==y],l,'85 up' if l=='low' else 'hard',R) for y in Y}; print('  %s %-5s hard, wrong 5 degrees: exact %s | written %s | within 5 of a line, of 1,000: exact %s written %s MLB %s'%(l,'right' if R else 'left',T([off(u.exact,m[y].land) for y in Y],'%.0f'),T([off(u.written,m[y].land) for y in Y],'%.0f'),*[T([1000*((v>=40)&(v<=47)).mean(),1000*((v<=-40)&(v>=-47)).mean()],'%.0f') for v in (u.exact,u.written)],' / '.join(T([1000*(m[y].land>=40).mean(),1000*(m[y].land<=-40).mean()],'%.0f') for y in Y)))
    for R in (True,False):
        u=sel(d[d.z.notna()],'low','85 up',R); print('  hard low %-5s middle direction by height (under 1.9, 2.4, 2.9, over): exact %s written %s | MLB %s'%('right' if R else 'left',T(md(u,'exact','z'),'%+.1f'),T(md(u,'written','z'),'%+.1f'),' / '.join(T(md(q,'land','plate_z'),'%+.1f') for q in (sel(M[(M.yr==y)&M.plate_z.notna()],'low','85 up',R) for y in Y))))
