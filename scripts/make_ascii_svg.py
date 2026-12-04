import html
from PIL import Image

RAMP = " .`:-=+*cs#%@"
COLS = 96
ROWS = 52
FONT_SIZE = 6.2
LINE_H = 6.6
PAD_X = 14
PAD_Y = 20
WIDTH = 370
HEIGHT = 380

img = Image.open("data/source-prepped.png").convert("L").resize((COLS, ROWS))
pixels = img.load()

lines = []
for y in range(ROWS):
    row = []
    for x in range(COLS):
        val = pixels[x, y]
        idx = int((255 - val) / 255 * (len(RAMP) - 1))
        row.append(RAMP[idx])
    lines.append("".join(row))

defs = []
body = []
row_dur = 0.05
step = 0.035

for i, line in enumerate(lines):
    y_pos = PAD_Y + i * LINE_H
    begin = round(i * step, 3)
    clip_id = f"c{i}"
    text_w = WIDTH - PAD_X * 2
    defs.append(
        f'<clipPath id="{clip_id}">'
        f'<rect x="{PAD_X}" y="{y_pos - FONT_SIZE:.1f}" width="0" height="{LINE_H + 2:.1f}">'
        f'<animate attributeName="width" from="0" to="{text_w}" begin="{begin}s" dur="{row_dur}s" fill="freeze"/>'
        f'</rect></clipPath>'
    )
    body.append(
        f'<text x="{PAD_X}" y="{y_pos:.1f}" clip-path="url(#{clip_id})">{html.escape(line)}</text>'
    )
    body.append(
        f'<rect x="{PAD_X}" y="{y_pos - FONT_SIZE + 1:.1f}" width="4" height="{FONT_SIZE:.1f}" fill="#39d353" opacity="0">'
        f'<set attributeName="opacity" to="0.9" begin="{begin}s" dur="{row_dur}s"/>'
        f'<animate attributeName="x" from="{PAD_X}" to="{PAD_X + text_w}" begin="{begin}s" dur="{row_dur}s" fill="freeze"/>'
        f'</rect>'
    )

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">
<defs>{"".join(defs)}</defs>
<rect width="{WIDTH}" height="{HEIGHT}" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1"/>
<g font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="{FONT_SIZE}" fill="#d0d7de" xml:space="preserve">
{"".join(body)}
</g>
</svg>'''

with open("tarun-ascii.svg", "w", encoding="utf-8") as f:
    f.write(svg)