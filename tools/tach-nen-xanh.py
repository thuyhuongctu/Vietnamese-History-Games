#!/usr/bin/env python3
"""Tách nền xanh lá phẳng cho ảnh tượng đất sét của game Chợ Nổi.

Dùng:  python3 tools/tach-nen-xanh.py <ảnh nguồn> <ảnh đích .webp> <bề ngang đích> <ảnh xem thử .png>

Cần numpy và Pillow. Ảnh nguồn (JPEG nền xanh, khoảng 1 MB mỗi tấm) không lưu trong kho.
Ảnh đích cắt sát nội dung; muốn đặt vào khung cố định (144×144, 144×176, 208×112) thì thu nhỏ
ở chế độ màu nhân sẵn độ phủ (PIL "RGBa") để mép không viền tối.

Giới hạn: nền được nhận theo khoảng cách màu tới màu nền, nên vật có mảng xanh lá sát màu nền và chạm ra mép
vật sẽ bị xoá theo. Script in tỉ lệ «điểm bị xoá ở vùng nghi ngờ» và cảnh báo khi quá 3%; vẫn phải nhìn ảnh thử.
"""
# Cách làm: nền = vùng gần màu nền NỐI VỚI MÉP ẢNH, cộng những điểm rất sát màu nền ở bất cứ đâu (lỗ hở kín).
# Chỉ làm mềm và khử ám xanh trong dải 3 px sát nền; màu xanh của trái cây ở sâu bên trong giữ nguyên.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
nguon, dich, rong_dich, xem = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
im = Image.open(nguon).convert('RGB'); a = np.asarray(im).astype(np.float32); H, W = a.shape[:2]
vien = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)])
nen = np.median(vien, 0); d = np.sqrt(((a - nen) ** 2).sum(2))
LONG, CHAT, MEM = 72, 40, 100
m = Image.new('L', (W + 2, H + 2), 255); m.paste(Image.fromarray(((d < LONG) * 255).astype(np.uint8)), (1, 1))
ImageDraw.floodfill(m, (0, 0), 128)
noi = np.asarray(m)[1:-1, 1:-1] == 128
la_nen = noi | (d < CHAT)
# Tự kiểm: vật có mảng xanh gần màu nền (vỏ dưa, lá) mà nối ra mép thì bị coi là nền và mất mà không ai hay. Điểm bị xoá nhưng
# KHÔNG sát màu nền (CHAT ≤ d < LONG) lẽ ra chỉ là viền răng cưa mỏng quanh vật; nếu chúng nhiều so với thân vật thì đã ăn vào vật.
nghi = int((la_nen & (d >= CHAT)).sum()); than_px = int((~la_nen).sum())
print('điểm bị xoá ở vùng nghi ngờ: %d = %.1f%% thân vật' % (nghi, 100 * nghi / max(than_px, 1)))
if nghi > 0.03 * than_px: print('CẢNH BÁO: quá 3% — có thể đã xoá mất phần xanh của vật. Xem ảnh thử, hoặc tạo lại ảnh trên nền hồng tím.')
dai = np.asarray(Image.fromarray((la_nen * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))) > 0
alpha = np.ones((H, W), np.float32); alpha[la_nen] = 0
mep = dai & ~la_nen
alpha[mep] = np.clip((d[mep] - CHAT) / (MEM - CHAT), 0, 1)
# bỏ mảnh rời: giữ cụm lớn nhất của phần đặc (loang từ tâm khối)
than = Image.new('L', (W + 2, H + 2), 0); than.paste(Image.fromarray(((alpha > 0) * 255).astype(np.uint8)), (1, 1))
ys, xs = np.nonzero(alpha > 0.99); ty, tx = int(np.median(ys)), int(np.median(xs))
if alpha[ty, tx] < 0.99:
    k = np.argmin((ys - ty) ** 2 + (xs - tx) ** 2); ty, tx = ys[k], xs[k]
ImageDraw.floodfill(than, (tx + 1, ty + 1), 128)
giu = np.asarray(than)[1:-1, 1:-1] == 128
print('mảnh rời bị bỏ:', int(((alpha > 0) & ~giu).sum()), 'px'); alpha[~giu] = 0
# khử ám: gỡ phần màu nền đã trộn vào điểm mép, rồi chặn kênh lục
c = a.copy(); t = (alpha > 0.12) & (alpha < 1)
c[t] = (a[t] - (1 - alpha[t])[:, None] * nen) / alpha[t][:, None]
vung = dai & (alpha > 0); g = c[..., 1]; tran = np.maximum(c[..., 0], c[..., 2]) + 18
c[..., 1] = np.where(vung & (g > tran), tran, g); c = np.clip(c, 0, 255)
ys, xs = np.nonzero(alpha > 0); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
le = 6; y0, x0, y1, x1 = max(0, y0 - le), max(0, x0 - le), min(H, y1 + le), min(W, x1 + le)
pre = np.dstack([c * alpha[..., None], alpha * 255])[y0:y1, x0:x1]
cao = round(rong_dich * (y1 - y0) / (x1 - x0))
kenh = [Image.fromarray(pre[..., k].astype(np.float32), 'F').resize((rong_dich, cao), Image.LANCZOS) for k in range(4)]
p = np.dstack([np.asarray(k) for k in kenh]); al = np.clip(p[..., 3], 0, 255)
rgb = np.where(al[..., None] > 1, p[..., :3] / np.maximum(al[..., None], 1) * 255, 0)
ra = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al]).round().astype(np.uint8), 'RGBA')
ra.save(dich, 'WEBP', quality=92, alpha_quality=100, method=6)
print(dich, ra.size, 'tỉ lệ đích/nguồn %.2f' % (rong_dich / (x1 - x0)), 'điểm mép bán trong suốt:', int(((al > 8) & (al < 247)).sum()))
o = np.asarray(ra).astype(int); dac = o[..., 3] > 200; xanh = dac & (o[..., 1] > o[..., 0] + 60) & (o[..., 1] > o[..., 2] + 60) & (o[..., 1] > 170)
print('điểm đặc còn màu nền:', int(xanh.sum()))
s = Image.new('RGBA', (ra.width * 3 + 40, ra.height + 20), (0, 0, 0, 255))
for k, mau in enumerate([(30, 70, 66), (245, 240, 230), (120, 40, 110)]):
    b = Image.new('RGBA', ra.size, mau + (255,)); b.alpha_composite(ra); s.paste(b, (10 + k * (ra.width + 10), 10))
s.save(xem)
