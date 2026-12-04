import html
import os

WIDTH = 490
HEIGHT = 380
STATIC = os.getenv("STATIC") == "1"

ROWS = [
    ("User", "Tarun Eswar (@TarunMrthy)"),
    ("Role", "B.E. CSE '27 · MVJCE, Bengaluru"),
    ("Focus", "Cloud Engineering · Data Analytics · SWE"),
    ("Now", "Reframe (SNH'26) · AWS & Terraform IaC"),
    ("Shipped", "RealityGuard AI · Veritas · Stego Detector"),
    ("Cloud", "AWS · Terraform (HCL) · Docker · Linux"),
    ("Data", "SQL · Python · Pandas · Power BI · Excel"),
    ("Code", "Java (DSA) · React · TypeScript · FastAPI"),
    ("Off-Keys", "Beatboxing · Dancing · Hot Wheels Hunting"),
    ("Contact", "taruneswar2020@gmail.com"),
]

items = []
y = 78
for i, (key, val) in enumerate(ROWS):
    delay = round(0.15 + i * 0.11, 2)
    cls = "" if STATIC else f'class="row" style="animation-delay:{delay}s"'
    items.append(
        f'<g {cls}>'
        f'<text x="24" y="{y}" fill="#39d353" font-weight="600">{html.escape(key):<9}</text>'
        f'<text x="112" y="{y}" fill="#e6edf3">{html.escape(val)}</text>'
        f'</g>'
    )
    y += 28

anim_css = "" if STATIC else """
.row { opacity: 0; animation: fadeIn 0.35s ease forwards; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: translateY(0); } }
"""

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}">
<style>
text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 13px; }}
{anim_css}
</style>
<rect width="{WIDTH}" height="{HEIGHT}" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1"/>
<rect width="{WIDTH}" height="34" rx="10" fill="#161b22"/>
<rect y="24" width="{WIDTH}" height="10" fill="#161b22"/>
<line x1="0" y1="34" x2="{WIDTH}" y2="34" stroke="#30363d" stroke-width="1"/>
<circle cx="18" cy="17" r="5" fill="#ff5f56"/>
<circle cx="34" cy="17" r="5" fill="#ffbd2e"/>
<circle cx="50" cy="17" r="5" fill="#27c93f"/>
<text x="72" y="21" fill="#8b949e" font-size="12">tarun@github — neofetch</text>
{"".join(items)}
<text x="24" y="{HEIGHT - 18}" fill="#8b949e" font-size="11">tarun@github ~ $ status: open to internships &amp; placements</text>
</svg>'''

with open("info-card.svg", "w", encoding="utf-8") as f:
    f.write(svg)