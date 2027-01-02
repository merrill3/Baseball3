# 7b2y3c3 (741): READ, NOT GATED (the architect's row, asked before any fresh season): games won by the home club of 100 and runs a game, home less visitors, each arm; the error is the larger of the games' and the four seasons'. From the recorded pitches (the score after each); checked against the game lines' own runs.   SEEDS=".." python3 -I -W ignore home741.py ARM ..
import os,sys,glob,json,numpy as np,pandas as pd
SE=os.environ['SEEDS'].split()
for a in sys.argv[1:]:
    W=[]; D=[]; A=[]; tie=off=0
    for s in SE:
        q=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','inning_topbot','post_bat_score']) for f in sorted(glob.glob('/root/w/r740/%s-%s/pitches-*.tsv.gz'%(a,s)))])
        g=q.groupby(['game_pk',q.inning_topbot.astype(str).str[:3].str.lower()]).post_bat_score.max().unstack(); d=(g['bot']-g['top']).values; r=sum(json.loads(l)['runs'] for l in open('/root/w/r740/%s-%s.ev'%(a,s)) if l.startswith('{"k":"game"'))
        off+=r-np.nansum(g.values); tie+=(d==0).sum(); d=d[d!=0]; W.append(100*(d>0).mean()); D.append(d.mean()); A.append(d)
    x=np.concatenate(A); f=lambda v,e:max(e,np.std(v,ddof=1)/len(v)**.5)
    print('%-9s home won %.1f (%.1f) [%s] | runs, home less visitors %+.3f (%.3f) [%s] | %d games; level by this count and left out %d, runs not seen %d'%(a,np.mean(W),f(W,50/len(x)**.5),' '.join('%.1f'%v for v in W),np.mean(D),f(D,x.std()/len(x)**.5),' '.join('%+.2f'%v for v in D),len(x),tie,off))
