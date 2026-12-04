import html
import numpy as np
from PIL import Image

COLS = 72
ROWS = 36
W_PX = COLS * 2
H_PX = ROWS * 4
FONT_SIZE = 6.2
LINE_H = 9.4
PAD_X = 20
PAD_Y = 26
WIDTH = 370
HEIGHT = 380
TEXT_W = 330

img = Image.open("data/source-prepped.png").convert("L").resize((W_PX, H_PX), Image.Resampling.LANCZOS)
arr = np.array(img, dtype=np.float32)
mask = arr > 12

dither = arr.copy()
out = np.zeros((H_PX, W_PX), dtype=np.uint8)

for y in range(H_PX):
    for x in range(W_PX):
        if not mask[y, x]:
            continue
        old = dither[y, x]
        new = 255.0 if old >= 118.0 else 0.0
        out[y, x] = 1 if new > 0 else 0
        err = old - new
        if x + 1 < W_PX and mask[y, x + 1]:
            dither[y, x + 1] += err * 7 / 16
        if y + 1 < H_PX:
            if x > 0 and mask[y + 1, x - 1]:
                dither[y + 1, x - 1] += err * 3 / 16
            if mask[y + 1, x]:
                dither[y + 1, x] += err * 5 / 16
            if x + 1 < W_PX and mask[y + 1, x + 1]:
                dither[y + 1, x + 1] += err * 1 / 16

BITS = [
    (0, 0, 0x01), (0, 1, 0x02), (0, 2, 0x04), (0, 3, 0x40),
    (1, 0, 0x08), (1, 1, 0x10), (1, 2, 0x20), (1, 3, 0x80),
]

lines = []
for r in range(ROWS):
    chars = []
    for c in range(COLS):
        code = 0x2800
        for dx, dy, bit in BITS:
            if out[r * 4 + dy, c * 2 + dx]:
                code |= bit
        chars.append(chr(code))
    lines.append("".join(chars))

defs = []
body = []
row_dur = 0.055
step = 0.045

for i, line in enumerate(lines):
    y_pos = PAD_Y + i * LINE_H
    begin = round(i * step, 3)
    clip_id = f"b{i}"
    defs.append(
        f'<clipPath id="{clip_id}">'
        f'<rect x="{PAD_X}" y="{y_pos - FONT_SIZE - 2:.1f}" width="0" height="{LINE_H + 3:.1f}">'
        f'<animate attributeName="width" from="0" to="{TEXT_W}" begin="{begin}s" dur="{row_dur}s" fill="freeze"/>'
        f'</rect></clipPath>'
    )
    body.append(
        f'<text x="{PAD_X}" y="{y_pos:.1f}" textLength="{TEXT_W}" lengthAdjust="spacingAndGlyphs" clip-path="url(#{clip_id})">{html.escape(line)}</text>'
    )
    body.append(
        f'<rect x="{PAD_X}" y="{y_pos - FONT_SIZE:.1f}" width="4" height="{FONT_SIZE + 1:.1f}" fill="#39d353" opacity="0">'
        f'<set attributeName="opacity" to="0.9" begin="{begin}s" dur="{row_dur}s"/>'
        f'<animate attributeName="x" from="{PAD_X}" to="{PAD_X + TEXT_W}" begin="{begin}s" dur="{row_dur}s" fill="freeze"/>'
        f'</rect>'
    )

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">
<defs>{"".join(defs)}</defs>
<rect width="{WIDTH}" height="{HEIGHT}" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1"/>
<g font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="{FONT_SIZE}" fill="#e6edf3" xml:space="preserve">
{"".join(body)}
</g>
</svg>'''

with open("tarun-braille.svg", "w", encoding="utf-8") as f:
    f.write(svg)