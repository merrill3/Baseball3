# MLB's seven fielders by batter's side and runners (0 nobody, 1 first only, 27 any other), 2024 to 2026, as BALL.spotsOn.   python3 spotson.py OUT.json
import pandas as pd,json,sys; d=pd.read_csv(__file__.rsplit('/',2)[0]+'/r24arch/data/mlb-spots.csv'); O={}
for (r,b,p),x in d.groupby(['runners','bat_side','pos']): O.setdefault(str(r),{}).setdefault(b,{})[p]=[round(float((x.feet*x.n).sum()/x.n.sum()),1),round(float((x.degrees*x.n).sum()/x.n.sum()),2)]
json.dump(O,open(sys.argv[1],'w')); [print(r,b,O[r][b]) for r in O for b in O[r]]
