# Shrinks the finished pictures for the repository:  python pack.py FROMDIR TODIR     (large: 1920 wide; phone: 900 wide)
import sys, glob, os; from PIL import Image
a, b = sys.argv[1:3]; os.makedirs(b, exist_ok=True)
for f in sorted(glob.glob(a + '/*.png')):
    i = Image.open(f).convert('RGB'); w = 1920 if i.width > i.height else 900; i = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS); o = f'{b}/{os.path.basename(f)[:-4]}.jpg'; i.save(o, quality=82, optimize=True, progressive=True); print(o, i.size, os.path.getsize(o) // 1000, 'KB')
