#!/usr/bin/env python3
"""Generate index.html listing the tracks on Katie's speaker SD card.

Usage: python3 build.py [CARD_DIR]   (default: /Volumes/THENHO)
"""
import html
import os
import re
import sys
import unicodedata
from datetime import date

CARD = sys.argv[1] if len(sys.argv) > 1 else "/Volumes/THENHO"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
TRACK = re.compile(r"^(\d{3,4})\.(.+)\.mp3$", re.IGNORECASE)
PEPPA = re.compile(r"^Peppa S(\d)(\d{2}) (.+)$")
# Card names don't carry the Raz-Kids level: first track number of each level block.
# Update when a new level is appended to the card.
STORY_LEVELS = [(1, "E"), (411, "F"), (501, "G"), (593, "H"), (677, "I")]


def pretty(title):
    # The card's FAT names replaced ?, : and " with _: restore them for display.
    title = re.sub(r"(?<!\S)_(\S.*?)_", r"“\1”", title)
    title = title.replace("_ ", ": ")
    return title.replace("_", "?")


def story_level(num):
    return [lvl for start, lvl in STORY_LEVELS if start <= num][-1]


tracks = []
for name in os.listdir(CARD):
    m = TRACK.match(name)
    if m:
        tracks.append((int(m.group(1)), unicodedata.normalize("NFC", m.group(2))))
tracks.sort()
nums = [n for n, _ in tracks]
if nums != list(range(1, len(nums) + 1)):
    sys.exit(f"track numbers are not contiguous 1..{len(nums)}")

groups = []  # [(heading, [(num, tag, title)])]
for num, title in tracks:
    m = PEPPA.match(title)
    if m:
        heading = f"Peppa Pig – Season {m.group(1)}"
        row = (num, f"S{m.group(1)}·{m.group(2)}", m.group(3))
    elif title.startswith("Numberblocks "):
        heading = "Numberblocks"
        row = (num, "", title.removeprefix("Numberblocks "))
    else:
        heading = f"Truyện tiếng Anh – Level {story_level(num)}"
        row = (num, "", pretty(title))
    if not groups or groups[-1][0] != heading:
        groups.append((heading, []))
    groups[-1][1].append(row)

sections = []
for heading, rows in groups:
    first, last = rows[0][0], rows[-1][0]
    items = "\n".join(
        f'<li><span class="n">{num:03d}</span>'
        + (f'<span class="tag">{tag}</span>' if tag else "")
        + f'<span class="t">{html.escape(title)}</span></li>'
        for num, tag, title in rows
    )
    sections.append(
        f'<section><h2>{html.escape(heading)} <small>{first:03d}–{last:03d}</small></h2>\n'
        f"<ol>\n{items}\n</ol></section>"
    )

page = f"""<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Thẻ nhớ loa của Katie – danh sách bài</title>
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#ffb3cc">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Loa Katie">
<style>
:root {{ color-scheme: light dark; --muted: #888; --line: #8884; --accent: #e0457b; }}
body {{ font: 16px/1.4 system-ui, sans-serif; max-width: 760px; margin: 0 auto;
       padding: max(16px, env(safe-area-inset-top)) 16px 16px; }}
.home {{ color: var(--muted); font-size: .9em; text-decoration: none; }}
h1 {{ font-size: 1.4em; margin: 0 0 4px; }}
.meta {{ color: var(--muted); margin: 0 0 12px; }}
input {{ width: 100%; box-sizing: border-box; font-size: 1em; padding: 10px 12px; background: Canvas; color: CanvasText;
        border: 1px solid var(--line); border-radius: 8px; position: sticky; top: 8px; }}
h2 {{ font-size: 1.1em; margin: 24px 0 6px; color: var(--accent); }}
h2 small {{ color: var(--muted); font-weight: normal; }}
ol {{ list-style: none; padding: 0; margin: 0; }}
li {{ display: flex; gap: 10px; padding: 6px 2px; border-bottom: 1px solid var(--line); }}
.n {{ font: bold 1.05em ui-monospace, monospace; min-width: 4ch; }}
.tag {{ color: var(--muted); font: .9em ui-monospace, monospace; padding-top: .1em; }}
.hidden {{ display: none; }}
</style>
</head>
<body>
<a class="home" href="../">← Everything</a>
<h1>🐷 Thẻ nhớ loa của Katie</h1>
<p class="meta">{len(tracks)} bài · bấm số trên loa để chọn bài · cập nhật {date.today():%d/%m/%Y}</p>
<input id="q" type="search" placeholder="Tìm theo số hoặc tên bài…" autocomplete="off">
{"".join(sections)}
<script>
const q = document.getElementById('q');
q.addEventListener('input', () => {{
  const s = q.value.trim().toLowerCase();
  for (const sec of document.querySelectorAll('section')) {{
    let any = false;
    for (const li of sec.querySelectorAll('li')) {{
      const hit = !s || li.textContent.toLowerCase().includes(s) || String(+li.firstChild.textContent) === s;
      li.classList.toggle('hidden', !hit);
      any ||= hit;
    }}
    sec.classList.toggle('hidden', !any);
  }}
}});
if ('serviceWorker' in navigator) navigator.serviceWorker.register('../sw.js');
</script>
</body>
</html>
"""
with open(OUT, "w", encoding="utf-8") as f:
    f.write(page)
print(f"wrote {OUT}: {len(tracks)} tracks")
