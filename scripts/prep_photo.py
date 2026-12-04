import sys
import cv2
import numpy as np
from PIL import Image
from rembg import remove

src = sys.argv[1] if len(sys.argv) > 1 else "source-photo.jpg"
img = Image.open(src).convert("RGBA")
cutout = remove(img)
rgba = np.array(cutout)

alpha = rgba[:, :, 3:4].astype(np.float32) / 255.0
gray = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2GRAY)

clahe = cv2.createCLAHE(clipLimit=2.8, tileGridSize=(8, 8))
enhanced = clahe.apply(gray).astype(np.float32)

composited = enhanced * alpha[:, :, 0] + 255.0 * (1.0 - alpha[:, :, 0])
cv2.imwrite("data/source-prepped.png", np.clip(composited, 0, 255).astype(np.uint8))