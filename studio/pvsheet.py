import sys, glob
from PIL import Image, ImageDraw
ks = [int(x) for x in sys.argv[3:]]; fs = sorted(glob.glob(f"prev/{sys.argv[1]}_??_?.png")); fs = [f for f in fs if not ks or int(f.split("_")[1]) in ks]
w, h = 250, 444; cols = 9; s = Image.new("RGB", (w * cols, h * ((len(fs) + cols - 1) // cols)))
for i, f in enumerate(fs): im = Image.open(f).convert("RGB").resize((w, h)); ImageDraw.Draw(im).text((4, 4), f[5:-4], fill=(255, 0, 0)); s.paste(im, (i % cols * w, i // cols * h))
s.save(sys.argv[2])
