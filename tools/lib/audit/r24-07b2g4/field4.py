# 7b2g4 part 4: seasons, g8 against the candidate: low balls through, outs, infield hits; all balls in play; and launch by direction (MLB's own chance to get through on our balls).   python3 -W ignore field4.py CAND
import sys; sys.argv,A_=[sys.argv[0]],sys.argv[1]
sys.path.insert(0,'../r24-07b2f6'); src=open('../r24-07b2f6/seas605.py').read().split('\nN=')[0].replace('545,546,547,548','104,105,106,107'); exec(src); AR=('g8',A_)
for x in (9.5,10):
    R={a:np.array([low(one(a,s),x) for s in S]) for a in AR}; print('launch under',x,': through | outs of 100 | infield hits | hits | errors of 100 | double plays of 100 chances')
    for a in AR: print('  %-4s'%a,' | '.join('%.1f'%v for v in R[a].mean(0)))
    d=R[A_]-R['g8']; print('  less ',' | '.join('%+.1f (%.1f)'%(v,e) for v,e in zip(d.mean(0),d.std(0,ddof=1)/2)))
def al(d): i=d.code<11; return [len(d),1000*d.hit.mean(),1000*(d.hit&i).sum()/i.sum(),(d.code==11).sum()/4860,(d.code==9).sum()/4860]
R={a:np.array([al(one(a,s)) for s in S]) for a in AR}; print('balls in play | hits of 1,000 | without homers | homers a team-game | doubles'); [print('  %-4s'%a,' | '.join('%.3f'%v for v in R[a].mean(0))) for a in AR]; d=R[A_]-R['g8']; print('  less ',' | '.join('%+.3f (%.3f)'%(v,e) for v,e in zip(d.mean(0),d.std(0,ddof=1)/2)))
