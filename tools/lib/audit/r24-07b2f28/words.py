# 7b2f28 (697), part 2, MLB's side: balls off the pitcher by who ended with them, his errors' kinds; of 1,000 low balls.   python3 -I -W ignore words.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib28 import *
m=mlb26().join(words()); assert (m.ev==m.ev2).all(); k=lambda q:'%.2f (%s)'%(1000*q.mean(),' '.join('%.2f'%(1000*q[m.y==y].mean()) for y in Y))
P=m.end==1; H=P&m.hit
print('n',len(m)); print('off the pitcher in the words, hits',k(m.offP&m.hit),'other results',k(m.offP&~m.hit)); print('  their hit_location',m[m.offP].man.value_counts().to_dict(),' to whom',m[m.offP].to.value_counts(dropna=False).to_dict())
print('hits counted as his',k(H),'| of them off him, another man ended with it',k(H&m.offP&(m.to!=1)),'| words name him, no deflection',k(H&~m.offP&(m.to==1)),'| neither',k(H&~m.offP&(m.to!=1)))
print('  named on his hits with no deflection by him:',m[H&~m.offP].to.value_counts(dropna=False).to_dict(),' defl by others',int((H&m.defl&~m.offP).sum()))
print('off him to the outfield',k(m.offP&(m.to>=7)),'to second, short',k(m.offP&m.to.isin([4,6])),'to first, third, catcher',k(m.offP&m.to.isin([2,3,5])))
print('errors his',k(P&m.err),'fielding',k(P&m.err&m.fe),'throwing',k(P&m.err&m.te),'missed catch',k(P&m.err&m.ue))
print('outs his, first man after him in the words:',{int(a):round(1000*b/len(m),2) for a,b in m[P&~m.hit&~m.err].nx.value_counts().items()},'| pitcher to a man to first, no double play',k(P&~m.hit&~m.err&m.to1&~m.turn&(m.e!='force_out')))
print('by speed: off him hits; off him outs by another (no force, no double play); his other hits; errors; balls had')
q=P&~m.hit&~m.err&m.to1&~m.turn&(m.e!='force_out'); e=np.digitize(m.ev,[50,60,70,80,90,100])
for i in range(7): z=e==i; print('  %-5s'%ES[i],' | '.join(k(v&z) for v in (m.offP&m.hit,q,H&~m.offP,P&m.err,P)))
print('those outs by bases empty / men on',k(q&(m.bases==0)),k(q&(m.bases>0)),' of 100 off him that were outs, by year',['%.0f'%(100*q[m.y==y].sum()/(q|(m.offP&m.hit))[m.y==y].sum()) for y in Y])
