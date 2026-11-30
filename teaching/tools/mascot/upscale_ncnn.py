import sys, time, numpy as np, ncnn
from PIL import Image
src, model, out = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.float32) / 255.0
net = ncnn.Net(); net.opt.use_vulkan_compute = False; net.opt.num_threads = 4
net.load_param(model + '.param'); net.load_model(model + '.bin')
h, w, _ = a.shape; T, P, S = 96, 10, 4
res = np.zeros((h*S, w*S, 3), np.float32)
t0 = time.time()
for y in range(0, h, T):
    for x in range(0, w, T):
        y0, x0 = max(y-P, 0), max(x-P, 0); y1, x1 = min(y+T+P, h), min(x+T+P, w)
        tile = np.ascontiguousarray(a[y0:y1, x0:x1].transpose(2, 0, 1))
        ex = net.create_extractor(); ex.input('data', ncnn.Mat(tile))
        _, o = ex.extract('output'); o = np.array(o).transpose(1, 2, 0)
        ty, tx = (y-y0)*S, (x-x0)*S; th, tw = (min(y+T, h)-y)*S, (min(x+T, w)-x)*S
        res[y*S:y*S+th, x*S:x*S+tw] = o[ty:ty+th, tx:tx+tw]
Image.fromarray((res.clip(0, 1)*255+.5).astype(np.uint8)).save(out)
print(out, res.shape, round(time.time()-t0, 1), 's')
