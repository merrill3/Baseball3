# 7b2y3a (729): 645's join (mlb645.py) with one more column, the runs in fact to the end of the half.   python3 -I -W ignore mlb729.py > out/mlb729.txt
import os
H=os.path.dirname(os.path.abspath(__file__)); f=H+'/../r24-07b2y/mlb645.py'; t=open(f).read()
def put(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
put("A=A[A.type=='regular'].copy();","A=A[A.type=='regular'].copy(); A['rest']=A.runs[::-1].groupby([A.gid,A.inn,A.half]).cumsum()[::-1];")
put("'runs','occ2','outs2','w']].to" if "'runs','occ2','outs2','w']].to" in t else "['occ','outs','ev','ends','bend','runs','occ2','outs2','w']","['occ','outs','ev','ends','bend','runs','occ2','outs2','w','rest']")
put("['game_pk','inning','h','k','ev','ends','bend','runs','occ2','outs2','w']","['game_pk','inning','h','k','ev','ends','bend','runs','occ2','outs2','w','rest']")
put("H=os.path.dirname(os.path.abspath(__file__))","H=%r"%os.path.abspath(H+'/../r24-07b2y'))
p='/root/w/tool/mlb645rest.py'; open(p,'w').write(t); os.execvp('python3',['python3','-I','-W','ignore',p])   # a file of its own: the parallel readers need one
