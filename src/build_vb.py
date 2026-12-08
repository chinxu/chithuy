# Ảnh minh hoạ văn bản đọc hiểu (Envato Elements – Photos). Cắt 16:9 theo tâm điểm, nén JPEG; kèm ảnh nhỏ vuông cho ô chủ đề.
import os
from PIL import Image, ImageOps
SRC = '/mnt/user-data/uploads/web_thuy/'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'vb')
# id: (tệp gốc, tâm x, tâm y)
VB = {
 'v1a': ('vibrant-kingfisher-perched-on-branch-with-catch-2026-09-22-17-16-40-utc.jpg', .58, .48),
 'v1b': ('swarm-of-honey-bees-on-a-tree-branch-2026-09-21-06-29-57-utc.jpg', .52, .45),
 'v1c': ('stunning-milky-way-over-green-field-at-night-2026-10-05-20-09-20-utc.jpg', .5, .5),
 'v2a': ('green-mountains-and-mist-in-a-rural-landscape-2026-10-06-20-07-00-utc.jpg', .5, .45),
 'v2b': ('sweet-rice-cake-on-banana-leaf-plate-2026-09-23-19-59-20-utc.JPG', .5, .5),
 'v2c': ('traditional-boat-moored-in-between-palm-trees-in-t-2026-09-24-12-22-14-utc.jpg', .5, .62),
 'v3a': ('man-enjoying-the-fragrance-of-colorful-flowers-2026-09-21-13-29-36-utc.jpg', .5, .38),
 'v3b': ('rolling-green-hills-and-misty-mountain-view-2026-09-24-06-54-01-utc.jpg', .42, .6),
 'v3c': ('fishing-boats-floating-on-water-at-golden-sunset-2026-09-25-07-53-04-utc.jpg', .5, .6),
 'v4a': ('meadow-on-sri-lanka-2026-09-23-01-48-37-utc.jpg', .5, .55),
 'v4b': ('beautiful-morning-view-from-indonesia-of-mountains-2026-09-22-22-37-36-utc.jpg', .55, .5),
 'v4c': ('aerial-view-of-winding-mountain-road-in-south-east-2026-09-23-12-38-06-utc.jpg', .5, .55),
 'p1':  ('senior-woman-knitting-at-home-with-wool-yarn-2026-09-25-00-03-24-utc.jpg', .5, .58),
 'p2':  ('person-rides-bicycle-with-flowers-in-urban-setting-2026-09-22-16-45-51-utc.jpg', .45, .45),
 'p3':  ('golden-rice-plants-swaying-in-a-field-2026-09-23-13-07-51-utc.jpg', .55, .5),
}
def crop(im, ar, fx, fy):
    w, h = im.size
    if w / h > ar: cw, ch = int(h * ar), h
    else: cw, ch = w, int(w / ar)
    x = min(max(int(fx * w - cw / 2), 0), w - cw); y = min(max(int(fy * h - ch / 2), 0), h - ch)
    return im.crop((x, y, x + cw, y + ch))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k, (f, fx, fy) in VB.items():
        im = ImageOps.exif_transpose(Image.open(SRC + f)).convert('RGB')
        crop(im, 16 / 9, fx, fy).resize((1200, 675), Image.LANCZOS).save(f'{OUT}/{k}.jpg', quality=78, optimize=True, progressive=True)
        crop(im, 1, fx, fy).resize((160, 160), Image.LANCZOS).save(f'{OUT}/{k}_t.jpg', quality=80, optimize=True)
    print('ok', len(VB))
