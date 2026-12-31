"""Generate the ASCII terminal header as light/dark SVGs.

Usage: python3 scripts/build_assets.py
Edit INFO to change the facts. Only plain ASCII is used, and every run of text
is pinned to the character grid, so columns line up in any monospace font.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
THEMES = {
    "dark": dict(fg="#e6e9ef", muted="#9aa4b6", line="#2b3547", card="#0f1420", key="#7ee0c0", art="#6ea8fe"),
    "light": dict(fg="#18202e", muted="#566176", line="#d3dae5", card="#f7f9fc", key="#0b7a5c", art="#1f63c9"),
}
CW, LH, X0, Y0 = 8.4, 21, 28, 40  # cell width, line height, origin

ART = r"""
 _     _  __   ___
| |   (_) \ \ / (_)
| |   | |  \ V /| |
| |___| |   | | | |
|_____|_|   |_| |_|
""".strip("\n").split("\n")

INFO = [
    ("now", "Industry Solutions Architect at AWS"),
    ("", "automotive and manufacturing"),
    ("before", "financial services builder at AWS"),
    ("", "NLP engineer at Xueqiu, 2020-2024"),
    ("phd", "part-time at BLCU, since 2022"),
    ("", "semantic parsing, LLMs, knowledge graphs"),
    ("builds", "agents that research, trade and pay"),
    ("stack", "Python, TypeScript, Bedrock, AWS CDK"),
]


def build(c):
    b = []

    def put(col, row, s, fill, weight=400):
        n = len(s)
        if s.strip():
            b.append(f'<text x="{X0+col*CW:.1f}" y="{Y0+row*LH}" fill="{fill}" font-weight="{weight}" '
                     f'textLength="{n*CW:.1f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape(s)}</text>')

    put(0, 0, "$", c["muted"])
    put(2, 0, "whoami", c["fg"])
    for i, line in enumerate(ART):
        put(0, 2.6 + i, line, c["art"], 700)
    put(0, 8.6, "github.com/IanLiYi1996", c["muted"])
    for i, (k, v) in enumerate(INFO):
        put(31, 2 + i, k, c["key"], 700)
        put(40, 2 + i, v, c["fg"] if k else c["muted"])
    put(0, 11.5, "$", c["muted"])
    b.append(f'<rect class="cur" x="{X0+2*CW:.1f}" y="{Y0+11.5*LH-13}" width="8" height="16" fill="{c["key"]}"/>')
    w, h = 740, 300
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f'<title>Li Yi: {escape("; ".join(v for _, v in INFO))}</title>'
            '<style>.cur{animation:b 1.2s steps(1) infinite}@keyframes b{50%{opacity:0}}'
            '@media (prefers-reduced-motion:reduce){.cur{animation:none}}</style>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="{c["card"]}" stroke="{c["line"]}"/>'
            f'<g font-family="{MONO}" font-size="14">{"".join(b)}</g></svg>\n')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme, c in THEMES.items():
        (OUT / f"header-{theme}.svg").write_text(build(c), encoding="utf-8")
