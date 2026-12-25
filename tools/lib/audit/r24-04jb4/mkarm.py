# Arms from a fit.   python3 mkarm.py LAWS.json NAME OUT_FLIGHT.json OUT_FIELD.json   (flight alone; flight with MLB's spots and legs, 512's patch out)
import json,sys
A='tools/lib/audit/r24-04jb3/arms/'; w=json.load(open(A+'w1.json')); l=json.load(open(A+'toss-legs-spots.json')); L=json.load(open(sys.argv[1]))[sys.argv[2]]; x=dict(w); b=dict(x['BALL.bend']); b.update(W=round(L['W'],2),u0=round(L['u0'],2),at=round(L['at'],2),k=round(L['k'],4),a=round(L['a'],4),drag=round(L['sdrag'],4),sat=round(L['sat'],4),m=round(L['m'],3)); x['BALL.bend']=b; x['BALL.drag']=round(L['drag'],6); x['BALL.lift']=round(L['lift'],6); x['BALL.airPow']=L['dp']
json.dump(x,open(sys.argv[3],'w'),indent=0); y=dict(x); y.update(l); json.dump(y,open(sys.argv[4],'w'),indent=0); print(b,x['BALL.drag'],x['BALL.lift'])
