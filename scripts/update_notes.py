import re, urllib.request
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/IanLiYi1996/personal-research-journal/main/_sidebar.md"
SITE = "https://ianliyi1996.github.io/personal-research-journal/#/"
README = Path(__file__).resolve().parent.parent / "README.md"
SKIP = re.compile(r"daily-papers|whats-new|reddit|tech-blogs|digest|weekly")
ENTRY = re.compile(r"^\s*- \[(.+)\]\(/(research-notes/(\d{4}-\d{2}-\d{2})-[^)\s]+)\.md\)\s*$", re.M)
BLOCK = re.compile(r"(<!-- notes:start -->\n).*?(<!-- notes:end -->)", re.S)

sidebar = urllib.request.urlopen(SOURCE, timeout=30).read().decode("utf-8")
notes = [n for n in ENTRY.findall(sidebar) if not SKIP.search(n[1])]
if not notes:
    raise SystemExit("No notes found")
notes.sort(key=lambda n: n[2], reverse=True)
lines = ""
for title, path, date in notes[:5]:
    safe = re.sub(r"([\\\[\]<>*_`|])", r"\\\1", title)
    lines += f"- [{safe}]({SITE}{path}) · {date}\n"
new, count = BLOCK.subn(lambda m: m[1] + lines + m[2], README.read_text(encoding="utf-8"))
if count != 1:
    raise SystemExit("README.md must contain exactly one notes block")
README.write_text(new, encoding="utf-8")
