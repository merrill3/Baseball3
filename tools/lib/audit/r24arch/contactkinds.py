# Is missing one skill or several? Hitters by misses a swing in fifths (all results beside), a hitter's misses by kind and how they go together (each from the other half of the games, corrected for noise), and what a hitter who misses less does with it by strikes; MLB beside ours (state.md 517d).   python3 -I contactkinds.py [DIR ..]
import pandas as pd,numpy as np,glob,sys
H={'single','double','triple','home_run'};KS={'strikeout','strikeout_double_play'}
OUT=KS|{'field_out','grounded_into_double_play','force_out','double_play','field_error','fielders_choice','fielders_choice_out','triple_play'}
cols='game_pk batter balls strikes pitch_type release_speed plate_x plate_z sz_top sz_bot events launch_speed bunt swing whiff foul inplay'.split(); FB=['FF','SI','FC']
def read(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=cols,low_memory=False) for p in ps]); d=d[(d.bunt!=1)&d.plate_x.notna()]
    for c in cols:
        if c not in('pitch_type','events'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['odd']=pd.factorize(d.game_pk,sort=True)[0]%2; return d
def go(n,L):
    P=[];Q=[];S2=[];Z=[]
    for y,ps in enumerate(L):
        d=read(ps); e=d.events; iz=(d.plate_x.abs()<=.83)&(d.plate_z>=d.sz_bot-.12)&(d.plate_z<=d.sz_top+.12); fb=d.pitch_type.isin(FB); sw=d.swing==1
        t=pd.DataFrame(dict(b=d.batter,sw=sw,wh=d.whiff==1,fo=d.foul==1,ip=d.inplay==1,H=e.isin(H),K=e.isin(KS),AB=e.isin(OUT|H),HR=e=='home_run',BB=e=='walk',PA=e.isin(OUT|H|{'walk','hit_by_pitch','sac_fly'}),oz=~iz,ch=~iz&sw)).groupby('b').sum(); t=t[t.PA>=300]; t['m']=t.wh/t.sw; t['f']=pd.qcut(t.m,5,labels=False)
        P.append(t.groupby('f').sum().assign(n=t.groupby('f').size())); q=np.percentile(100*t.m,[5,25,50,75,95]); Z.append(list(q)+list(np.percentile(1000*(t.H/t.AB),[5,25,50,75,95])))
        for nm,k in (('fast, zone',fb&iz),('fast, off',fb&~iz),('slow, zone',~fb&iz),('slow, off',~fb&~iz)):
            u=d[sw&k].groupby(['batter','odd']).whiff.agg(['mean','size']).unstack(); u=u[(u['size']>=25).all(axis=1)]; r=u['mean']-u['mean'].mean(); r.columns=[f'{nm}{c}' for c in (0,1)]; Q.append((y,nm,r))
        for st in (0,1,2):
            k=d[sw&(d.strikes==st)]; S2.append((st,100*k.whiff.mean(),100*k.foul.mean(),100*k.inplay.mean(),100*(k.foul.sum()/(k.foul.sum()+k.inplay.sum()))))
        u=d[sw].groupby('batter')[['whiff','foul','inplay']].mean()
    p=sum(P); print('\n'+n); z=np.mean(Z,0); print('  hitters 300+ PA, 5 25 50 75 95th: misses a swing '+' '.join('%.1f'%v for v in z[:5])+' | average '+' '.join('.%03.0f'%v for v in z[5:]))
    print('  fifths by misses a swing, fewest first: misses | fouls | in play (of swings) | K | BB | HR (of PA) | average | on balls in play | hits a ball hit, homers too | chases')
    for f,r in p.iterrows(): print('   %4.1f %4.1f %4.1f | %4.1f %4.1f %4.2f | .%03.0f .%03.0f .%03.0f | %4.1f'%(100*r.wh/r.sw,100*r.fo/r.sw,100*r.ip/r.sw,100*r.K/r.PA,100*r.BB/r.PA,100*r.HR/r.PA,1000*r.H/r.AB,1000*(r.H-r.HR)/(r.AB-r.K-r.HR),1000*r.H/(r.AB-r.K),100*r.ch/r.oz))
    N=['fast, zone','fast, off','slow, zone','slow, off']; F={k:pd.concat([r.assign(y=y).set_index('y',append=True) for y,m,r in Q if m==k]) for k in N}; J=pd.concat(F.values(),axis=1).dropna()
    c=lambda a,b:np.cov(J[a],J[b])[0,1]; V={k:c(k+'0',k+'1') for k in N}
    print('  misses by kind: true spread, points: '+' | '.join('%s %.1f'%(k,100*V[k]**.5) for k in N)); print('  how the kinds go together (noise taken out):')
    for i,a in enumerate(N): print('   %-11s'%a,' '.join('%5.2f'%((c(a+'0',b+'1')+c(a+'1',b+'0'))/2/(V[a]*V[b])**.5) for b in N[:i+1]))
    s=pd.DataFrame(S2).groupby(0).mean(); print('  by strikes: misses, fouls, in play, fouls among touched: '+' | '.join('%d: %.1f %.1f %.1f, %.1f'%((k,)+tuple(r)) for k,r in s.iterrows()))
go('MLB',[sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)) for y in (2024,2025,2026)])
if len(sys.argv)>1: go('ours',[glob.glob(p+'/pitches-*') for p in sys.argv[1:]])
