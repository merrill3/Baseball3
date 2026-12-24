# Writes swing-more.js for swing.html: the plain batter as he was (an older commit), the ends of the stance dials and a few generated hitters, on the live body.   python export_swing.py OLD_COMMIT     (numpy, scipy; after export.py, whose moments it uses)
import sys,os,subprocess,tempfile,base64,json,random,numpy as np
sys.dont_write_bytecode=True; HERE=os.path.dirname(os.path.abspath(__file__)); OLD=sys.argv[1]; SRC='docs/design/graphics/player/'; git=lambda *a:subprocess.run(['git','-C',HERE,*a],check=True,capture_output=True).stdout
s=open(os.path.join(HERE,'motion-data.js')).read(); LIVE=json.loads(s[s.index('window.LIVE=')+12:].strip().rstrip(';')); T=LIVE['moves']['swing']; PTS=LIVE['points']
def rows(M,st):
    R=[]
    for t in T:
        J=M.swing(t,**st); r=[*np.concatenate([J[k] for k in PTS])*100]
        for x in'FB': r+=[*J['foot'+x][0]*100,J['foot'+x][1]*50,J['foot'+x][2]*50]
        for k in('look','sl','hl'): r+=[*J[k]*1e4]
        R.append(r+[*J['bat'][0]*100,*J['bat'][1]*1e4,J['letgo']*1e4])
    k,b=M.swing(0,**st)['bat']; return base64.b64encode(np.round(np.array(R,float)).astype('<i2').tobytes()).decode(),[round(float(x),2) for x in k+b*28]
def add(out,n,M,st,look={},bats='R',**more): d,c=rows(M,st); out[n]=dict(of='plain',look=look,bats=bats,throws='R',swing=d,contact=c,**more)
out={}
if __name__=='__main__':
    P=os.path.join(HERE,'..','player'); tmp=tempfile.mkdtemp(); top=git('rev-parse','--show-toplevel').decode().strip()
    for f in git('-C',top,'ls-tree','--name-only',OLD,SRC).decode().split():
        if f.endswith(('.py','.json')): open(os.path.join(tmp,os.path.basename(f)),'wb').write(git('show',f'{OLD}:{f}'))
    sys.path.insert(0,tmp); import motion; add(out,'before',motion,{})
    for m in('motion','params','stance','limits','guard','hold'): sys.modules.pop(m,None)
    sys.path[0]=P; import motion as M,guard
    import params as PR
    for n,st in {**{k:v for k,v in PR.TYPES.items() if k!='middle'},'high':dict(high=5),'low':dict(high=-5,onehand=1),'tall':dict(settle=1.7),'deep':dict(settle=.1,hold=.12)}.items(): q,c,_=guard.hold(st); add(out,n,M,q); print(n,c or 'as asked')
    WHO={}; exec(open(os.path.join(P,'players.py')).read()); r=random.Random(11)
    C=[from_engine(dict(id=f'show{i}',bats='L' if i%3==0 else 'R',batSpeed=r.gauss(71.7,2.6),swingPath=r.gauss(0,1))) for i in range(30)] #  six of thirty, picked to differ from each other, not a fair sample
    F=lambda w:np.array([(w['swing'][k]-PR.PARAMS[k][3])/(PR.PARAMS[k][4] or .5) for k in('feet','angle','depth','tilt','kick','crouch','hands','early','onehand','bat','stride','out','settle','high')]); sel=[0]
    while len(sel)<6: sel.append(max((i for i in range(30) if i not in sel),key=lambda i:min(np.linalg.norm(np.clip(F(C[i])-F(C[j]),-2,2)) for j in sel)))
    for i,j in enumerate(sel,1):
        w=C[j]; q=w['swing']; print(w['gave']); add(out,f'h{i}',M,q,w['look'],w['bats'],says=f"feet {q['feet']:.0f} in, {abs(q['angle']):.0f}° {'open' if q['angle']>0 else 'closed'}, {q['batspeed']:.0f} mph, {'tall' if q['settle']>1.15 else 'deep' if q['settle']<.8 else 'middling'} finish, {'one hand' if q['onehand'] else 'two hands'}"); print(i,out[f'h{i}']['says'])
    js='// Made by export_swing.py; before is the plain batter at commit '+OLD+'. Do not edit by hand.\nObject.assign(window.LIVE.players,'+json.dumps(out,separators=(',',':'))+');\n'; open(os.path.join(HERE,'swing-more.js'),'w').write(js); print(len(js),'bytes')
