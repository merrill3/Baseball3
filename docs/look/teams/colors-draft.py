import re,sys
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]
T=[re.findall(r"'([^']*)'",l) for l in open(S+'/t.txt')]
cur={t[0]:(t[4],t[5]) for t in T}; city={t[0]:t[1] for t in T}; nick={t[0]:t[2] for t in T}
new={ # code: (nick, main, second)
'ATL':('Hammers','#6B1F2E','#B9C0C6'),'PHI':('Bolts','#14264A','#FFD21F'),'DET':('Mustangs','#D31F2B','#D5D9DD'),'MI':('Lumberjacks','#2E5B38','#C8202F'),'WI':('Choppers','#4F2F1F','#EFE3C8'),
'LA4':('Condors','#26211F','#C9472B'),'SF':('Redwoods','#23452F','#A4533A'),'MTL':('Owls','#1B2F6E','#F3F1E6'),'BOS':('Harpoons','#1F5F5B','#EFE6D2'),'VA':('Foxhounds','#C8272D','#C9A56B'),'PA':('Stags','#5A3A22','#E2B34B'),
'CHD':('Gales','#7DB8E0','#C8202F'),'LAT':('Riptide','#12355B','#35C2C9'),'SLC':('Racers','#EE6A1F','#1D2B45'),'LV':('Dealers','#1A1A22','#FF3EA5'),'NM':('Invaders','#2B1F4D','#7CE04A')}
fix={'CHE':('Els','#2B6CB0','#B9BEC4'),'TOR':('Raccoons','#1F3A5F','#A9AFB4'),'OKC':('Twisters','#2C3B50','#D9653B'),'IND':('Pit Crew','#232323','#F4F4F2'),'SEA':('Freeze','#A9D5E6','#1D4D3A')}
if len(sys.argv)>2: exec(open(sys.argv[2]).read())
D=[('First league: East',['NYB','ORL','ATL','PHI','NSH']),('Central',['CHE','DET','IND','MI','WI']),('West',['LA4','SF','PHX','SEA','MTL']),('Second league: East',['NYC','TOR','BOS','VA','PA']),('Central',['CHD','AUS','OH','OKC','DAK']),('West',['LAT','SD','SLC','LV','NM'])]
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
W,H,k=1500,6*250+20,280
_h=lambda c:[int(c[i:i+2],16) for i in(1,3,5)]
_l=lambda c:sum(w*((v/255)**2.2) for w,v in zip((.2126,.7152,.0722),_h(c)))
def ratio(a,b):
    L=sorted((_l(a),_l(b))); return (L[1]+.05)/(L[0]+.05)
o=Image.new('RGB',(W,H),'#F6F5F1'); d=ImageDraw.Draw(o)
for r,(n,L) in enumerate(D):
    y=r*250+14; d.text((24,y),n,font=F(20),fill='#444')
    for c,t in enumerate(L):
        x=24+c*294; tag='NEW' if t in new else 'CHANGED' if t in fix else ''
        nm,a,b=new.get(t) or fix.get(t) or (nick[t],*cur[t])
        y0=y+32
        # jersey
        P=[(60,8),(100,0),(118,12),(142,12),(160,0),(200,8),(236,56),(206,78),(190,58),(190,136),(70,136),(70,58),(54,78),(24,56)]
        d.polygon([(x+p,y0+q) for p,q in P],fill=a,outline='#0003'[:4]); d.line([(x+100,y0),(x+118,y0+13),(x+142,y0+13),(x+160,y0)],fill=b,width=6); d.line([(x+24,y0+56),(x+54,y0+78)],fill=b,width=7); d.line([(x+236,y0+56),(x+206,y0+78)],fill=b,width=7)
        if t=='IND':
            for (ax,ay),(bx,by) in (((100,0),(118,13)),((142,13),(160,0)),((24,56),(54,78)),((236,56),(206,78))):
                for i in range(6): d.line([(x+ax+(bx-ax)*i/6,y0+ay+(by-ay)*i/6),(x+ax+(bx-ax)*(i+1)/6,y0+ay+(by-ay)*(i+1)/6)],fill=('#FFFFFF','#000000')[i%2],width=8)
        s=24
        while d.textlength(nm,font=F(s))>112: s-=1
        d.text((x+130,y0+62),nm,font=F(s),fill=b if ratio(a,b)>=3 else '#FFFFFF' if ratio(a,'#FFFFFF')>=3 else '#1C1C1C',anchor='mm')
        d.text((x+130,y0+154),f'{city[t]} {nm}',font=F(14),fill='#222',anchor='mm')
        if tag: d.text((x+130,y0+176),tag,font=F(12),fill='#C8202F' if tag=='NEW' else '#1F4FB5',anchor='mm')
o.save(S+'/colors.png')
import itertools,colorsys
allc={t:(new.get(t) or fix.get(t) or (nick[t],*cur[t])) for t in cur}
h=lambda c:[int(c[i:i+2],16) for i in(1,3,5)]
def lum(c): return sum(w*((v/255)**2.2) for w,v in zip((.2126,.7152,.0722),h(c)))
for t,(n,a,b) in allc.items():
    L=sorted((lum(a),lum(b))); cr=(L[1]+.05)/(L[0]+.05)
    if cr<3: print('hard to read',n,round(cr,1))
near=[(sum((p-q)**2 for p,q in zip(h(allc[s][1]),h(allc[t][1])))**.5,allc[s][0],allc[t][0]) for s,t in itertools.combinations(allc,2)]
print(sorted(near)[:8])
for n,L in D: print(n,sorted((round(sum((p-q)**2 for p,q in zip(h(allc[s][1]),h(allc[t][1])))**.5),allc[s][0],allc[t][0]) for s,t in itertools.combinations(L,2))[0])
