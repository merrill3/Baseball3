# Puts pictures on one sheet, to look at or to save as a look:  python sheet.py out.jpg WIDTH a.png b.png ...   (two across; WIDTH each)
import sys; from PIL import Image
o, w, F = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; I = [Image.open(f).convert('RGB') for f in F]; I = [i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) for i in I]; h = max(i.height for i in I); n = min(2, len(I)); S = Image.new('RGB', (n * w + 8 * (n - 1), ((len(I) + n - 1) // n) * (h + 8) - 8), (20, 20, 24))
for k, i in enumerate(I): S.paste(i, ((k % n) * (w + 8), (k // n) * (h + 8)))
S.save(o, quality=86, optimize=True, progressive=True)
