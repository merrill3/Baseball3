# MLB's seven fielders by batter's side (r24arch/data/mlb-spots.csv, 2024 to 2026, every runner state weighed by its plate appearances), as BALL.spots.   python3 mlbspots.py OUT.json
import pandas as pd,json,sys; d=pd.read_csv(__file__.rsplit('/',2)[0]+'/r24arch/data/mlb-spots.csv'); O={}
for (b,p),x in d.groupby(['bat_side','pos']): O.setdefault(b,{})[p]=[round(float((x.feet*x.n).sum()/x.n.sum()),1),round(float((x.degrees*x.n).sum()/x.n.sum()),2)]
json.dump(O,open(sys.argv[1],'w')); print(O)
