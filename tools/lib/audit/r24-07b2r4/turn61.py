# 7b2r4 (561): the turn at a base from published runs (MLB.com's Statcast lists; mph and seconds as printed; * speed on the play not printed, his season's about 30): time = box + the start's shape + feet / his speed + turns. Left over a turn.   python3 turn61.py
R=[('B. Buxton, triple, 2017',10.52,30.8,270,2,0),('B. Buxton, inside the park, 2017',13.85,30.9,360,3,0),('C. Carroll, triples, 2023-24 *',10.85,30.0,270,2,1),('P. Crow-Armstrong, inside the park, 2024 *',14.08,30.0,360,3,1)]
for n,t,v,d,k,l in R:
    o=[(t-(.525-.0345*(min(v,30.2)-27.5)-.12*l)-s-d/v)/k for s in (.65,.74,.85)]; print('%-44s %.2f s: a turn costs %.2f (%.2f to %.2f with the start .85 to .65); ours .12'%(n,t,o[1],o[2],o[0]))
