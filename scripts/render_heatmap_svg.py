import json
from datetime import datetime

PALETTE = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353", "#69f0a0"]
WIDTH = 860
HEIGHT = 188
CELL = 12
GAP = 3
STEP = CELL + GAP
LEFT = 32
TOP = 38

with open("data/contributions.json", encoding="utf-8") as f:
    data = json.load(f)

days = data["days"]
if days:
    first_dt = datetime.strptime(days[0]["date"], "%Y-%m-%d")
    offset = (first_dt.weekday() + 1) % 7
else:
    offset = 0

rects = []
months = []
seen_months = set()
last_month_x = -999

for idx, d in enumerate(days):
    pos = idx + offset
    col = pos // 7
    row = pos % 7
    x = LEFT + col * STEP
    y = TOP + row * STEP
    level = min(d["level"], len(PALETTE) - 1)
    if d["count"] >= 15:
        level = 5
    color = PALETTE[level]
    delay = round((col + row) * 0.014, 3)

    if row == 0:
        ym = d["date"][:7]
        if ym not in seen_months:
            seen_months.add(ym)
            if x - last_month_x >= 32:
                label = datetime.strptime(d["date"], "%Y-%m-%d").strftime("%b")
                months.append(f'<text x="{x}" y="{TOP - 10}" fill="#8b949e" font-size="10">{label}</text>')
                last_month_x = x

    rects.append(
        f'<rect class="cell" x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5" '
        f'fill="{color}" style="animation-delay:{delay}s">'
        f'<title>{d["date"]}: {d["count"]} contributions</title></rect>'
    )

legend_x = WIDTH - 140
legend_y = HEIGHT - 24
legend_boxes = "".join(
    f'<rect x="{legend_x + 32 + i * 14}" y="{legend_y - 9}" width="10" height="10" rx="2" fill="{c}"/>'
    for i, c in enumerate(PALETTE[:5])
)

footer = (
    f'{data["total"]:,} contributions in the last year · '
    f'Longest streak: {data["longest_streak"]}d · '
    f'Best day: {data["best_day"]["count"]}'
)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">
<style>
text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
.cell {{ opacity: 0; animation: dropIn 0.35s ease forwards; }}
@keyframes dropIn {{ from {{ opacity: 0; transform: translateY(-6px); }} to {{ opacity: 1; transform: translateY(0); }} }}
</style>
<rect width="{WIDTH}" height="{HEIGHT}" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1"/>
{"".join(months)}
<text x="10" y="{TOP + 1 * STEP + 9}" fill="#8b949e" font-size="9">Mon</text>
<text x="10" y="{TOP + 3 * STEP + 9}" fill="#8b949e" font-size="9">Wed</text>
<text x="10" y="{TOP + 5 * STEP + 9}" fill="#8b949e" font-size="9">Fri</text>
{"".join(rects)}
<text x="{LEFT}" y="{HEIGHT - 16}" fill="#8b949e" font-size="11">{footer}</text>
<text x="{legend_x}" y="{legend_y}" fill="#8b949e" font-size="10">Less</text>
{legend_boxes}
<text x="{legend_x + 106}" y="{legend_y}" fill="#8b949e" font-size="10">More</text>
</svg>'''

with open("contrib-heatmap.svg", "w", encoding="utf-8") as f:
    f.write(svg)