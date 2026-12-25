# Savant's misses over (below 0) and under the ball by type, 2025 and 2026 beside each other: fair, foul, whiff, all hit; share in play at each inch (state.md 510a).   python3 misszmlb.py
import json,os,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); B=json.load(open(H+'/out/missz.json')); K=np.arange(-8,9)
def z(y,c,t): o=np.zeros(17); [o.__setitem__(r['bin']+8,o[r['bin']+8]+r['n']) for r in B[f'{y}|{c}|{t}']['z'] if abs(r['bin'])<=8]; return o
ms=lambda v:'%5.2f %4.2f'%((v*K).sum()/v.sum(),np.sqrt((v*K*K).sum()/v.sum()-((v*K).sum()/v.sum())**2)); print('mean and spread, inches, 2025 | 2026                         share of balls hit that stay in play at -2 -1 0 1 2 3, 2025 / 2026')
for t in ['']+'FF SI FC SL ST CU CH FS'.split():
    r=[]; q=[]
    for y in(2025,2026): f,g,w=(z(y,c,t) for c in(2,4,9)); r.append('fair %s foul %s hit %s all swings %s'%(ms(f),ms(g),ms(f+g),ms(f+g+w))); q.append(' '.join('%2.0f'%x for x in(100*f/np.maximum(1,f+g))[6:12]))
    print('%-3s'%(t or 'all'),' | '.join(r)); print('      in play',' / '.join(q))
