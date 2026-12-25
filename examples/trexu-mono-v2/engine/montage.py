import sys
from PIL import Image, ImageDraw
out = sys.argv[1]; cols = int(sys.argv[2]); w = int(sys.argv[3]); files = sys.argv[4:]
ims = [Image.open(f).convert('RGB') for f in files]
h = int(w * 1920 / 1080)
rows = (len(ims) + cols - 1) // cols
M = Image.new('RGB', (cols * w, rows * h), (30, 30, 30))
d = ImageDraw.Draw(M)
for i, im in enumerate(ims):
    x = (i % cols) * w; y = (i // cols) * h
    M.paste(im.resize((w, h), Image.LANCZOS), (x, y))
    name = files[i].split('p_')[-1].replace('.png', '')
    d.rectangle([x, y, x + 92, y + 26], fill=(0, 0, 0))
    d.text((x + 6, y + 6), name, fill=(255, 255, 255))
M.save(out, quality=92)
print(out, M.size)
