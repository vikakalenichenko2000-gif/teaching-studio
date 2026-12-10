#!/usr/bin/env python3
"""Велика настільна гра «Lingo's Big Adventure» — Beehive Starter, Units 1–5 (1 клас) → PDF.

Сторінки PDF:
  1–4  поле гри: 4 аркуші A4 (альбомна) → склеїти 2×2 (≈ 57 × 40 см)
  5    Mystery cards (16)
  6    Simon says cards (16)
  7    фішки-котики (8 кольорів), кубик-розгортка, зірочки
  8    інструкція для вчителя (українською)

Використання:
    python3 build_board_game.py --assets <папка, де лежить node_modules> [--out гра.pdf] [--html debug.html]
node_modules має містити @twemoji/svg, @fontsource/nunito, @fontsource/playfair-display (npm).
Картинки: Twemoji (CC BY 4.0), Microsoft Fluent Emoji (MIT) з уроку Unit 5, власні SVG-малюнки.
Рендер: Chromium через Playwright (Node); склеювання сторінок — pypdf.
"""
import argparse
import base64
import html
import io
import json
import os
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
U5IMG = ROOT / "teaching/presentations/2026-12-03_beehive-starter-i-can-dance_Pre-A1/interactive/img"

ap = argparse.ArgumentParser()
ap.add_argument("--assets", required=True)
ap.add_argument("--out", default=str(HERE.parent / "2026-12-10_beehive-starter-big-review-board-game_Pre-A1.pdf"))
ap.add_argument("--html", default="")
A = ap.parse_args()
NM = Path(A.assets) / "node_modules"


def uri(data, mime):
    return f"data:{mime};base64," + base64.b64encode(data).decode()


def font(face, weight, family, subsets=("latin", "cyrillic")):
    out = []
    for sub in subsets:
        p = NM / "@fontsource" / family / "files" / f"{family}-{sub}-{weight}-normal.woff2"
        out.append(f"@font-face{{font-family:'{face}';font-weight:{weight};"
                   f"src:url({uri(p.read_bytes(), 'font/woff2')}) format('woff2');}}")
    return "".join(out)


FONTS = "".join(font("Nunito", w, "nunito") for w in (400, 700, 800, 900)) + \
    "".join(font("Playfair", w, "playfair-display") for w in (700, 800))

# ---------------------------------------------------------------- images → CSS classes
IMG = {}  # class name -> data uri


def tw(name, code):
    IMG[name] = uri((NM / "@twemoji/svg" / f"{code}.svg").read_bytes(), "image/svg+xml")


def fluent(name, file):
    IMG[name] = uri((U5IMG / file).read_bytes(), "image/png")


def own(name, svg):
    if "xmlns" not in svg:
        svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    IMG[name] = uri(svg.encode(), "image/svg+xml")


for n, c in {
    # Unit 1 · classroom
    "bag": "1f392", "book": "1f4d5", "notebook": "1f4d3", "ruler": "1f4cf", "crayon": "1f58d",
    "pen": "1f58a", "pencil": "270f", "chair": "1fa91",
    # Unit 3 · farm
    "cow": "1f404", "goat": "1f410", "sheep": "1f411", "duck": "1f986", "chicken": "1f414",
    "horse": "1f40e", "dog": "1f415", "cat": "1f408", "bird": "1f426", "rabbit": "1f407",
    # Unit 4 · food
    "carrot": "1f955", "potato": "1f954", "beans": "1fad8", "meat": "1f356", "rice": "1f35a",
    "cake": "1f382", "biscuit": "1f36a", "milk": "1f95b",
    # letters A–O
    "apple": "1f34e", "boat": "26f5", "crab": "1f980", "egg": "1f95a", "farmer": "1f9d1-200d-1f33e",
    "girl": "1f467", "hat": "1f452", "insect": "1f41e", "juice": "1f9c3", "kite": "1fa81",
    "leaf": "1f341", "monster": "1f47e", "octopus": "1f419",
    # game & specials
    "question": "2753", "mega": "1f4e3", "ice": "1f9ca", "search": "1f50d", "palms": "1f932",
    "yum": "1f60b", "raise": "1f64b", "art": "1f3a8", "heart": "2764", "flagchk": "1f3c1",
    "trophy": "1f3c6", "like": "1f44d", "dislike": "1f44e", "balloon": "1f388", "star": "2b50",
    "dice": "1f3b2", "mic": "1f3a4",
    # cards
    "nums": "1f522", "abc": "1f524", "point_up": "1f446", "muscle": "1f4aa", "ffwd": "23e9",
    "rew": "23ea", "gift": "1f381", "headtouch": "1f646", "point": "1f449", "wave": "1f44b",
    "music": "1f3b5", "stand": "1f9cd", "turn": "1f504", "nose": "1f443", "shh": "1f92b",
    "eyes": "1f440", "ear": "1f442", "openbook": "1f4d6", "clap": "1f44f", "handsup": "1f64c",
}.items():
    tw(n, c)

for n in ("run", "walk", "climb", "jump", "kick", "throw", "dance", "sing", "piano", "drums"):
    fluent(n, f"{n}.png")
fluent("kitty", "lingo-px.png")

# ---- own drawings (viewBox 0 0 100 100)
own("desk", """<svg viewBox="0 0 100 100">
<rect x="8" y="40" width="84" height="9" rx="2.5" fill="#D9954F"/><rect x="8" y="47" width="84" height="4" fill="#A9672E"/>
<rect x="15" y="51" width="8" height="41" rx="1.5" fill="#A9672E"/><rect x="77" y="51" width="8" height="41" rx="1.5" fill="#A9672E"/>
<rect x="23" y="51" width="54" height="15" fill="#C27F3F"/><rect x="44" y="56" width="12" height="3.5" rx="1.75" fill="#7A4A1E"/>
<rect x="18" y="30" width="30" height="10" rx="1.5" fill="#3D86D9"/><rect x="20" y="33.5" width="26" height="3" fill="#fff"/>
<g transform="rotate(-10 72 33)"><rect x="56" y="30.5" width="24" height="5.5" rx="1" fill="#F5B82E"/>
<polygon points="80,30.5 87,33.25 80,36" fill="#F3D7A8"/><polygon points="84.5,32.3 87,33.25 84.5,34.2" fill="#333"/>
<rect x="53" y="30.5" width="4" height="5.5" rx="1" fill="#F08AA0"/></g></svg>""")

_books = []
_cols = ["#E53935", "#3D86D9", "#F5B82E", "#47A03C", "#7C5AA1", "#F08A2C", "#E35D8F", "#26A69A"]
for row, base in enumerate((37, 64, 91)):
    x, k = 21.0, row * 3
    for w, h in ((7, 22), (6, 19), (8, 24), (6, 20), (7, 23), (5, 17), (8, 21), (6, 22)):
        if x + w > 79:
            break
        col = _cols[k % len(_cols)]
        k += 1
        _books.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" rx="1" fill="{col}"/>'
                      f'<rect x="{x + 1}" y="{base - h + 4}" width="{w - 2}" height="2" fill="#fff" opacity=".7"/>')
        x += w + 0.8
own("bookshelf", '<svg viewBox="0 0 100 100"><rect x="14" y="6" width="72" height="90" rx="3" fill="#A9672E"/>'
    '<rect x="19" y="11" width="62" height="80" fill="#F6E7CF"/>' + "".join(_books) +
    '<rect x="19" y="37" width="62" height="4" fill="#A9672E"/><rect x="19" y="64" width="62" height="4" fill="#A9672E"/></svg>')

own("board", """<svg viewBox="0 0 100 100">
<rect x="5" y="14" width="90" height="62" rx="3" fill="#B9773A"/><rect x="10" y="19" width="80" height="52" fill="#2F6E4F"/>
<text x="50" y="53" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="700" font-size="22" fill="#fff" opacity=".93">ABC</text>
<path d="M22 61 q6 -5 12 0 t12 0" stroke="#fff" stroke-width="2" fill="none" opacity=".75"/>
<text x="74" y="64" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-weight="700" font-size="10" fill="#FDD835">1 2 3</text>
<rect x="18" y="76" width="64" height="5" rx="1.5" fill="#8E5A2B"/><rect x="28" y="73.5" width="10" height="3" rx="1.2" fill="#fff"/>
<rect x="44" y="73.5" width="6" height="3" rx="1.2" fill="#FDD835"/><rect x="62" y="72.5" width="12" height="4" rx="1" fill="#4A90E2"/></svg>""")

own("net", """<svg viewBox="0 0 100 100">
<defs><clipPath id="b"><path d="M46 40 Q50 88 78 88 Q96 84 86 40 Z"/></clipPath></defs>
<line x1="12" y1="94" x2="48" y2="46" stroke="#B9773A" stroke-width="7" stroke-linecap="round"/>
<path d="M46 40 Q50 88 78 88 Q96 84 86 40 Z" fill="#EAF4FF"/>
<g clip-path="url(#b)" stroke="#8DB8E6" stroke-width="1.6">
<path d="M40 50 H100 M40 60 H100 M40 70 H100 M40 80 H100"/><path d="M52 30 V100 M62 30 V100 M72 30 V100 M82 30 V100"/></g>
<ellipse cx="66" cy="38" rx="21" ry="9" fill="none" stroke="#3D86D9" stroke-width="4.5"/>
<path d="M18 22 q4 -8 8 0 q4 -8 8 0 l-8 6 z" fill="#F5B82E"/><path d="M26 22 v9" stroke="#333" stroke-width="1.5"/></svg>""")

own("doll", """<svg viewBox="0 0 100 100">
<circle cx="28" cy="34" r="8" fill="#F5B82E"/><circle cx="72" cy="34" r="8" fill="#F5B82E"/>
<circle cx="50" cy="28" r="19" fill="#F5B82E"/>
<circle cx="25" cy="26" r="4.2" fill="#E35D8F"/><circle cx="75" cy="26" r="4.2" fill="#E35D8F"/>
<line x1="38" y1="53" x2="25" y2="67" stroke="#FFD9B8" stroke-width="5.5" stroke-linecap="round"/>
<line x1="62" y1="53" x2="75" y2="67" stroke="#FFD9B8" stroke-width="5.5" stroke-linecap="round"/>
<rect x="40" y="80" width="6.5" height="11" fill="#FFD9B8"/><rect x="53.5" y="80" width="6.5" height="11" fill="#FFD9B8"/>
<ellipse cx="42.5" cy="93" rx="5.5" ry="3" fill="#7C5AA1"/><ellipse cx="57.5" cy="93" rx="5.5" ry="3" fill="#7C5AA1"/>
<path d="M38 46 H62 L73 82 H27 Z" fill="#E35D8F"/>
<circle cx="42" cy="64" r="2" fill="#fff"/><circle cx="56" cy="70" r="2" fill="#fff"/><circle cx="48" cy="76" r="2" fill="#fff"/><circle cx="60" cy="58" r="2" fill="#fff"/>
<path d="M43 46 L50 53 L57 46 Z" fill="#fff"/>
<circle cx="50" cy="31" r="15" fill="#FFD9B8"/>
<path d="M35 28 Q50 10 65 28 Q58 21 50 23 Q42 21 35 28Z" fill="#F5B82E"/>
<circle cx="44" cy="32" r="2.2" fill="#2B2B2B"/><circle cx="56" cy="32" r="2.2" fill="#2B2B2B"/>
<circle cx="40" cy="37.5" r="2.6" fill="#F7A8B8"/><circle cx="60" cy="37.5" r="2.6" fill="#F7A8B8"/>
<path d="M45 38.5 Q50 43 55 38.5" stroke="#C0392B" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>""")

own("water", """<svg viewBox="0 0 100 100">
<path d="M24 16 H72 L66 90 Q65 94 61 94 H35 Q31 94 30 90 Z" fill="#EEF8FF" stroke="#8FC3EC" stroke-width="2.5"/>
<path d="M27.6 38 H68.4 L65.3 88.5 Q65 91.5 61 91.5 H35 Q31 91.5 30.7 88.5 Z" fill="#6BBBF0"/>
<path d="M27.6 38 Q37.8 34 48 38 T68.4 38 L68 43 Q58 39 48 43 T28 43 Z" fill="#A6DBFB"/>
<rect x="34" y="47" width="5" height="34" rx="2.5" fill="#fff" opacity=".6"/>
<path d="M85 8 Q94 23 85 30 Q76 23 85 8Z" fill="#2E8DE3"/><path d="M84 30 Q90 41 84 46 Q78 41 84 30Z" fill="#6BBBF0" transform="translate(4 12) scale(.8)"/></svg>""")

own("yogurt", """<svg viewBox="0 0 100 100">
<line x1="40" y1="34" x2="27" y2="7" stroke="#A3ABBD" stroke-width="4.5" stroke-linecap="round"/>
<path d="M20 38 H80 L72 90 Q71 94 67 94 H33 Q29 94 28 90 Z" fill="#FFFFFF" stroke="#E35D8F" stroke-width="3"/>
<path d="M23 54 H77 L74.3 72 H25.7 Z" fill="#FCE6EE"/>
<circle cx="50" cy="63.5" r="6.5" fill="#E53935"/><path d="M45 57 L50 59.5 L55 57 L50 55 Z" fill="#47A03C"/>
<circle cx="48" cy="63" r=".9" fill="#FFE082"/><circle cx="52.5" cy="65.5" r=".9" fill="#FFE082"/><circle cx="49.5" cy="67" r=".9" fill="#FFE082"/>
<ellipse cx="50" cy="38" rx="30" ry="6.5" fill="#FFF7FA" stroke="#E35D8F" stroke-width="3"/>
<ellipse cx="50" cy="38" rx="25.5" ry="4" fill="#FBD3E0"/>
<ellipse cx="41" cy="36" rx="6" ry="2.6" fill="#A3ABBD"/>
<path d="M70 35 Q88 24 84 8 Q74 15 62 33 Z" fill="#C9B6F0" stroke="#9A7FD0" stroke-width="1.2"/></svg>""")

SPLAT = ("M50 12 C62 10 66 22 74 20 C86 18 92 30 86 40 C82 47 92 52 90 62 C88 74 76 74 72 82 "
         "C68 90 58 92 52 86 C46 80 40 92 30 86 C20 80 26 72 18 66 C8 58 12 46 20 42 "
         "C28 38 18 28 26 20 C34 12 42 14 50 12 Z")
COLOURS = {"red": "#E53935", "orange": "#FB8C00", "yellow": "#FDD835", "green": "#43A047", "blue": "#1E88E5",
           "purple": "#8E44AD", "black": "#222222", "white": "#FFFFFF", "brown": "#8D5A2B", "pink": "#F48FB1"}
for cn, hexc in COLOURS.items():
    stroke = "#A9A9BC" if cn == "white" else "rgba(0,0,0,.18)"
    own("c_" + cn, f'<svg viewBox="0 0 100 100"><path d="{SPLAT}" fill="{hexc}" stroke="{stroke}" stroke-width="2.5"/>'
        f'<circle cx="88" cy="18" r="5" fill="{hexc}" stroke="{stroke}" stroke-width="2"/>'
        f'<circle cx="13" cy="84" r="4" fill="{hexc}" stroke="{stroke}" stroke-width="2"/>'
        f'<ellipse cx="38" cy="34" rx="7" ry="4" fill="#fff" opacity="{0.0 if cn == "white" else 0.35}"/></svg>')

own("cutstar", '<svg viewBox="0 0 100 100"><polygon points="50,5 61,37 95,38 68,59 78,92 50,73 22,92 32,59 5,38 39,37" '
    'fill="#F5C23A" stroke="#C98A12" stroke-width="3" stroke-linejoin="round"/>'
    '<polygon points="50,22 56,40 74,41 60,52 65,70 50,60 35,70 40,52 26,41 44,40" fill="#FBE08A"/></svg>')

FLAG = ('<svg class="flag" viewBox="0 0 60 44"><rect width="60" height="44" fill="#1F3A8A"/>'
        '<path d="M0 0L60 44M60 0L0 44" stroke="#fff" stroke-width="9"/><path d="M0 0L60 44M60 0L0 44" stroke="#C8102E" stroke-width="4"/>'
        '<path d="M30 0V44M0 22H60" stroke="#fff" stroke-width="13"/><path d="M30 0V44M0 22H60" stroke="#C8102E" stroke-width="7"/></svg>')

# ---------------------------------------------------------------- recoloured kitten pawns
PAWNS = [("red", 0, 2.6, 0.95), ("orange", 26, 2.6, 1.0), ("yellow", 50, 2.5, 1.0), ("green", 118, 2.3, 0.85),
         ("blue", 212, 2.5, 0.97), ("purple", None, 1, 1), ("pink", 328, 1.9, 1.0), ("brown", 26, 2.0, 0.62)]


def recolour(target_h, ks, kv):
    im = Image.open(U5IMG / "lingo-px.png").convert("RGBA")
    if target_h is None:
        return im
    a = np.asarray(im).astype(np.float32) / 255.0
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    mx, mn = a[..., :3].max(-1), a[..., :3].min(-1)
    d = mx - mn
    h = np.zeros_like(mx)
    m = d > 1e-6
    rr = m & (mx == r)
    gg = m & (mx == g) & ~rr
    bb = m & ~rr & ~gg
    h[rr] = ((g - b)[rr] / d[rr]) % 6
    h[gg] = (b - r)[gg] / d[gg] + 2
    h[bb] = (r - g)[bb] / d[bb] + 4
    h *= 60
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    v = mx
    sel = (h >= 238) & (h <= 292) & (s > 0.12) & (al > 0)
    nh = np.full_like(h, target_h)
    ns = np.clip(s * ks, 0, 1)
    nv = np.clip(v * kv, 0, 1)
    c = nv * ns
    hp = nh / 60
    x = c * (1 - np.abs(hp % 2 - 1))
    z = np.zeros_like(c)
    i = np.floor(hp).astype(int) % 6
    rgb = np.stack([np.select([i == 0, i == 1, i == 2, i == 3, i == 4, i == 5], [c, x, z, z, x, c]),
                    np.select([i == 0, i == 1, i == 2, i == 3, i == 4, i == 5], [x, c, c, x, z, z]),
                    np.select([i == 0, i == 1, i == 2, i == 3, i == 4, i == 5], [z, z, x, c, c, x])], -1)
    rgb += (nv - c)[..., None]
    out = a.copy()
    out[..., :3] = np.where(sel[..., None], rgb, a[..., :3])
    return Image.fromarray((out * 255).round().astype(np.uint8), "RGBA")


for name, hh, ks, kv in PAWNS:
    buf = io.BytesIO()
    recolour(hh, ks, kv).save(buf, "PNG", optimize=True)
    IMG["pawn_" + name] = uri(buf.getvalue(), "image/png")

IMG_CSS = "".join(f".im-{k}{{background-image:url({v})}}" for k, v in IMG.items())


def pic(name, cls="pic", style=""):
    return f'<i class="{cls} im-{name}"{f" style={chr(34)}{style}{chr(34)}" if style else ""}></i>'


esc = html.escape

# ---------------------------------------------------------------- board geometry (mm)
BW, BH = 570.0, 396.0  # whole board (2 × 285, 2 × 198)
CW, CH, BY = 47.5, 49.5, 49.5  # cell, banner height
INS = 2.5
TW, TH = CW - 2 * INS, CH - 2 * INS

ZONES = {
    1: dict(name="School", m="#3D86D9", l="#E4EFFC", d="#1C5AA3"),
    2: dict(name="Colours", m="#E35D8F", l="#FCE7EF", d="#AD3265"),
    3: dict(name="Farm", m="#47A03C", l="#E6F4E1", d="#2B6E24"),
    4: dict(name="Food", m="#F08A2C", l="#FDEBDA", d="#A85410"),
    5: dict(name="Play", m="#7C5AA1", l="#EEE6FB", d="#523577"),
}


def cell(i):
    rb, k = (i - 1) // 12, (i - 1) % 12
    c = k if rb % 2 == 0 else 11 - k
    r = 6 - rb
    return c, r, rb, c * CW, BY + r * CH


# ladders (up) and slides (down): start -> end, always neighbouring rows, same column
LADDERS = [(9, 16), (21, 28), (44, 53), (69, 76)]
SLIDES = [(30, 19), (51, 46), (78, 67)]
for a, b in LADDERS + SLIDES:
    assert cell(a)[0] == cell(b)[0] and abs(cell(a)[1] - cell(b)[1]) == 1, (a, b)
SHIFT = {i for p in LADDERS + SLIDES for i in p}

# ---------------------------------------------------------------- tile content
T = {}


def item(i, z, img, label, snd=None):
    T[i] = dict(kind="item", z=z, img=img, label=label, snd=snd)


def count(i, z, img, n, label):
    T[i] = dict(kind="count", z=z, img=img, n=n, label=label)


def letter(i, z, L, img, word):
    T[i] = dict(kind="letter", z=z, L=L, img=img, label=word)


def special(i, z, icon, title, sub="", ua="", icon2=None):
    T[i] = dict(kind="special", z=z, icon=icon, icon2=icon2, title=title, sub=sub, ua=ua)


def mystery(i, z):
    special(i, z, "question", "Mystery card", "Take a card!", "вчитель читає картку")


def simon(i, z):
    special(i, z, "mega", "Simon says!", "Take a card!", "картка-команда: усі виконують")


T[1] = dict(kind="start", z=0)
# Unit 1 · Let's learn! (2–17)  numbers 1–3, Aa Bb Cc
item(2, 1, "bag", "It's a bag.")
letter(3, 1, "Aa", "apple", "apple")
count(4, 1, "ruler", 1, "one ruler")
item(5, 1, "crayon", "It's a crayon.")
mystery(6, 1)
count(7, 1, "book", 2, "two books")
letter(8, 1, "Bb", "boat", "boat")
item(9, 1, "pen", "It's a pen.")
item(10, 1, "notebook", "It's a notebook.")
special(11, 1, "search", "Where's my…?", "Here it is! Thanks!", "сховай річ — друг знаходить", icon2="bag")
item(12, 1, "desk", "It's a desk.")
letter(13, 1, "Cc", "crab", "crab")
count(14, 1, "pencil", 3, "three pencils")
item(15, 1, "chair", "It's a chair.")
item(16, 1, "bookshelf", "It's a bookshelf.")
item(17, 1, "board", "It's a board.")
# Unit 2 · Colours (18–33)  numbers 4–6, Dd Ee Ff
item(18, 2, "c_red", "It's red.")
item(19, 2, "c_orange", "It's orange.")
simon(20, 2)
count(21, 2, "c_yellow", 4, "four · It's yellow.")
letter(22, 2, "Dd", "doll", "doll")
count(23, 2, "c_green", 5, "five · It's green.")
special(24, 2, "art", "What's your favourite colour?", "It's blue!", "спитай друга", icon2="heart")
item(25, 2, "c_blue", "It's blue.")
letter(26, 2, "Ee", "egg", "egg")
mystery(27, 2)
item(28, 2, "c_purple", "It's purple.")
count(29, 2, "c_pink", 6, "six · It's pink.")
item(30, 2, "c_black", "It's black.")
letter(31, 2, "Ff", "farmer", "farmer")
item(32, 2, "c_white", "It's white.")
item(33, 2, "c_brown", "It's brown.")
# Unit 3 · Farm animals (34–49)  numbers 7–9, Gg Hh Ii
item(34, 3, "cow", "It's a cow.", "Moo!")
letter(35, 3, "Gg", "girl", "girl")
count(36, 3, "duck", 7, "seven ducks")
special(37, 3, "palms", "Hand me a …, please.", "Here you are. Thanks!", "попроси картку чи іграшку")
item(38, 3, "goat", "It's a goat.", "Meh!")
count(39, 3, "sheep", 8, "eight sheep")
mystery(40, 3)
letter(41, 3, "Hh", "hat", "hat")
item(42, 3, "horse", "It's a horse.", "Neigh!")
special(43, 3, "ice", "Freeze!", "1, 2, 3 … 10!", "усі завмирають — хто втримався, бере ⭐")
count(44, 3, "chicken", 9, "nine chickens")
item(45, 3, "dog", "It's a dog.", "Woof!")
letter(46, 3, "Ii", "insect", "insect")
item(47, 3, "cat", "It's a cat.", "Meow!")
item(48, 3, "bird", "It's a bird.", "Tweet!")
item(49, 3, "rabbit", "It's a rabbit.", "Hop!")
# Unit 4 · Let's eat! (50–65)  numbers 10–12, Jj Kk Ll
special(50, 4, "yum", "Do you like…?", "Yes, I do. / No, I don't.", "спитай друга про їжу")
count(51, 4, "carrot", 10, "ten carrots")
letter(52, 4, "Jj", "juice", "juice")
item(53, 4, "rice", "rice")
simon(54, 4)
item(55, 4, "meat", "meat")
count(56, 4, "biscuit", 11, "eleven biscuits")
letter(57, 4, "Kk", "kite", "kite")
item(58, 4, "beans", "beans")
mystery(59, 4)
count(60, 4, "potato", 12, "twelve potatoes")
item(61, 4, "water", "water")
letter(62, 4, "Ll", "leaf", "leaf")
item(63, 4, "milk", "milk")
item(64, 4, "cake", "cake")
item(65, 4, "yogurt", "yogurt")
# Unit 5 · Let's play! (66–83)  numbers 13–14, Mm Nn Oo
item(66, 5, "run", "I can run!")
item(67, 5, "walk", "I can walk!")
letter(68, 5, "Mm", "monster", "monster")
item(69, 5, "climb", "I can climb!")
special(70, 5, "raise", "Can you jump?", "Yes, I can! / No, I can't.", "спитай друга — і покажіть")
item(71, 5, "jump", "I can jump!")
count(72, 5, "star", 13, "thirteen stars")
item(73, 5, "kick", "I can kick!")
letter(74, 5, "Nn", "net", "net")
mystery(75, 5)
item(76, 5, "throw", "I can throw!")
item(77, 5, "dance", "I can dance!")
item(78, 5, "sing", "I can sing!")
count(79, 5, "balloon", 14, "fourteen balloons")
letter(80, 5, "Oo", "octopus", "octopus")
simon(81, 5)
item(82, 5, "piano", "I can play the piano!")
item(83, 5, "drums", "I can play the drums!")
T[84] = dict(kind="finish", z=0)
assert sorted(T) == list(range(1, 85))
for a, b in LADDERS + SLIDES:
    assert T[a]["kind"] in ("item", "count", "letter") and T[b]["kind"] in ("item", "count", "letter"), (a, b)

ZONE_START = {2: 1, 18: 2, 34: 3, 50: 4, 66: 5}


def grid_icons(img, n):
    cols = {1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4, 9: 3, 10: 4, 11: 4, 12: 4, 13: 5, 14: 5}[n]
    rows = -(-n // cols)
    sz = {1: 22, 2: 13, 3: 9.5, 4: 10, 5: 8.5, 6: 8.5, 7: 8, 8: 8, 9: 8, 10: 7.2, 11: 7.2, 12: 7.2, 13: 6.2, 14: 6.2}[n]
    cells = "".join(f'<i class="gi im-{img}" style="width:{sz}mm;height:{sz}mm"></i>' for _ in range(n))
    return (f'<div class="grid" style="grid-template-columns:repeat({cols},{sz}mm);'
            f'grid-template-rows:repeat({rows},{sz}mm)">{cells}</div>')


def tile_html(i):
    t = T[i]
    c, r, rb, x, y = cell(i)
    k = t["kind"]
    sh = " sh" if i in SHIFT else ""
    pos = f'left:{x + INS:.2f}mm;top:{y + INS:.2f}mm'
    if k == "start":
        return (f'<div class="t start" style="{pos}"><b class="big">START</b>{pic("kitty", "kit")}'
                f'<span class="ss">Let\'s play!</span></div>')
    if k == "finish":
        return (f'<div class="t finish" style="{pos}">{pic("trophy", "tro")}<b class="big">FINISH</b>'
                f'<span class="ss">You win! Well done!</span></div>')
    z = t["z"]
    tag = ""
    if i in ZONE_START:
        zz = ZONES[ZONE_START[i]]
        tag = f'<span class="ztag">UNIT {ZONE_START[i]} · {zz["name"]}</span>'
    if k == "special":
        ic = pic(t["icon"], "sic")
        if t["icon2"]:
            ic += pic(t["icon2"], "sic2")
        return (f'<div class="t spc z{z}{sh}" style="{pos}">{tag}<div class="sicw">{ic}</div>'
                f'<b class="st">{esc(t["title"])}</b><span class="ssub">{esc(t["sub"])}</span>'
                f'<span class="ua">{esc(t["ua"])}</span></div>')
    if k == "letter":
        body = (f'<div class="pp lt"><b class="L">{t["L"]}</b>{pic(t["img"], "lpic")}</div>')
    elif k == "count":
        body = (f'<div class="pp">{grid_icons(t["img"], t["n"])}<b class="num">{t["n"]}</b></div>')
    else:
        snd = f'<span class="snd">{t["snd"]}</span>' if t.get("snd") else ""
        body = f'<div class="pp">{pic(t["img"])}{snd}</div>'
    lab = esc(t["label"])
    if z == 4 and k != "letter":  # food: I like / I don't like
        lab = f'<i class="lk im-like"></i>{lab}<i class="lk im-dislike"></i>'
    return f'<div class="t z{z}{sh}" style="{pos}">{tag}{body}<span class="lb">{lab}</span></div>'


def overlay_svg():
    s = [f'<svg class="ov" viewBox="0 0 {BW} {BH}" width="{BW}mm" height="{BH}mm">']
    # direction chevrons
    for i in range(1, 84):
        c1, r1, rb1, x1, y1 = cell(i)
        c2, r2, rb2, x2, y2 = cell(i + 1)
        if r1 == r2:
            cx, cy = (max(c1, c2)) * CW, y1 + CH / 2
            dirx = 1 if c2 > c1 else -1
            zc = ZONES.get(T[i]["z"] or T[i + 1]["z"] or 1)["d"]
            pts = f"{cx - 1.2 * dirx:.2f},{cy - 1.6:.2f} {cx + 1.4 * dirx:.2f},{cy:.2f} {cx - 1.2 * dirx:.2f},{cy + 1.6:.2f}"
            s.append(f'<circle cx="{cx}" cy="{cy}" r="2.9" fill="#fff" stroke="{zc}" stroke-width=".5"/>'
                     f'<polygon points="{pts}" fill="{zc}"/>')
        else:
            cx, cy = x1 + CW / 2, y1  # gap above row
            zc = ZONES.get(T[i]["z"] or T[i + 1]["z"] or 1)["d"]
            s.append(f'<rect x="{cx - 9}" y="{cy - 3.4}" width="18" height="6.8" rx="3.4" fill="#fff" stroke="{zc}" stroke-width=".5"/>'
                     f'<polygon points="{cx - 2:.2f},{cy + 1.3:.2f} {cx:.2f},{cy - 1.6:.2f} {cx + 2:.2f},{cy + 1.3:.2f}" fill="{zc}"/>'
                     f'<polygon points="{cx - 7:.2f},{cy + 1.3:.2f} {cx - 5:.2f},{cy - 1.6:.2f} {cx - 3:.2f},{cy + 1.3:.2f}" fill="{zc}"/>'
                     f'<polygon points="{cx + 3:.2f},{cy + 1.3:.2f} {cx + 5:.2f},{cy - 1.6:.2f} {cx + 7:.2f},{cy + 1.3:.2f}" fill="{zc}"/>')
    rainbow = ["#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#8E44AD"]
    for a, b in LADDERS:
        c, ra, _, xa, ya = cell(a)
        _, rb_, _, xb, yb = cell(b)
        x0 = xa + INS
        y_bot, y_top = ya + CH / 2 + 13, yb + CH / 2 - 13
        l, rr = x0 + 1.6, x0 + 8.4
        s.append(f'<line x1="{l}" y1="{y_bot + 1}" x2="{l}" y2="{y_top - 1}" stroke="#7A4A1E" stroke-width="2.2" stroke-linecap="round"/>'
                 f'<line x1="{rr}" y1="{y_bot + 1}" x2="{rr}" y2="{y_top - 1}" stroke="#7A4A1E" stroke-width="2.2" stroke-linecap="round"/>')
        yy, n = y_bot - 3, 0
        while yy > y_top + 1:
            s.append(f'<line x1="{l}" y1="{yy:.2f}" x2="{rr}" y2="{yy:.2f}" stroke="{rainbow[n % 6]}" stroke-width="1.7"/>')
            yy -= 6
            n += 1
        s.append(f'<line x1="{l}" y1="{y_bot + 1}" x2="{l}" y2="{y_top - 1}" stroke="#B9773A" stroke-width="1" stroke-linecap="round"/>'
                 f'<line x1="{rr}" y1="{y_bot + 1}" x2="{rr}" y2="{y_top - 1}" stroke="#B9773A" stroke-width="1" stroke-linecap="round"/>')
        bx = x0 + 5
        s.append(f'<circle cx="{bx}" cy="{y_bot + 4.6}" r="3.6" fill="#2E9B4E" stroke="#fff" stroke-width=".8"/>'
                 f'<polygon points="{bx - 2:.2f},{y_bot + 5.8:.2f} {bx:.2f},{y_bot + 2.6:.2f} {bx + 2:.2f},{y_bot + 5.8:.2f}" fill="#fff"/>')
        s.append(f'<circle cx="{bx}" cy="{y_top - 4.4}" r="3.3" fill="#FDD835" stroke="#2E9B4E" stroke-width=".8"/>')
    for a, b in SLIDES:
        c, ra, _, xa, ya = cell(a)
        _, rb_, _, xb, yb = cell(b)
        x0 = xa + INS
        y_top, y_bot = ya + CH / 2 - 13, yb + CH / 2 + 13
        cx = x0 + 5.5
        L = y_bot - y_top
        d = (f"M{cx} {y_top} C{cx + 6} {y_top + L * .17:.2f} {cx + 6} {y_top + L * .33:.2f} {cx} {y_top + L * .5:.2f} "
             f"S{cx - 6} {y_top + L * .83:.2f} {cx} {y_bot}")
        s.append(f'<path d="{d}" stroke="#C62828" stroke-width="7.4" fill="none" stroke-linecap="round"/>'
                 f'<path d="{d}" stroke="#FDD835" stroke-width="5" fill="none" stroke-linecap="round"/>'
                 f'<path d="{d}" stroke="#FB8C00" stroke-width="1" fill="none" stroke-dasharray="2 2.2"/>')
        s.append(f'<circle cx="{cx}" cy="{y_top - 4.4}" r="3.6" fill="#D32F2F" stroke="#fff" stroke-width=".8"/>'
                 f'<polygon points="{cx - 2:.2f},{y_top - 5.6:.2f} {cx:.2f},{y_top - 2.4:.2f} {cx + 2:.2f},{y_top - 5.6:.2f}" fill="#fff"/>')
        s.append(f'<ellipse cx="{cx}" cy="{y_bot + 3.6}" rx="4.4" ry="1.8" fill="#8FC3EC"/>')
    s.append("</svg>")
    return "".join(s)


ABC = [("Aa", "apple"), ("Bb", "boat"), ("Cc", "crab"), ("Dd", "doll"), ("Ee", "egg"), ("Ff", "farmer"),
       ("Gg", "girl"), ("Hh", "hat"), ("Ii", "insect"), ("Jj", "juice"), ("Kk", "kite"), ("Ll", "leaf"),
       ("Mm", "monster"), ("Nn", "net"), ("Oo", "octopus")]
NUMW = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
        "thirteen", "fourteen"]
ZFRAME = {1: ("It's a pencil.", "Where's my…? – Here it is!"),
          2: ("It's red.", "What colour is it?"),
          3: ("It's a cow. Moo!", "What is it?"),
          4: ("I like… / I don't like…", "Do you like…? – Yes, I do."),
          5: ("I can… / I can't…", "Can you…? – Yes, I can.")}
ZICON = {1: "bag", 2: "art", 3: "cow", 4: "carrot", 5: "jump"}


def banner():
    zl = "".join(
        f'<div class="zl"><b class="zc" style="background:{ZONES[z]["m"]}">{pic(ZICON[z], "zci")}{z} · {ZONES[z]["name"]}</b>'
        f'<span>{esc(ZFRAME[z][0])}<br><em>{esc(ZFRAME[z][1])}</em></span></div>' for z in range(1, 6))
    left = (f'<div class="bl">{pic("kitty", "bkit")}<div class="btxt">'
            f'<div class="brand">{FLAG}Lingo English School</div>'
            f'<h1>Lingo\'s Big Adventure</h1><div class="bsub">Beehive Starter · Units 1–5 · Let\'s play &amp; review!</div>'
            f'<div class="bubbles"><span class="bub">Is it my turn?</span><span class="bub y">Yes, it is!</span>'
            f'<span class="bub">Roll the dice!</span><span class="bub y">One, two, three…</span></div>'
            f'<div class="legend"><span><svg viewBox="0 0 10 10"><circle cx="5" cy="5" r="4.6" fill="#2E9B4E"/>'
            f'<polygon points="2.8,6.2 5,2.8 7.2,6.2" fill="#fff"/></svg>Climb up!</span>'
            f'<span><svg viewBox="0 0 10 10"><circle cx="5" cy="5" r="4.6" fill="#D32F2F"/>'
            f'<polygon points="2.8,3.8 5,7.2 7.2,3.8" fill="#fff"/></svg>Slide down!</span>'
            f'<span>{pic("question", "lgi")}Take a card</span><span>{pic("star", "lgi")}Well done = star</span></div>'
            f'</div><div class="zones">{zl}</div></div>')
    abc = "".join(f'<div class="ac"><b>{L}</b>{pic(w, "acp")}<small>{w}</small></div>' for L, w in ABC)
    nums = "".join(f'<div class="nc"><b>{n + 1}</b><small>{NUMW[n]}</small></div>' for n in range(14))
    right = (f'<div class="br"><div class="strip abc"><span class="sl">ABC</span>{abc}</div>'
             f'<div class="strip nums"><span class="sl">1–14</span>{nums}</div></div>')
    return left + right


BOARD = (f'<div class="board">{banner()}' + "".join(tile_html(i) for i in range(1, 85)) + overlay_svg() + "</div>")

QUARTERS = [(0, 0, "1", "лівий верхній"), (285, 0, "2", "правий верхній"),
            (0, 198, "3", "лівий нижній"), (285, 198, "4", "правий нижній")]


BLEED = 3.0  # на внутрішніх краях малюнок заходить на 3 мм за лінію різу — без білих щілин після склеювання


def board_page(qx, qy, n, where):
    bx, by = (BLEED if qx else 0), (BLEED if qy else 0)
    win = (f"left:{6 - bx}mm;top:{6 - by}mm;width:{285 + BLEED}mm;height:{198 + BLEED}mm")
    # dashed cut lines on the inner (glued) edges
    cuts = []
    if qx == 0:
        cuts.append('<div class="cut v" style="left:291mm"></div><span class="sc" style="left:294.1mm;top:96mm">✂</span>')
    else:
        cuts.append('<div class="cut v" style="left:6mm"></div><span class="sc" style="left:0.1mm;top:96mm">✂</span>')
    if qy == 0:
        cuts.append('<div class="cut h" style="top:204mm"></div><span class="sc" style="left:140mm;top:206.9mm">✂</span>')
    else:
        cuts.append('<div class="cut h" style="top:6mm"></div><span class="sc" style="left:140mm;top:-.2mm">✂</span>')
    mini = "".join(f'<i class="{"on" if q[2] == n else ""}"></i>' for q in QUARTERS)
    # caption in the OUTER margin
    cap_top = "0.9mm" if qy == 0 else "205.1mm"
    cap_left = "8mm" if qx == 0 else "150mm"
    cap = (f'<div class="pcap" style="top:{cap_top};left:{cap_left}"><span class="mini">{mini}</span>'
           f'Аркуш {n} з 4 · {where} кут · друк 100 % · ✂ відріжте біле поле лише по внутрішніх краях і склейте 2 × 2</div>')
    return (f'<section class="pg-l"><div class="win" style="{win}"><div class="bmove" style="left:{bx - qx}mm;top:{by - qy}mm">{BOARD}</div></div>'
            f'{"".join(cuts)}{cap}</section>')


# ---------------------------------------------------------------- cards
MYSTERY = [
    ("nums", "Count to 14!", "One, two, three…", "порахуйте разом до 14", "+1 ⭐"),
    ("abc", "Say the ABC: A to O!", "A, B, C…", "абетка від A до O", "+1 ⭐"),
    ("c_red", "Show me something red!", "It's red!", "покажи щось червоне", "+1 ⭐"),
    ("c_green", "Touch something green!", "It's green!", "доторкнись до зеленого", "+1 ⭐"),
    ("duck", "Quack like a duck!", "Quack, quack!", "покажи качку", "+1 ⭐"),
    ("pencil", "Show me your pencil!", "Here it is!", "покажи олівець", "+1 ⭐"),
    ("ruler", "Where's my ruler?", "Here it is! Thanks!", "знайди лінійку в класі", "+1 ⭐"),
    ("bag", "What colour is your bag?", "It's…", "якого кольору твій рюкзак?", "+1 ⭐"),
    ("yum", "Say 2 foods you like!", "I like…", "2 страви, які любиш", "+1 ⭐"),
    ("muscle", "Show 2 things you can do!", "I can…", "покажи 2 дії", "+1 ⭐"),
    ("mic", "Sing a song!", "La-la-la!", "пісенька з уроку", "+1 ⭐"),
    ("jump", "Everybody: jump 5 times!", "One, two… five!", "усі стрибають і рахують", "+1 ⭐"),
    ("ffwd", "Go forward 2!", "One, two!", "вперед на 2", ""),
    ("rew", "Go back 1!", "Oh no!", "назад на 1", ""),
    ("dice", "Roll again!", "Your turn again!", "кидай ще раз", ""),
    ("star", "Take 2 stars!", "Well done!", "візьми 2 зірочки", "+2 ⭐"),
]
SIMON = [
    ("stand", "Stand up!", "встаньте"), ("chair", "Sit down!", "сядьте"),
    ("clap", "Clap your hands!", "плесніть у долоні"), ("turn", "Turn around!", "покрутіться"),
    ("jump", "Jump!", "стрибніть"), ("nose", "Touch your nose!", "торкніться носика"),
    ("headtouch", "Touch your head!", "торкніться голови"), ("handsup", "Hands up!", "руки вгору"),
    ("shh", "Be quiet, please.", "тихо"), ("eyes", "Look!", "подивіться"),
    ("ear", "Listen!", "послухайте"), ("point", "Point to the board!", "покажіть на дошку"),
    ("openbook", "Open your book!", "відкрийте книжку"), ("book", "Close your book!", "закрийте книжку"),
    ("wave", "Say hello!", "помахайте: Hello!"), ("music", "Let's sing!", "заспіваймо"),
]


def page_head(title, sub):
    return (f'<header class="ph"><div class="brand">{FLAG}Lingo English School</div>'
            f'<h2>{title}</h2><span class="phs">{sub}</span></header>')


def cards_page(kind):
    if kind == "mystery":
        cards = "".join(
            f'<div class="card cm"><div class="ch">{pic("question", "chi")}Mystery card</div>{pic(ic, "cpic")}'
            f'<b class="ct">{esc(t)}</b><span class="cs">{esc(s)}</span>'
            f'<span class="cr">{r}</span><span class="cu">{esc(u)}</span></div>' for ic, t, s, u, r in MYSTERY)
        head = page_head("Mystery cards", "Виріжте 16 карток. Клітинка ❓ → гравець тягне картку, вчитель читає англійською. "
                         "За виконане завдання — зірочка ⭐ (якщо вказано).")
    else:
        cards = "".join(
            f'<div class="card cs2"><div class="ch">{pic("mega", "chi")}Simon says…</div>{pic(ic, "cpic")}'
            f'<b class="ct">{esc(t)}</b><span class="cu">{esc(u)}</span></div>' for ic, t, u in SIMON)
        head = page_head("Simon says cards", "Виріжте 16 карток. Клітинка 📣 → гравець тягне картку і каже: "
                         "«Simon says: Stand up!» — усі виконують. Хто виконав без «Simon says», нічого не втрачає — "
                         "просто сміємося і граємо далі 🙂")
    return f'<section class="pg-p">{head}<div class="cards">{cards}</div>{foot()}</section>'


def foot():
    return ('<footer class="pf">Lingo English School · Lingo\'s Big Adventure · Beehive Starter Units 1–5 · '
            'Images: Twemoji (CC BY 4.0), Microsoft Fluent Emoji (MIT), Lingo drawings</footer>')


def dice_net():
    S = 20.0
    faces = {  # (col,row) in a 3×4 grid
        (1, 0): (1, "#E53935"), (0, 1): (3, "#FDD835"), (1, 1): (2, "#FB8C00"), (2, 1): (4, "#43A047"),
        (1, 2): (6, "#8E44AD"), (1, 3): (5, "#1E88E5")}
    pip = {1: [(.5, .5)], 2: [(.27, .27), (.73, .73)], 3: [(.25, .25), (.5, .5), (.75, .75)],
           4: [(.27, .27), (.73, .27), (.27, .73), (.73, .73)],
           5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)],
           6: [(.28, .22), (.72, .22), (.28, .5), (.72, .5), (.28, .78), (.72, .78)]}
    ox, oy = 7.0, 3.0
    s = [f'<svg class="dice" viewBox="0 0 74 86" width="74mm" height="86mm">']

    def tab(x1, y1, x2, y2, out):  # trapezoid glue tab on edge (x1,y1)-(x2,y2), out=(dx,dy)
        dx, dy = out
        t, k = 5.0, 0.22
        ex, ey = x2 - x1, y2 - y1
        p = [(x1, y1), (x1 + ex * k + dx * t, y1 + ey * k + dy * t), (x2 - ex * k + dx * t, y2 - ey * k + dy * t), (x2, y2)]
        s.append('<polygon points="' + " ".join(f"{a:.2f},{b:.2f}" for a, b in p) +
                 '" fill="#F1ECF9" stroke="#9A8BB8" stroke-width=".35" stroke-dasharray="1.2 .8"/>')

    X = lambda c: ox + c * S
    Y = lambda r: oy + r * S
    tab(X(1), Y(0), X(1), Y(1), (-1, 0))          # top face left
    tab(X(2), Y(0), X(2), Y(1), (1, 0))           # top face right
    tab(X(1), Y(0), X(2), Y(0), (0, -1))          # top face top
    tab(X(1), Y(2), X(1), Y(3), (-1, 0))          # face 6 left
    tab(X(2), Y(2), X(2), Y(3), (1, 0))           # face 6 right
    tab(X(1), Y(3), X(1), Y(4), (-1, 0))          # face 5 left
    tab(X(2), Y(3), X(2), Y(4), (1, 0))           # face 5 right
    for (c, r), (n, col) in faces.items():
        dot = "#152547" if col in ("#FDD835",) else "#fff"
        s.append(f'<rect x="{X(c)}" y="{Y(r)}" width="{S}" height="{S}" fill="{col}" stroke="#152547" stroke-width=".35"/>')
        for px, py in pip[n]:
            s.append(f'<circle cx="{X(c) + px * S:.2f}" cy="{Y(r) + py * S:.2f}" r="2" fill="{dot}"/>')
    s.append("</svg>")
    return "".join(s)


def pieces_page():
    pawns = "".join(
        f'<div class="pawn"><div class="tab">glue</div><div class="pb">{pic("pawn_" + n, "pimg")}</div>'
        f'<div class="pf2">{pic("pawn_" + n, "pimg")}<b>{n}</b></div><div class="tab">glue</div></div>'
        for n, *_ in PAWNS)
    stars = "".join(f'<i class="cst im-cutstar"></i>' for _ in range(40))
    head = page_head("Cats, dice &amp; stars",
                     "Фішки: виріжте, зігніть по лініях (картинки назовні), склейте «клей»-смужки — котик стоїть. "
                     "Гравець каже: «I'm the red cat!» Кубик: виріжте по контуру, зігніть, склейте сірі клапани. "
                     "Зірочки — нагорода за правильну відповідь.")
    return (f'<section class="pg-p">{head}<div class="pcs"><div class="pawns">{pawns}</div>'
            f'<div class="dwrap">{dice_net()}<span class="dcap">Colour dice: «It\'s three! It\'s yellow!»</span></div></div>'
            f'<div class="stars">{stars}</div>{foot()}</section>')


def guide_page():
    phrases = [
        ("Let's play!", "Граймо!"), ("Whose turn is it?", "Чий хід?"),
        ("Is it my turn? – Yes, it is!", "Мій хід? – Так!"), ("Roll the dice!", "Кидай кубик!"),
        ("Let's count! One, two, three…", "Рахуймо!"), ("Go forward / Go back.", "Вперед / Назад."),
        ("Climb up! / Slide down!", "Вгору драбиною! / З гірки вниз!"), ("Take a card.", "Візьми картку."),
        ("What is it? / What colour is it?", "Що це? / Якого кольору?"),
        ("How do you say «кіт» in English?", "Як сказати … англійською?"),
        ("Let's say it together!", "Скажімо разом!"), ("Let's listen! / Let's read! / Let's sing!", "Слухаймо / Читаймо / Співаймо"),
        ("Look! / Listen!", "Подивись / Послухай"), ("Stand up! / Sit down! / Hands up!", "Встаньте / Сядьте / Руки вгору"),
        ("Be quiet, please.", "Тихіше, будь ласка."), ("Well done! / Good job! / Super!", "Молодець! / Супер!"),
        ("Try again!", "Спробуй ще!"), ("Take a star!", "Візьми зірочку!"),
        ("You win! / Let's tidy up!", "Ти переміг! / Приберімо!"),
    ]
    ph = "".join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>' for a, b in phrases)
    zones = [
        (1, "bag, book, notebook, ruler, crayon, pen, pencil, desk, chair, bookshelf, board · Aa Bb Cc · 1–3",
         "It's a bag. · спец: Where's my…? – Here it is! – Thanks!"),
        (2, "red, orange, yellow, green, blue, purple, black, white, brown, pink · Dd Ee Ff · 4–6",
         "It's red. · спец: What's your favourite colour? – It's blue!"),
        (3, "cow, goat, sheep, duck, chicken, horse, dog, cat, bird, rabbit · Gg Hh Ii · 7–9",
         "It's a cow. + звук тварини · спец: Hand me a…, please. – Here you are. – Thanks!"),
        (4, "carrots, potatoes, beans, meat, rice, cake, biscuits, water, milk, yogurt · Jj Kk Ll · 10–12",
         "👍 I like rice. / 👎 I don't like milk. · спец: Do you like…? – Yes, I do. / No, I don't."),
        (5, "run, walk, climb, jump, kick, throw, dance, sing, play the piano, play the drums · Mm Nn Oo · 13–14",
         "I can run! (і показати) · спец: Can you…? – Yes, I can. / No, I can't."),
    ]
    zt = "".join(f'<tr><td><b class="zc" style="background:{ZONES[z]["m"]}">{z} · {ZONES[z]["name"]}</b></td>'
                 f'<td>{esc(w)}</td><td>{esc(f)}</td></tr>' for z, w, f in zones)
    return f"""<section class="pg-p guide">{page_head("Інструкція для вчителя", "Lingo's Big Adventure · Beehive Starter Units 1–5 · 1 клас · 2–6 гравців або 2–4 команди · 25–40 хв")}
<div class="gcols">
<div>
<h3>1 · Друк і склеювання</h3>
<ul><li>Сторінки 1–4 — поле: кольоровий друк, A4 альбомна, <b>масштаб 100 % («Фактичний розмір»)</b>, без «Підігнати під сторінку».</li>
<li>На кожному аркуші ✂ відріжте біле поле <b>лише по внутрішніх краях</b> (де є пунктир). Зовнішні поля залишаються білою рамкою.</li>
<li>Викладіть: <b>1 | 2</b> зверху, <b>3 | 4</b> знизу (маленька схема в куті аркуша). Склейте скотчем зі зворотного боку, заламінуйте або наклейте на картон. Готове поле ≈ 57 × 40 см.</li>
<li>Стор. 5–6 — картки (можна на щільному папері), стор. 7 — фішки, кубик, зірочки.</li></ul>
<h3>2 · Правила</h3>
<ol><li>Кожен обирає котика: <i>«I'm the red cat!»</i> Усі ставлять фішки на START.</li>
<li>Перед ходом гравець питає: <i>«Is it my turn?»</i> — група: <i>«Yes, it is!»</i></li>
<li><i>«Roll the dice!»</i> Гравець рахує крапки і кроки вголос англійською: <i>«One, two, three!»</i></li>
<li>На клітинці каже фразу своєї зони (таблиця нижче). Правильно → бере ⭐. Помилка → <i>«Let's say it together!»</i> — усі повторюють, гравець пробує ще раз і теж отримує ⭐.</li>
<li><b>Драбина</b> (зелений ▲ унизу): <i>«Climb up!»</i> — підіймайся. <b>Гірка</b> (червоний ▼ угорі): <i>«Slide down!»</i> — з'їжджай. На новій клітинці теж назви картинку.</li>
<li>Букви: звук + слово (<i>«A — apple»</i>). Клітинки з числом: порахувати картинки (<i>«One… ten carrots!»</i>).</li>
<li>❓ Mystery — вчитель читає картку. 📣 Simon says — гравець каже команду з картки, усі виконують. 🧊 Freeze — усі завмирають, вчитель рахує до 10; хто втримався — ⭐.</li>
<li>FINISH: точне число не потрібне. Перший на фініші отримує +3 ⭐, гра триває, поки всі не фінішують (або до таймера). Наприкінці рахуємо зірочки англійською — перемагає найбільше ⭐.</li></ol>
<h3>3 · Варіанти</h3>
<ul><li><b>Команди</b>: 2–4 команди, одна фішка на команду, відповідає по черзі кожен.</li>
<li><b>Коротка гра (15 хв)</b>: кожен хід — кидок двох кубиків, або старт з клітинки «UNIT 3».</li>
<li><b>Hand me / Where's my…</b> — використовуйте справжні речі з парт і картки Quizlet/флешкартки.</li>
<li><b>Сильніші діти</b>: повне речення + питання другу (<i>«What colour is it?»</i>, <i>«Can you jump?»</i>).</li></ul>
</div>
<div>
<h3>4 · Зони поля і фрази</h3>
<table class="zt">{zt}</table>
<h3>5 · Фрази вчителя (80 % English)</h3>
<table class="pt">{ph}</table>
</div></div>
<p class="lic">Картинки: Twemoji © Twitter/X (CC BY 4.0), Microsoft Fluent Emoji (MIT), власні малюнки Lingo. Котик-маскот — Lingo English School.</p>
{foot()}</section>"""


CSS = FONTS + IMG_CSS + """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Nunito,sans-serif;color:#152547;-webkit-print-color-adjust:exact;print-color-adjust:exact}
i{display:block;background-size:contain;background-repeat:no-repeat;background-position:center;font-style:normal}
.pg-l{width:297mm;height:210mm;position:relative;overflow:hidden;break-after:page}
.pg-p{width:210mm;height:297mm;position:relative;overflow:hidden;break-after:page;padding:9mm 8mm 8mm}
section:last-child{break-after:auto}
.win{position:absolute;left:6mm;top:6mm;width:285mm;height:198mm;overflow:hidden;contain:strict} /* contain: інакше Chromium зменшує сторінку */
.bmove{position:absolute;width:570mm;height:396mm}
.board{position:absolute;left:0;top:0;width:570mm;height:396mm;background:#F5F0FC;
  background-image:radial-gradient(#DDD0F4 .45mm,transparent .5mm);background-size:6mm 6mm}
.cut{position:absolute;border:0 dashed #4A4A58}
.cut.v{top:0;height:210mm;border-left-width:.3mm;margin-left:-.15mm}
.cut.h{left:0;width:297mm;border-top-width:.3mm;margin-top:-.15mm}
.sc{position:absolute;font-size:9pt;color:#6B6B7B;line-height:1}
.pcap{position:absolute;font-size:6.6pt;font-weight:700;color:#6B6B7B;display:flex;align-items:center;gap:2mm;white-space:nowrap}
.mini{display:grid;grid-template-columns:2.4mm 2.4mm;gap:.4mm}
.mini i{width:2.4mm;height:1.7mm;background:#DDD3EE;border-radius:.3mm}
.mini i.on{background:#7C5AA1}
/* tiles */
.t{position:absolute;width:42.5mm;height:44.5mm;border-radius:4mm;border:.8mm solid var(--m);background:var(--l);
  display:flex;flex-direction:column;align-items:center;padding:1.6mm 1.6mm 1.3mm}
.t.sh{padding-left:11mm}
.z1{--m:#3D86D9;--l:#E4EFFC;--d:#1C5AA3}.z2{--m:#E35D8F;--l:#FCE7EF;--d:#AD3265}.z3{--m:#47A03C;--l:#E6F4E1;--d:#2B6E24}
.z4{--m:#F08A2C;--l:#FDEBDA;--d:#A85410}.z5{--m:#7C5AA1;--l:#EEE6FB;--d:#523577}
.pp{position:relative;width:100%;height:31mm;background:#fff;border-radius:3mm;display:flex;align-items:center;justify-content:center;flex:none}
.pic{width:88%;height:26mm}
.lb{margin-top:auto;font-weight:900;font-size:8.6pt;line-height:1.05;color:var(--d);text-align:center;display:flex;align-items:center;gap:.8mm;min-height:8mm;justify-content:center}
.lk{width:4.2mm;height:4.2mm;flex:none}
.snd{position:absolute;right:.8mm;top:.8mm;background:var(--l);color:var(--d);font-weight:900;font-size:6.4pt;border-radius:2mm;padding:.3mm 1.2mm}
.lt{justify-content:space-between;padding:0 1.5mm 0 2mm}
.lt .L{font-weight:900;font-size:25pt;color:var(--d);letter-spacing:-.3mm}
.lpic{width:15mm;height:17mm}
.t.sh .lt .L{font-size:21pt}.t.sh .lpic{width:12mm}
.grid{display:grid;gap:.6mm;justify-content:center;align-content:center}
.gi{width:100%;height:100%}
.num{position:absolute;left:-1mm;top:-1.4mm;background:var(--m);color:#fff;font-weight:900;font-size:11pt;min-width:7.4mm;height:7.4mm;
  border-radius:3.7mm;display:flex;align-items:center;justify-content:center;border:.5mm solid #fff;padding:0 .8mm}
.ztag{position:absolute;top:-2.6mm;left:50%;transform:translateX(-50%);background:var(--d);color:#fff;font-weight:900;font-size:6pt;
  letter-spacing:.2mm;border-radius:1.6mm;padding:.5mm 2mm;white-space:nowrap;border:.35mm solid #fff}
.spc{background:var(--m);color:#fff;justify-content:flex-start;text-align:center}
.sicw{position:relative;width:17mm;height:17mm;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;flex:none;margin-top:.6mm}
.sic{width:12mm;height:12mm}
.sic2{position:absolute;right:-2.2mm;bottom:-1.4mm;width:7.4mm;height:7.4mm}
.st{font-weight:900;font-size:8.6pt;line-height:1.04;margin-top:1.3mm}
.ssub{font-weight:800;font-size:6.6pt;line-height:1.1;margin-top:.6mm;opacity:.95}
.ua{margin-top:auto;font-weight:700;font-size:5.4pt;line-height:1.1;opacity:.92;background:rgba(0,0,0,.14);border-radius:1.4mm;padding:.3mm 1.2mm}
.start{--m:#C99A1C;background:#FBE39A;justify-content:center;gap:.6mm}
.finish{--m:#152547;background:#152547;color:#fff;justify-content:center;gap:.4mm;
  background-image:radial-gradient(#EDC35F .5mm,transparent .6mm);background-size:5mm 5mm}
.big{font-weight:900;font-size:15pt;letter-spacing:.3mm;line-height:1}
.start .big{color:#152547}.finish .big{color:#EDC35F}
.kit{width:22mm;height:22mm}.tro{width:21mm;height:21mm}
.ss{font-weight:900;font-size:7.6pt;line-height:1.05;text-align:center}
.start .ss{color:#7A5A06}
.ov{position:absolute;left:0;top:0;pointer-events:none}
/* banner */
.bl{position:absolute;left:3mm;top:3mm;width:279mm;height:43.5mm;background:#fff;border-radius:5mm;border:.7mm solid #CDBDF0;
  display:flex;align-items:center;padding:1.5mm 3mm 1.5mm 2mm;gap:2.5mm}
.bkit{width:35mm;height:41mm;flex:none}
.btxt{flex:1;display:flex;flex-direction:column;gap:1.5mm;min-width:0}
.brand{display:flex;align-items:center;gap:1.6mm;font-family:Playfair;font-weight:800;font-size:9pt;color:#152547}
.flag{width:6.8mm;height:5mm;border-radius:.8mm;flex:none}
h1{font-weight:900;font-size:27pt;line-height:1;color:#7C5AA1;letter-spacing:-.2mm}
.bsub{font-weight:800;font-size:9.6pt;color:#4C4466}
.bubbles{display:flex;gap:1.3mm;flex-wrap:wrap}
.bub{background:#EEE6FB;border-radius:2.6mm;padding:.6mm 2.2mm;font-weight:900;font-size:8.4pt;color:#523577}
.bub.y{background:#FBE39A;color:#6B4E00}
.legend{display:flex;gap:3.2mm;font-weight:800;font-size:8pt;color:#4C4466;align-items:center}
.legend span{display:flex;align-items:center;gap:.8mm}
.legend svg,.lgi{width:4.8mm;height:4.8mm}
.zones{width:112mm;flex:none;display:flex;flex-direction:column;gap:.9mm}
.zl{display:flex;align-items:center;gap:2mm;font-size:7.6pt;font-weight:800;line-height:1.08;color:#152547}
.zl em{font-style:normal;font-weight:700;color:#5B5673}
.zc{display:flex;align-items:center;gap:1mm;color:#fff;font-weight:900;font-size:7.8pt;border-radius:1.6mm;padding:.4mm 1.6mm .4mm .8mm;width:28mm;flex:none}
.zci{width:5.4mm;height:5.4mm;background-color:#fff;border-radius:1.2mm}
.br{position:absolute;left:285mm;top:0;width:285mm;height:49.5mm;padding:3mm 3mm 2.5mm 3mm;display:flex;flex-direction:column;gap:1.5mm}
.strip{flex:1;display:flex;gap:1mm;background:#fff;border-radius:4mm;border:.7mm solid #CDBDF0;padding:1mm 1.2mm;align-items:stretch}
.sl{writing-mode:vertical-rl;transform:rotate(180deg);font-weight:900;font-size:7pt;color:#7C5AA1;text-align:center}
.ac,.nc{flex:1;border-radius:2.2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
.ac{background:#F5F0FC;flex-direction:row;gap:.6mm;position:relative}
.ac b{font-weight:900;font-size:10.5pt;color:#523577}
.acp{width:7.6mm;height:7.6mm}
.ac small{position:absolute;bottom:.4mm;left:0;right:0;text-align:center;font-size:4.6pt;font-weight:800;color:#6B6383}
.ac{padding-bottom:1.6mm}
.nc{background:#FFF6D9}
.nc b{font-weight:900;font-size:14pt;color:#152547}
.nc small{font-size:5.4pt;font-weight:800;color:#6B5A26;margin-top:.4mm}
/* portrait pages */
.ph{display:grid;grid-template-columns:auto 1fr;gap:1mm 4mm;align-items:center;background:#EEE6FB;border-radius:4mm;padding:3mm 4mm;margin-bottom:4mm}
.ph h2{font-weight:900;font-size:17pt;color:#7C5AA1;line-height:1}
.phs{grid-column:1/3;font-size:8.2pt;font-weight:700;color:#3C3556;line-height:1.3}
.pf{position:absolute;left:8mm;right:8mm;bottom:4mm;font-size:6pt;color:#8A84A0;text-align:center}
.cards{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:62mm;border-top:.25mm dashed #8C8C99;border-left:.25mm dashed #8C8C99}
.card{border-right:.25mm dashed #8C8C99;border-bottom:.25mm dashed #8C8C99;padding:2mm;display:flex;flex-direction:column;align-items:center;text-align:center;position:relative}
.ch{width:100%;display:flex;align-items:center;justify-content:center;gap:1.2mm;color:#fff;font-weight:900;font-size:8pt;border-radius:2.4mm;padding:.8mm}
.cm .ch{background:#7C5AA1}.cs2 .ch{background:#1E88E5}
.cs2 .cpic{width:32mm;height:29mm;margin:4.5mm 0 3mm}.cs2 .ct{font-size:13pt}.cm .cpic{width:27mm;height:24mm}
.chi{width:4.4mm;height:4.4mm;background-color:#fff;border-radius:50%}
.cpic{width:25mm;height:22mm;margin:2.4mm 0 1.6mm}
.ct{font-weight:900;font-size:11pt;line-height:1.08}
.cs{font-weight:800;font-size:8pt;color:#7C5AA1;margin-top:.8mm}
.cr{position:absolute;right:2.4mm;bottom:5.6mm;font-weight:900;font-size:7.6pt;color:#B07D00}
.cu{margin-top:auto;font-size:6.2pt;font-weight:700;color:#8A84A0}
.pcs{display:flex;gap:6mm;align-items:flex-start}
.pawns{display:grid;grid-template-columns:repeat(4,27mm);gap:5mm 4mm}
.pawn{border:.25mm dashed #8C8C99;display:flex;flex-direction:column}
.tab{height:8mm;background:#F1ECF9;font-size:5.4pt;color:#9A8BB8;font-weight:800;display:flex;align-items:center;justify-content:center;letter-spacing:.4mm}
.pb,.pf2{height:30mm;border-top:.25mm dashed #8C8C99;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff}
.pb{transform:rotate(180deg);border-top:0;border-bottom:.25mm dashed #8C8C99}
.pf2{border-bottom:.25mm dashed #8C8C99}
.pimg{width:22mm;height:23mm}
.pf2 b{font-weight:900;font-size:8pt;line-height:1;margin-top:.4mm}
.pb .pimg{height:26mm}
.dwrap{display:flex;flex-direction:column;align-items:center;gap:2mm}
.dcap{font-size:7.4pt;font-weight:800;color:#523577;text-align:center;width:60mm}
.stars{display:grid;grid-template-columns:repeat(10,1fr);gap:1.6mm 0;margin-top:5mm;justify-items:center}
.cst{width:17mm;height:17mm}
.guide .phs{font-size:8.4pt}
.gcols{display:grid;grid-template-columns:1fr 1fr;gap:5mm}
.guide h3{font-weight:900;font-size:10pt;color:#7C5AA1;margin:2.4mm 0 1.2mm}
.guide ul,.guide ol{padding-left:4.4mm;font-size:7.9pt;line-height:1.32}
.guide li{margin-bottom:.9mm}
.guide i{display:inline;font-style:italic;color:#523577;font-weight:700}
table{border-collapse:collapse;width:100%;font-size:7.4pt;line-height:1.22}
td{border-bottom:.2mm solid #E3DAF3;padding:.9mm 1mm;vertical-align:top}
.zt .zc{width:auto;padding:.4mm 1.6mm;font-size:6.8pt;white-space:nowrap}
.pt td:first-child{font-weight:800;color:#152547;width:56%}
.pt td:last-child{color:#5B5673}
.lic{font-size:6.4pt;color:#8A84A0;margin-top:3mm}
"""

LAND = "".join(board_page(*q) for q in QUARTERS)
PORT = cards_page("mystery") + cards_page("simon") + pieces_page() + guide_page()


def doc(body, size):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>@page{{size:{size};margin:0}}{CSS}</style>'
            f'</head><body>{body}</body></html>')


tmp = Path(tempfile.mkdtemp())
parts = []
for name, body, size in (("board", LAND, "297mm 210mm"), ("extras", PORT, "210mm 297mm")):
    hp = tmp / f"{name}.html"
    hp.write_text(doc(body, size), encoding="utf-8")
    parts.append((hp, tmp / f"{name}.pdf"))
    if A.html:
        Path(A.html).with_name(Path(A.html).stem + f"_{name}.html").write_text(doc(body, size), encoding="utf-8")
out = Path(A.out).resolve()
steps = "".join(f"await p.goto('file://{h}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);"
                f"await p.pdf({{path:{json.dumps(str(o))},printBackground:true,preferCSSPageSize:true}});" for h, o in parts)
js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();{steps}await b.close();}})();"
(tmp / "render.js").write_text(js)
subprocess.check_call(["node", str(tmp / "render.js")])

from pypdf import PdfWriter  # noqa: E402

w = PdfWriter()
for _, o in parts:
    w.append(str(o))
w.add_metadata({"/Title": "Lingo's Big Adventure — Beehive Starter Units 1–5 board game", "/Author": "Lingo English School"})
with open(out, "wb") as f:
    w.write(f)
print("PDF:", out, f"{out.stat().st_size / 1e6:.1f} MB")
