#!/usr/bin/env python3
"""Картинки для гри «Anfisa's Beehive Adventure» (Beehive Starter, Units 1–2) → ../img/.

python3 build_assets.py --assets <папка, де лежить node_modules з @twemoji/svg>
Ігрові картинки (фони, монетка, піксельне кошеня Lingo) — з гри «I can dance!» (Unit 5).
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

for n in ("bg_sky", "bg_lilac", "bg_night", "bg_oops", "bg_sand", "bg_yes", "bg_jungle", "coin", "lingo-px", "lingo-px-l",
          "speaker", "think", "trophy", "star", "house", "up", "down", "party",
          "popcorn"):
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
                   '<rect x="17" y="18" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#152547" stroke-width="1.2"/><rect x="17" y="30" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#152547" stroke-width="1.2"/><rect x="17" y="42" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#152547" stroke-width="1.2"/><rect x="17" y="54" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#152547" stroke-width="1.2"/><rect x="17" y="66" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#152547" stroke-width="1.2"/><rect x="17" y="78" width="12" height="4.5" rx="2.25" fill="#C9CED8" stroke="#152547" stroke-width="1.2"/></svg>')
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
<path d="M18 36 H82 V80 Q82 92 70 92 H30 Q18 92 18 80 Z" fill="{c}" stroke="#152547" stroke-width="3.5"/>
<rect x="26" y="46" width="7" height="34" rx="3.5" fill="#fff" opacity="{0 if cn == 'white' else .4}"/>
<rect x="13" y="26" width="74" height="13" rx="5" fill="#F3F1F8" stroke="#152547" stroke-width="3.5"/>
<path d="M22 27 Q28 10 44 16 Q52 4 64 14 Q78 10 79 27 Z" fill="{c}" stroke="#152547" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M60 39 v10 q0 5 4 5 q4 0 4 -5 v-10" fill="{c}" stroke="#152547" stroke-width="3"/></svg>"""

for n, s in SVG.items():
    (OUT / f"{n}.svg").write_text(s, encoding="utf-8")
print(len(list(OUT.iterdir())), "files in", OUT)
