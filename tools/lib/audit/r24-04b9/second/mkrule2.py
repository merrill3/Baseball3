# The second trial's rule: rule.json with nothing changed but the seeds (no line, no limit). The check's seeds and the mend's sit in "fit", the read's in "judge".   python3 mkrule2.py     from the repo's root
import os
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + '/../rule.json').read()
for a, b in (('"fit": "104-115"', '"fit": "104-127, 329-352, 401-424"'), ('"judge": "329-352"', '"judge": "377-400"'), ('"title": "Misses by place and fouls by type: the trial, both layers"', '"title": "Misses by place and fouls by type: the second trial, both layers"')): assert s.count(a) == 1, a; s = s.replace(a, b)
open(H + '/rule2.json', 'w').write(s)
