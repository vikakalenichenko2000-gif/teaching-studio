#!/usr/bin/env python3
"""Картинки для гри «Anfisa's Beehive Adventure» (Beehive Starter, Units 1–2) → ../img/.

python3 build_assets.py --assets <папка, де лежить node_modules з @twemoji/svg>
Монетка, трофей і піксельне кошеня Lingo — з гри «I can dance!» (Unit 5).
Фони — власні «дівчачі» SVG (рожеве небо, бузок, персик, сад, зоряна ніч). Наліпки — Twemoji (CC BY 4.0), файли stk_*.svg.
Слова — Twemoji (CC BY 4.0) + власні SVG (notebook, desk, bookshelf, board, doll, баночки з фарбою).
"""
import argparse
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
DECK = HERE.parent
ROOT = HERE.parents[3]
GAME = ROOT / "teaching/presentations/2026-12-03_beehive-starter-i-can-dance_Pre-A1/interactive/img"
ap = argparse.ArgumentParser()
ap.add_argument("--assets", required=True)
A = ap.parse_args()
TW = Path(A.assets) / "node_modules/@twemoji/svg"
OUT = DECK / "img"
OUT.mkdir(exist_ok=True)

for n in ("coin", "lingo-px", "lingo-px-l", "think", "trophy", "star", "house", "party", "popcorn"):
    shutil.copy(GAME / f"{n}.png", OUT / f"{n}.png")

TWEMOJI = {
    "bag": "1f392", "book": "1f4d5", "ruler": "1f4cf", "crayon": "1f58d", "pencil": "270f",
    "chair": "1fa91", "apple": "1f34e", "ant": "1f41c", "boat": "1f6a3", "butterfly": "1f98b", "crab": "1f980",
    "caterpillar": "1f41b", "dinosaur": "1f995", "rabbit": "1f407", "dog": "1f415", "blackcat": "1f408-200d-2b1b",
    "flamingo": "1f9a9", "bird": "1f426", "squirrel": "1f43f", "bear": "1f43b", "car": "1f697", "kite": "1fa81",
    "balloon": "1f388", "flower": "1f33a", "leaf": "1f343", "tree": "1f333", "blossom": "1f338", "rainbow": "1f308",
    "palette": "1f3a8", "books": "1f4da",
}
for n, c in TWEMOJI.items():
    shutil.copy(TW / f"{c}.svg", OUT / f"{n}.svg")

SVG = {}
SVG["desk"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<rect x="8" y="40" width="84" height="9" rx="2.5" fill="#D9954F"/><rect x="8" y="47" width="84" height="4" fill="#A9672E"/>
<rect x="15" y="51" width="8" height="41" rx="1.5" fill="#A9672E"/><rect x="77" y="51" width="8" height="41" rx="1.5" fill="#A9672E"/>
<rect x="23" y="51" width="54" height="15" fill="#C27F3F"/><rect x="44" y="56" width="12" height="3.5" rx="1.75" fill="#7A4A1E"/></svg>"""

books, cols = [], ["#E53935", "#3D86D9", "#F5B82E", "#47A03C", "#7C5AA1", "#F08A2C", "#E35D8F", "#26A69A"]
for row, base in enumerate((37, 64, 91)):
    x, k = 21.0, row * 3
    for w, h in ((7, 22), (6, 19), (8, 24), (6, 20), (7, 23), (5, 17), (8, 21), (6, 22)):
        if x + w > 79:
            break
        books.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" rx="1" fill="{cols[k % 8]}"/>'
                     f'<rect x="{x + 1}" y="{base - h + 4}" width="{w - 2}" height="2" fill="#fff" opacity=".7"/>')
        k += 1
        x += w + 0.8
SVG["bookshelf"] = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect x="14" y="6" width="72" height="90" rx="3" fill="#A9672E"/>'
                    '<rect x="19" y="11" width="62" height="80" fill="#F6E7CF"/>' + "".join(books) +
                    '<rect x="19" y="37" width="62" height="4" fill="#A9672E"/><rect x="19" y="64" width="62" height="4" fill="#A9672E"/></svg>')
SVG["notebook"] = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
                   '<rect x="20" y="10" width="68" height="84" rx="5" fill="#1E6FD0"/>'
                   '<rect x="24" y="13" width="61" height="78" rx="3" fill="#2F80ED"/>'
                   '<rect x="30" y="20" width="52" height="66" rx="2" fill="#FFFFFF"/>'
                   '<rect x="34" y="25" width="44" height="9" rx="2" fill="#F5B82E"/>'
                   '<rect x="34" y="40" width="44" height="2" rx="1" fill="#9EC9F5"/><rect x="34" y="49" width="44" height="2" rx="1" fill="#9EC9F5"/><rect x="34" y="58" width="44" height="2" rx="1" fill="#9EC9F5"/><rect x="34" y="67" width="44" height="2" rx="1" fill="#9EC9F5"/><rect x="34" y="76" width="44" height="2" rx="1" fill="#9EC9F5"/>'
                   '<rect x="17" y="18" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#5A2D6E" stroke-width="1.2"/><rect x="17" y="30" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#5A2D6E" stroke-width="1.2"/><rect x="17" y="42" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#5A2D6E" stroke-width="1.2"/><rect x="17" y="54" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#5A2D6E" stroke-width="1.2"/><rect x="17" y="66" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#5A2D6E" stroke-width="1.2"/><rect x="17" y="78" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#5A2D6E" stroke-width="1.2"/></svg>')
SVG["board"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<rect x="5" y="14" width="90" height="62" rx="3" fill="#B9773A"/><rect x="10" y="19" width="80" height="52" fill="#2F6E4F"/>
<path d="M20 36 q6 -6 12 0 t12 0 t12 0" stroke="#fff" stroke-width="2.4" fill="none" opacity=".8"/>
<circle cx="70" cy="40" r="7" fill="none" stroke="#FDD835" stroke-width="2.4"/><path d="M24 56 h22 M24 62 h14" stroke="#fff" stroke-width="2.4" opacity=".75"/>
<rect x="18" y="76" width="64" height="5" rx="1.5" fill="#8E5A2B"/><rect x="28" y="73.5" width="10" height="3" rx="1.2" fill="#fff"/>
<rect x="44" y="73.5" width="6" height="3" rx="1.2" fill="#FDD835"/></svg>"""
SVG["doll"] = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<circle cx="28" cy="34" r="8" fill="#F5B82E"/><circle cx="72" cy="34" r="8" fill="#F5B82E"/><circle cx="50" cy="28" r="19" fill="#F5B82E"/>
<circle cx="25" cy="26" r="4.2" fill="#E35D8F"/><circle cx="75" cy="26" r="4.2" fill="#E35D8F"/>
<line x1="38" y1="53" x2="25" y2="67" stroke="#FFD9B8" stroke-width="5.5" stroke-linecap="round"/><line x1="62" y1="53" x2="75" y2="67" stroke="#FFD9B8" stroke-width="5.5" stroke-linecap="round"/>
<rect x="40" y="80" width="6.5" height="11" fill="#FFD9B8"/><rect x="53.5" y="80" width="6.5" height="11" fill="#FFD9B8"/>
<ellipse cx="42.5" cy="93" rx="5.5" ry="3" fill="#7C5AA1"/><ellipse cx="57.5" cy="93" rx="5.5" ry="3" fill="#7C5AA1"/>
<path d="M38 46 H62 L73 82 H27 Z" fill="#E35D8F"/><circle cx="42" cy="64" r="2" fill="#fff"/><circle cx="56" cy="70" r="2" fill="#fff"/><circle cx="48" cy="76" r="2" fill="#fff"/><circle cx="60" cy="58" r="2" fill="#fff"/>
<path d="M43 46 L50 53 L57 46 Z" fill="#fff"/><circle cx="50" cy="31" r="15" fill="#FFD9B8"/><path d="M35 28 Q50 10 65 28 Q58 21 50 23 Q42 21 35 28Z" fill="#F5B82E"/>
<circle cx="44" cy="32" r="2.2" fill="#2B2B2B"/><circle cx="56" cy="32" r="2.2" fill="#2B2B2B"/><circle cx="40" cy="37.5" r="2.6" fill="#F7A8B8"/><circle cx="60" cy="37.5" r="2.6" fill="#F7A8B8"/>
<path d="M45 38.5 Q50 43 55 38.5" stroke="#C0392B" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>"""

COLOURS = {"red": "#E53935", "orange": "#FB8C00", "yellow": "#FDD835", "green": "#43A047", "blue": "#1E88E5", "purple": "#8E44AD",
           "black": "#222222", "white": "#FFFFFF", "pink": "#F48FB1", "brown": "#8D5A2B"}
for cn, c in COLOURS.items():
    SVG["pot_" + cn] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
<path d="M18 36 H82 V80 Q82 92 70 92 H30 Q18 92 18 80 Z" fill="{c}" stroke="#5A2D6E" stroke-width="3.5"/>
<rect x="26" y="46" width="7" height="34" rx="3.5" fill="#fff" opacity="{0 if cn == 'white' else .4}"/>
<rect x="13" y="26" width="74" height="13" rx="5" fill="#F3F1F8" stroke="#5A2D6E" stroke-width="3.5"/>
<path d="M22 27 Q28 10 44 16 Q52 4 64 14 Q78 10 79 27 Z" fill="{c}" stroke="#5A2D6E" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M60 39 v10 q0 5 4 5 q4 0 4 -5 v-10" fill="{c}" stroke="#5A2D6E" stroke-width="3"/></svg>"""

# ---------- girly backgrounds (1280x720) ----------
import random

INK = "#5A2D6E"


def heart(cx, cy, s, fill, op=1.0, rot=0):
    return (f'<path transform="translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({s / 10:.3f})" fill="{fill}" opacity="{op}" '
            'd="M0 9 C-6 4 -10 1 -10 -3 C-10 -7 -7 -9 -4.5 -9 C-2.5 -9 -0.8 -7.8 0 -6 C0.8 -7.8 2.5 -9 4.5 -9 C7 -9 10 -7 10 -3 C10 1 6 4 0 9Z"/>')


def sparkle(cx, cy, r, fill, op=1.0):
    k = r * 0.22
    return (f'<path fill="{fill}" opacity="{op}" d="M{cx} {cy - r} Q{cx + k} {cy - k} {cx + r} {cy} Q{cx + k} {cy + k} {cx} {cy + r} '
            f'Q{cx - k} {cy + k} {cx - r} {cy} Q{cx - k} {cy - k} {cx} {cy - r}Z"/>')


def cloud(x, y, s, op=0.95):
    return (f'<g fill="#fff" opacity="{op}" transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="46" ry="22"/>'
            '<circle cx="-18" cy="-14" r="20"/><circle cx="14" cy="-20" r="26"/><circle cx="38" cy="-4" r="18"/></g>')


def flower(x, y, r, petal):
    ps = "".join(f'<circle cx="{x + r * 0.9 * __import__("math").cos(a / 5 * 6.2832):.1f}" cy="{y + r * 0.9 * __import__("math").sin(a / 5 * 6.2832):.1f}" r="{r * 0.62:.1f}" fill="{petal}"/>' for a in range(5))
    return ps + f'<circle cx="{x}" cy="{y}" r="{r * 0.5:.1f}" fill="#FFD166"/>'


def grad(id_, top, bottom):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1280" height="720" fill="url(#{id_})"/>')


def scatter(seed, n, fn):
    rnd = random.Random(seed)
    return "".join(fn(rnd, i) for i in range(n))


def svg_bg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" preserveAspectRatio="xMidYMid slice">{body}</svg>'


PASTEL = ["#FF9EC6", "#C79BFF", "#FFC86B", "#8FD0FF", "#9EE6B4"]
BGS = {}
BGS["bg_sky"] = svg_bg(grad("g", "#CFE3FF", "#FFE3F1")
    + cloud(150, 120, 1.2) + cloud(560, 70, .8, .85) + cloud(1010, 150, 1.1) + cloud(330, 600, .9, .8) + cloud(1150, 560, 1.0, .85)
    + scatter(1, 26, lambda r, i: sparkle(r.randint(20, 1260), r.randint(20, 700), r.randint(5, 11), "#fff", .9))
    + scatter(2, 14, lambda r, i: heart(r.randint(20, 1260), r.randint(20, 700), r.randint(8, 14), "#FF9EC6", .45, r.randint(-25, 25))))
dots = "".join(f'<circle cx="{x + (20 if (y // 40) % 2 else 0)}" cy="{y}" r="3.2" fill="#E2CFFF"/>' for y in range(20, 720, 40) for x in range(20, 1280, 40))
BGS["bg_lilac"] = svg_bg(grad("g", "#EFE5FF", "#FBF6FF") + dots
    + scatter(3, 16, lambda r, i: heart(r.randint(20, 1260), r.randint(20, 700), r.randint(9, 15), "#F7A8CB", .5, r.randint(-25, 25)))
    + scatter(4, 14, lambda r, i: sparkle(r.randint(20, 1260), r.randint(20, 700), r.randint(6, 12), "#C7A4F5", .8)))
BGS["bg_sand"] = svg_bg(grad("g", "#FFE9DE", "#FFF7F1")
    + "".join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#FFDCCB" opacity=".45"/>' for y in range(0, 720, 80) for x in range((y // 80) % 2 * 40, 1280, 80))
    + scatter(5, 18, lambda r, i: heart(r.randint(20, 1260), r.randint(20, 700), r.randint(9, 15), "#FFA9C9", .55, r.randint(-25, 25))))
hills = ('<path d="M0 560 Q200 500 420 548 T860 540 T1280 530 V720 H0Z" fill="#C6EBB7"/>'
         '<path d="M0 610 Q260 560 520 600 T1000 590 T1280 600 V720 H0Z" fill="#A9DE98"/>')
BGS["bg_jungle"] = svg_bg(grad("g", "#D3E8FF", "#FFEFF6") + cloud(170, 110, 1.0) + cloud(760, 80, .8, .9) + cloud(1120, 150, 1.0)
    + '<g opacity=".35" fill="none" stroke-width="16"><path d="M80 330 A300 300 0 0 1 680 330" stroke="#FF9EC6"/><path d="M96 330 A284 284 0 0 1 664 330" stroke="#FFC86B"/>'
      '<path d="M112 330 A268 268 0 0 1 648 330" stroke="#9EE6B4"/><path d="M128 330 A252 252 0 0 1 632 330" stroke="#8FD0FF"/><path d="M144 330 A236 236 0 0 1 616 330" stroke="#C79BFF"/></g>'
    + hills + scatter(6, 22, lambda r, i: flower(r.randint(20, 1260), r.randint(575, 705), r.randint(8, 13), r.choice(["#FF9EC6", "#C79BFF", "#fff", "#FF7FA8"]))))
BGS["bg_night"] = svg_bg(grad("g", "#2D1B4E", "#6B3A8E")
    + scatter(7, 60, lambda r, i: sparkle(r.randint(10, 1270), r.randint(10, 710), r.randint(3, 8), r.choice(["#fff", "#FFE29A", "#FFC2DA"]), .9))
    + '<circle cx="1160" cy="190" r="46" fill="#FFF1B8"/><circle cx="1180" cy="172" r="42" fill="#3E2463"/>')
rays = "".join(
    f'<path d="M640 380 L{640 + 1600 * __import__("math").cos(a * 6.2832 / 24):.0f} {380 + 1600 * __import__("math").sin(a * 6.2832 / 24):.0f} '
    f'L{640 + 1600 * __import__("math").cos((a + 1) * 6.2832 / 24):.0f} {380 + 1600 * __import__("math").sin((a + 1) * 6.2832 / 24):.0f}Z" fill="#FFD6E8"/>'
    for a in range(0, 24, 2))
BGS["bg_yes"] = svg_bg('<rect width="1280" height="720" fill="#FFEAF3"/>' + rays
    + '<defs><radialGradient id="r"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs><circle cx="640" cy="380" r="420" fill="url(#r)"/>'
    + scatter(8, 26, lambda r, i: heart(r.randint(20, 1260), r.randint(20, 700), r.randint(9, 16), r.choice(PASTEL), .8, r.randint(-30, 30)))
    + scatter(9, 30, lambda r, i: f'<circle cx="{r.randint(10, 1270)}" cy="{r.randint(10, 710)}" r="{r.randint(3, 6)}" fill="{r.choice(PASTEL)}"/>'))
BGS["bg_oops"] = svg_bg(grad("g", "#E2E7FF", "#F4ECFF") + cloud(200, 150, 1.0) + cloud(1050, 120, .9) + cloud(900, 600, 1.1, .8)
    + scatter(10, 16, lambda r, i: sparkle(r.randint(20, 1260), r.randint(20, 700), r.randint(5, 10), "#B9A2F0", .7)))
for n, s in BGS.items():
    (OUT / f"{n}.svg").write_text(s, encoding="utf-8")

# ---------- stickers (Twemoji) ----------
STICKERS = {"bee": "1f41d", "cherries": "1f352", "ladybug": "1f41e", "hedgehog": "1f994", "tulip": "1f337", "koala": "1f428",
            "cake": "1f370", "heart": "1f496", "penguin": "1f427", "gem": "1f48e", "carousel": "1f3a0", "skate": "1f6fc",
            "peacock": "1f99a", "glowstar": "1f31f"}  # a NEW set: Anfisa does not like the same stickers in every lesson
for n, c in STICKERS.items():
    shutil.copy(TW / f"{c}.svg", OUT / f"stk_{n}.svg")


for n, s in SVG.items():
    (OUT / f"{n}.svg").write_text(s, encoding="utf-8")
print(len(list(OUT.iterdir())), "files in", OUT)
