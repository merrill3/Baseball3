# 7b2g1f part 3: the sinker's gap (= left-handers' sinkers met deeper than right-handers', both sides of hitter; hitter held; place and mph under his fastball held). Each candidate alone, its worth free but the same for all four pairs, and the same for every pitcher; what it leaves of the gap; errors by hitters and by PITCHERS; its worth inside each pair.   python3 -W ignore cand.py [2026] [kind 0-5]
from sinker0 import *
KK=next((int(a) for a in sys.argv[1:] if a in list('02345')),1)
a=pd.read_pickle('/root/w/setfor.pkl')[['pitcher','stand','p_throws','pitch_type','game_year','release_speed']]; a['yr']=a.game_year.astype(int); a=a[a.yr.isin(Y)]; a['R']=a.stand=='R'
fz=a[a.pitch_type.isin(['FF','SI'])]; HU=fz.groupby(['yr','p_throws']).release_speed.mean(); fb=fz.groupby(['yr','pitcher']).release_speed.mean()
g=a.groupby(['yr','pitcher','R']); n=g.size(); mixs={nm:a.pitch_type.isin(t).groupby([a.yr,a.pitcher,a.R]).mean() for nm,t in dict(sl=['SL','ST','SV'],si=['SI'],ff=['FF'],ch=['CH','FS'],cu=['CU','KC','CS']).items()}
q=d[d.k==KK].copy(); ky=pd.MultiIndex.from_arrays([q.yr.astype(int),q.pitcher,q.R])
for nm,s in mixs.items(): q['m_'+nm]=s.reindex(ky).values
q['n_']=n.reindex(ky).values; q['hu']=[HU[(y,'L' if l else 'R')] for y,l in zip(q.yr.astype(int),(q.R!=q.same))]; q['fbrel']=q.fb-q.hu; q=q[q.n_>=100].copy(); q['lhp']=(q.R!=q.same)*1.; q['sl_own']=q.m_sl
f=pd.read_pickle('/root/w/lead.pkl')[['yr','pitcher','R','k','tow']]; f=f[f.k.isin([0,1])&f.yr.isin(Y)].groupby(['yr','pitcher','R']).tow.mean(); q['dt']=(q.tow-f.reindex(pd.MultiIndex.from_arrays([q.yr,q.pitcher,q.R])).values); q=q[q.dt.notna()].copy()
q['si_ff']=q.v-q.ff.fillna(q.v); q['noff']=q.ff.isna()*1.; q['release_extension']=q.release_extension.fillna(q.release_extension.mean())
base=['ins','z','gap']; C=lambda c:q[c].values.astype(float)
def go(l,X,nm=None,sub=None,quiet=False,hold=True):
    z=q if sub is None else q[sub]; ix=slice(None) if sub is None else np.asarray(sub); V=lambda c:z[c].values.astype(float); B=[S(V('ins'),8),S(V('z'),8),S(V('gap'),6),(z.same.values*1.)[:,None]]; X0=[np.asarray(x)[ix].reshape(len(z),-1) for x in X]; k=sum(x.shape[1] for x in X0); M=dem(z,np.column_stack(B+X0+[V('lhp')*np.where(z.R,1,1)])); y=dem(z,V('front')[:,None])[:,0]
    I=np.linalg.pinv(M.T@M); b=I@(M.T@y); e=y-M@b; o=[]
    for c in (z.id,z.pitcher): h=pd.factorize(c)[0]; U=np.zeros((h.max()+1,M.shape[1])); np.add.at(U,h,M*e[:,None]); o.append(np.sqrt(np.diag(I@(U.T@U)@I)))
    s=' '.join('%+.3f (%.3f)'%(b[-1-k+j],o[1][-1-k+j]) for j in range(k)) if 0<k<=3 else ''
    if not quiet: print('  %-58s LHP less RHP %+.2f (hitters %.2f, pitchers %.2f) = gap %+.2f | worth %s'%(l,b[-1],o[0][-1],o[1][-1],2*b[-1],s),flush=True)
    return b,o
if __name__=='__main__':
    print('##',Y,KN[KK],len(q),'touched, %d pitchers left-handed, %d right-handed'%(q[q.lhp==1].pitcher.nunique(),q[q.lhp==0].pitcher.nunique())); print('means RHP/LHP:',{c:(round(q[q.lhp==0][c].mean(),2),round(q[q.lhp==1][c].mean(),2)) for c in ('fb','hu','fbrel','m_sl','m_si','m_ff','m_ch','dt','si_ff','noff','rise')}); own=q.same.values*1.
    go('nothing more',[]); go('his fastball as thrown',[C('fb')]); go('(g) his fastball against his hand\'s usual',[C('fbrel')])
    go('(a) sliders and sweepers to that side, a whole share',[C('m_sl')]); go('    sinkers to that side',[C('m_si')]); go('    four-seamers',[C('m_ff')]); go('    changeups',[C('m_ch')]); go('    the four shares',[C(c) for c in ('m_sl','m_si','m_ff','m_ch')])
    st=C('strikes'); go('(b) the count, 11 numbers',[np.column_stack([((q.strikes==s)&(q.balls==b))*1. for s in range(3) for b in range(4)][1:])])
    go('(c) bat speed (its own result)',[C('bat_speed')]); go('(f) sideways past his fastball x inside; and itself',[C('dt')*C('ins')/10,C('dt')/10]); go('    where: side in steps x own hand',[S(C('ins'),8)*own[:,None]]); go('    break toward x inside',[C('tow')*C('ins')/10]); go('    crossing angle x inside',[C('hin')*C('ins')]); go('    rise',[C('rise')]); go('    drop at the plate',[C('vaa')]); go('    release height; extension',[C('release_pos_z'),C('release_extension')]); go('    mph under his four-seamer; has none',[C('si_ff'),C('noff')])
    go('all but bat speed',[C('fbrel'),C('m_sl'),C('m_si'),C('m_ff'),C('m_ch'),C('dt')*C('ins')/10,C('rise'),C('release_pos_z'),C('release_extension'),C('si_ff'),C('noff')])
    print('worth inside each pair (error by pitchers): his fastball against the usual; slider share; sinker share; rise')
    for nm,R,s in PR:
        w=((q.R==R)&(q.same==s)).values; o=[]
        for c in ('fbrel','m_sl','m_si','rise'): b,e=slope(q[w],[c]); o.append('%s %+.2f (%.2f)'%(c,b[0],e[0]))
        print('   ',nm,' | '.join(o))
