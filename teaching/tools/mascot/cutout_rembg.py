import sys, numpy as np
from PIL import Image
from rembg import remove, new_session
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
m = {}
for name in ['u2net', 'isnet-general-use']:
    m[name] = np.array(remove(im, session=new_session(name), only_mask=True)).astype(float)
    Image.fromarray(m[name].astype(np.uint8)).save(out.replace('.png', f'_{name}_mask.png'))
ua, ia = m['u2net'], m['isnet-general-use']
h, w = ua.shape
it = ia.copy(); it[it < 120] = 0
y = np.arange(h)[:, None] * np.ones((1, w))
t = np.clip((y - 308) / 80, 0, 1)
a = np.minimum(ua, it) * (1 - t) + ua * t
# keep only the largest connected blob
from scipy import ndimage
lab, n = ndimage.label(a > 128)
if n > 1:
    sizes = ndimage.sum(np.ones_like(a), lab, range(1, n + 1))
    keep = lab == (1 + int(np.argmax(sizes)))
    keep = ndimage.binary_dilation(keep, iterations=6)
    a = a * keep
rgba = np.dstack([np.array(im), a.clip(0, 255).astype(np.uint8)])
res = Image.fromarray(rgba, 'RGBA'); res = res.crop(res.getbbox()); res.save(out); print(out, res.size)
