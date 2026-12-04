import sys
import cv2
import numpy as np
from PIL import Image, ImageOps
from rembg import remove

src = sys.argv[1] if len(sys.argv) > 1 else "source-photo.jpg"
img = ImageOps.exif_transpose(Image.open(src)).convert("RGBA")
rgba = np.array(remove(img))

h_full, w_full = rgba.shape[:2]
gray_full = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2GRAY)

cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
faces = cascade.detectMultiScale(gray_full, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80))

if len(faces) > 0:
    fx, fy, fw, fh = max(faces, key=lambda r: r[2] * r[3])
    cx = fx + fw // 2
    y0 = max(0, int(fy - fh * 0.85))
    y1 = min(h_full, int(fy + fh * 1.45))
    crop_h = y1 - y0
    x1 = min(w_full, cx + crop_h // 2)
    x0 = max(0, x1 - crop_h)
    rgba = rgba[y0:y1, x0:x1]
else:
    alpha = rgba[:, :, 3]
    ys, xs = np.where(alpha > 20)
    if len(ys) > 0:
        y0, y1 = int(ys.min()), int(ys.max()) + 1
        x0, x1 = int(xs.min()), int(xs.max()) + 1
        ch = int((y1 - y0) * 0.62)
        cx = (x0 + x1) // 2
        nx1 = min(w_full, cx + ch // 2)
        nx0 = max(0, nx1 - ch)
        ny1 = min(h_full, y0 + ch)
        rgba = rgba[y0:ny1, nx0:nx1]

h, w = rgba.shape[:2]
side = max(h, w)
canvas = np.zeros((side, side, 4), dtype=np.uint8)
ox = (side - w) // 2
oy = side - h
canvas[oy:oy + h, ox:ox + w] = rgba

alpha_f = canvas[:, :, 3].astype(np.float32) / 255.0
gray = cv2.cvtColor(canvas[:, :, :3], cv2.COLOR_RGB2GRAY)

clahe = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(8, 8))
enhanced = clahe.apply(gray).astype(np.float32)

blur = cv2.GaussianBlur(enhanced, (0, 0), 2.0)
enhanced = cv2.addWeighted(enhanced, 1.45, blur, -0.45, 0)

fg = enhanced[alpha_f > 0.25]
if fg.size > 0:
    lo, hi = np.percentile(fg, [4, 98])
    if hi > lo:
        enhanced = np.clip((enhanced - lo) / (hi - lo) * 215.0 + 40.0, 0, 255)

final_img = np.where(alpha_f > 0.2, enhanced * alpha_f, 0.0)
cv2.imwrite("data/source-prepped.png", np.clip(final_img, 0, 255).astype(np.uint8))