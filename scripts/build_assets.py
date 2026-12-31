"""Generate the profile banner and project cards as light/dark SVGs.

Usage: python3 scripts/build_assets.py
Edit CARDS to change a project; the images carry no external resources.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
THEMES = {
    "dark": dict(fg="#e6e9ef", muted="#9aa4b6", line="#2b3547", card="#121722",
                 blue="#6ea8fe", green="#7ee0c0", violet="#a899ff"),
    "light": dict(fg="#18202e", muted="#566176", line="#d3dae5", card="#f7f9fc",
                  blue="#1f63c9", green="#0b7a5c", violet="#6146d6"),
}


def text(x, y, s, fill, size=13, anchor="start", weight=400, font=SANS):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" font-family="{font}">{escape(s)}</text>')


def svg(w, h, title, body, top=0):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 {top} {w} {h}" '
            f'role="img"><title>{escape(title)}</title>{body}</svg>\n')


def banner(c):
    # The sentence is drawn with its dependency parse.
    words = {"Li Yi": 81, "builds": 175, "agents": 284, "that": 379,
             "research,": 489, "trade": 608, "and": 692, "pay": 765}
    # head x, dependent x, height, relation, colour
    arcs = [(169, 81, 36, "nsubj", "blue"), (181, 284, 36, "obj", "blue"),
            (292, 477, 78, "acl:relcl", "violet"), (483, 379, 36, "nsubj", "violet"),
            (495, 608, 36, "conj", "green"), (501, 773, 92, "conj", "green"),
            (760, 692, 30, "cc", "green")]
    y = 158
    b = [f'<path d="M175 66V{y}" stroke="{c["blue"]}" stroke-width="1.8"/>',
         f'<path d="M171 {y-7}L175 {y}L179 {y-7}" fill="none" stroke="{c["blue"]}" stroke-width="1.8"/>',
         text(175, 58, "root", c["muted"], 12, "middle", font=MONO)]
    for x1, x2, h, rel, col in arcs:
        cy = y - h * 4 / 3
        b.append(f'<path fill="none" stroke="{c[col]}" stroke-width="1.8" '
                 f'd="M{x1} {y}C{x1} {cy:.1f} {x2} {cy:.1f} {x2} {y}"/>')
        b.append(f'<path d="M{x2-4} {y-7}L{x2} {y}L{x2+4} {y-7}" fill="none" stroke="{c[col]}" stroke-width="1.8"/>')
        b.append(text((x1 + x2) / 2, y - h - 7, rel, c["muted"], 12, "middle", font=MONO))
    for w, x in words.items():
        b.append(text(x, 190, w, c["fg"], 28, "middle", 650))
    b.append(text(420, 232, "Solutions Architect at AWS. LLM agents, RAG and financial AI.",
                  c["muted"], 16, "middle"))
    return svg(840, 212, "Li Yi builds agents that research, trade and pay", "".join(b), top=36)


def pill(x, y, w, s, c, col, font=MONO):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="6" fill="none" stroke="{c[col]}" stroke-width="1.4"/>'
            + text(x + w / 2, y + 18.5, s, c["fg"], 12, "middle", font=font))


def arrow(x1, x2, y, c, col="muted"):
    return (f'<path d="M{x1} {y}H{x2}M{x2-5} {y-4}L{x2} {y}L{x2-5} {y+4}" fill="none" '
            f'stroke="{c[col]}" stroke-width="1.4"/>')


def d_cap(c):
    bars = [10, 22, 34, 18, 40, 28, 12, 30, 44, 24, 36, 16, 26, 38, 20, 32, 14, 24]
    b = "".join(f'<rect x="{24+i*9}" y="{54-h/2}" width="4" height="{h}" rx="2" '
                f'fill="{c["green"] if i in (8, 9, 10) else c["line"]}"/>' for i, h in enumerate(bars))
    return b + arrow(192, 222, 54, c) + pill(232, 40, 144, "answer at [12:04]", c, "green")


def d_skills(c):
    names = [("/arxiv", 24, 26, 80), ("/analyze", 114, 26, 92), ("/latex", 216, 26, 76),
             ("/slides", 24, 60, 84), ("/references", 118, 60, 108), ("/track-experiment", 236, 60, 140)]
    return "".join(pill(x, y, w, n, c, "blue") for n, x, y, w in names)


def d_stock(c):
    b = ""
    pts = [(98, 78, "Research"), (178, 78, "KO"), (248, 78, "Ops"), (328, 78, "Advisor")]
    for x, y, _ in pts:
        b += f'<path d="M200 44C200 60 {x} 48 {x} {y-14}" fill="none" stroke="{c["line"]}" stroke-width="1.6"/>'
    b += (f'<rect x="170" y="18" width="60" height="28" rx="6" fill="{c["card"]}" stroke="{c["green"]}" stroke-width="1.6"/>'
          + text(200, 36.5, "CIO", c["fg"], 12, "middle", 600, MONO))
    for x, y, n in pts:
        b += text(x, y + 6, n, c["muted"], 12, "middle", font=MONO)
    return b


def d_pay(c):
    return (pill(24, 40, 84, "HTTP 402", c, "violet") + arrow(116, 144, 54, c)
            + pill(152, 40, 104, "sign USDC", c, "blue") + arrow(264, 292, 54, c)
            + pill(300, 40, 76, "200 OK", c, "green"))


def d_algo(c):
    b = ""
    for i, (n, col) in enumerate([("survey", "muted"), ("assess", "blue"), ("verify", "green"), ("retain", "violet")]):
        x = 24 + i * 92
        b += pill(x, 40, 72, n, c, col)
        if i < 3:
            b += arrow(x + 75, x + 89, 54, c)
    return b


def d_harness(c):
    return (f'<rect x="24" y="20" width="352" height="68" rx="8" fill="none" stroke="{c["violet"]}" '
            f'stroke-width="1.4" stroke-dasharray="5 4"/>'
            + pill(164, 40, 72, "LLM", c, "violet")
            + text(94, 58, "specs, tests", c["muted"], 12, "middle", font=MONO)
            + text(306, 58, "audit trail", c["muted"], 12, "middle", font=MONO))


# repo, diagram, two description lines
CARDS = [
    ("cap-selfhost", d_cap, "Self-hosted screen recording on AWS, built on Cap.", "Ask a video what was said or shown."),
    ("research-skills", d_skills, "A Claude Code plugin for literature review,", "data analysis and paper writing."),
    ("us-stock-investment-team", d_stock, "Five agents that research US stocks,", "decide, trade and audit themselves."),
    ("agent-pay-demo", d_pay, "An agent that pays for gated content itself,", "using AgentCore Payments and x402."),
    ("algoops-demo", d_algo, "Model selection where the agent runs the", "benchmark before it trusts the claim."),
    ("ai-research-harness", d_harness, "A starter kit for doing research with AI:", "the engineering around the model."),
]


def card(c, name, diagram, l1, l2):
    b = (f'<rect x=".75" y=".75" width="398.5" height="192.5" rx="10" fill="{c["card"]}" stroke="{c["line"]}" stroke-width="1.5"/>'
         + diagram(c) + text(24, 130, name, c["fg"], 17, weight=650)
         + text(24, 153, l1, c["muted"], 14) + text(24, 172, l2, c["muted"], 14))
    # 8px of empty space below the panel keeps stacked cards apart.
    return svg(400, 202, f"{name}: {l1} {l2}", b)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme, c in THEMES.items():
        (OUT / f"banner-{theme}.svg").write_text(banner(c), encoding="utf-8")
        for spec in CARDS:
            (OUT / f"{spec[0]}-{theme}.svg").write_text(card(c, *spec), encoding="utf-8")
