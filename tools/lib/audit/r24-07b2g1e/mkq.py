# 7b2g1e: writes the outside question from the output files, so no figure is copied by hand.   python3 mkq.py
import re
q={y:open('out/question%s.txt'%s).read().split('\n') for y,s in ((0,''),(1,'26'))}
def rows(lines,near):
    o={}; on=False
    for l in lines:
        if l.startswith('SLOW'): on=not near; continue
        if l.startswith('NEAR'): on=near; continue
        if on and l.startswith('  '):
            n=l[2:36].strip(); p=l[36:].split(' | '); f=lambda s:('too few' if 'few' in s else (lambda m:'%s (%s; %s)'%(' '.join(m.group(1).split()),m.group(2),m.group(3)))(re.search(r'(?:left|right)\s+(.*?)\s*\(([\d.]+); (\d+)\)',s))); o[n]=(f(p[0]),f(p[1]))
    return o
def tab(near):
    a,b=rows(q[0],near),rows(q[1],near); return '\n'.join('%-34s LEFT %-46s RIGHT %-46s'%(k,*a[k])+'\n%-34s LEFT %-46s RIGHT %-46s'%('     2026',*b.get(k,('too few','too few'))) for k in a)
s={y:open('out/seldom%s.txt'%x).read().split('\n') for y,x in ((0,''),(1,'26'))}; kinds='\n'.join('%s:\n%s'%(lab,'\n'.join(l for l in s[y] if ' right +' in l or re.match(r'  (four|sink|cutt|slid|curv|chan)',l))) for y,lab in ((0,'2024 and 2025'),(1,'2026')))
own='\n'.join('%s:\n%s'%(lab,'\n'.join('  '+l.strip().replace(' faces own hand 0 12 18 24 32 60% of pitches:',' own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent:') for l in s[y] if 'hitters bat' in l)) for y,lab in ((0,'2024 and 2025'),(1,'2026')))
sw='\n'.join('%s:\n%s'%(lab,'\n'.join(l for l in s[y] if 'bat_speed' in l)) for y,lab in ((0,'2024 and 2025'),(1,'2026')))
open('../../../../docs/overhaul/r24/gemini/left-on-left-place.md','w').write('''You are helping me find out why left-handed MLB hitters meet a left-handed pitcher's pitches deeper (closer to the body) than right-handed hitters meet a right-handed pitcher's. I'm building a physics-based baseball simulator and want the real cause, not a fitted number for one group. I need your web search (bat-tracking research, vision and motor-control studies, hitting coaches, platoon and playing-time research) and your reasoning, not code. Everything below is measured unless it says "guess". Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
Same hitter, same kind of pitch, same speed, side, height, count, rise, break and release point: a RIGHT-handed hitter meets a right-hander's pitches 1 to 2.4 inches FARTHER OUT IN FRONT than a left-hander's. A LEFT-handed hitter shows only about half an inch of that on fastballs, and on sinkers and breaking balls none, or the other way. The mirror image should be the same, and it isn't. The sinker is the clearest: about +2.1 inches for right-handed hitters, 0.0 for left-handed.

=== DATA ===
MLB Statcast with bat tracking, 2024 and 2025 (444,585 touched swings, bat speed 60 mph up) and 2026 beside (226,249). "Place" = inches in front of the hitter's body where bat meets ball. Every figure is OWN hand less OTHER hand, inside the same hitter, with those things held (each allowed its own worth near the fastball and on slow pitches). Plus = farther out in front (earlier). Five numbers are the 10th, 25th, 50th, 75th and 90th percentile. In brackets: error; number of own-hand balls. Contact only: a missed swing isn't in the tables.

A) By kind of pitch
'''+kinds+'''

B) Pitches more than 3 mph under that pitcher's fastball, by slice
'''+tab(False)+'''

C) Pitches near that pitcher's fastball, by slice
'''+tab(True)+'''

D) By how often the hitter sees their own hand that year (mean, error, number of hitters). The league: left-handed hitters see left-handers on 19 percent of pitches, right-handed hitters see right-handers on 64 percent.
'''+own+'''

E) The same slow swings, own hand less other (bat speed in mph, swing length in feet, tilt in degrees, misses)
'''+sw+'''

=== WHAT I HAVE TRIED ===
1. Release side, release height, arm angle, crossing angle and drop at the plate, break, rise, their products, pitch sequence, how surprising the pitch is, times seen: none closes the gap between the two mirror groups. Learned inside groups, all together take the 24 cells (kind x both hands) from 1.18 to 1.02 inches apart.
2. FOUND, a part: how far a pitch moves sideways past that pitcher's own fastball sets what a foot inside is worth (about 1.1 inches out in front for each foot inside and 10 inches of movement, much the same in all four hand pairs and in 2026). It explains the crossing pattern in B by side of the plate. It is the same for both mirror groups, so it can't explain the gap between them.
3. FOUND, a smaller part: hitters who see more of their own hand meet it farther out (D). Near the fastball that could explain nearly half the gap between the groups; on slow pitches about a tenth. The same hitter from one year to the next says +0.5 inches for a whole share more (error 0.3), so I am not sure it is learning and not selection.
4. With both in the simulator, the one cell still wrong for certain is left v left SINKERS: we meet them .5 to 1 inch too far out.

=== WHAT I NEED ===
1. The cause or causes, ranked, each with how sure you are and the evidence (say if it is a study, a coach's view or your reasoning). I have wondered about: left-handers' sinkers and breaking balls being different in a way my list misses; a stance or stride a left-handed hitter changes against left-handers; giving up on pulling (a chosen approach); picking the ball up late because of where it comes from; managers' choice of who faces left-handers; a camera error by side of the plate. These are guesses.
2. For each cause: which rows above it explains, which it doesn't, and what I could measure in public Statcast data to prove it wrong.
3. Is a left-handed hitter's stance (depth in the box, open or closed, distance from the plate) different against left-handers? Any published figures.
4. Why sinkers most of all?
5. Which number above is most likely to mislead me, and why?
''')
