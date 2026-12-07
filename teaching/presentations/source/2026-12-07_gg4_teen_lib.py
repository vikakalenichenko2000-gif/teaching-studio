"""shared primitives"""
import sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = sys.argv[1]
A = 'img/'
BG, PANEL, PANEL2, LINE = '0F1830', '1A2747', '24345C', '3A4B78'
TXT, MUTED, LIL, GOLD = 'F4F1FA', 'B7BCD6', 'C9B6F0', 'EDC35F'
GREEN, RED, OLIVE, INK = '8BD17C', 'FF7A7A', 'C4CBA7', '152547'
PF, NU = 'Playfair Display', 'Nunito'

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
I = Inches


def rgb(h): return RGBColor.from_string(h)


def rect(s, x, y, w, h, fill=None, line=None, lw=1.5, shape=MSO_SHAPE.RECTANGLE, adj=None):
    sh = s.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
    sh.shadow.inherit = False
    if adj is not None:
        sh.adjustments[0] = adj
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    else: sh.fill.background()
    if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
    else: sh.line.fill.background()
    return sh


def text(sh, t, font=NU, size=20, color=TXT, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, italic=False):
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, I(0.08))
    for i, ln in enumerate(t if isinstance(t, list) else t.split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        segs = ln if isinstance(ln, list) else [(ln, color)]
        for seg, col in segs:
            r = p.add_run(); r.text = seg
            r.font.name = font; r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic
            r.font.color.rgb = rgb(col)
    return sh


def label(s, x, y, w, h, t, **kw): return text(rect(s, x, y, w, h), t, **kw)


def link(sh, target):
    if target is not None: sh.click_action.target_slide = target


def card(s, x, y, w, h, fill=PANEL, line=LINE, t=None, target=None, lw=1.5, **kw):
    sh = rect(s, x, y, w, h, fill=fill, line=line, lw=lw, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.12)
    if t is not None: text(sh, t, **kw)
    link(sh, target); return sh


def pic(s, name, x, y, w=None, h=None, target=None):
    path = A + name + '.png'; iw, ih = Image.open(path).size
    if w and h:
        sc = min(w / iw, h / ih); pw, ph = iw * sc, ih * sc; px, py = x + (w - pw) / 2, y + (h - ph) / 2
    elif w: pw, ph, px, py = w, w * ih / iw, x, y
    else: ph, pw, px, py = h, h * iw / ih, x, y
    p = s.shapes.add_picture(path, I(px), I(py), I(pw), I(ph)); link(p, target); return p


def notes(s, t): s.notes_slide.notes_text_frame.text = t


def logo(s, x, y, big=False):
    f = 1.8 if big else 1
    label(s, x, y, 1.6 * f, 0.5 * f, 'lingo', font=PF, size=int(24 * f), color=TXT, align=PP_ALIGN.LEFT)
    label(s, x + 0.02, y + 0.42 * f, 2.2 * f, 0.25 * f, 'ENGLISH SCHOOL', size=int(8 * f), color=LIL, align=PP_ALIGN.LEFT)


def base(s, tag, title, sub=None, key=None):
    s.shapes.add_picture(A + 'bg.png', 0, 0, prs.slide_width, prs.slide_height)
    card(s, 0.5, 0.35, 0.3 + 0.14 * len(tag), 0.42, fill=LIL, line=None, t=tag, size=12, color=INK)
    label(s, 0.5, 0.85, 10.5, 0.8, title, font=PF, size=34, align=PP_ALIGN.LEFT)
    if sub: label(s, 0.5, 1.58, 10.8, 0.45, sub, size=16, bold=False, color=MUTED, align=PP_ALIGN.LEFT)
    logo(s, 11.35, 0.32)
    label(s, 0.5, 7.02, 9, 0.3, 'Lingo English School · Go Getter 4 · 3.2 Grammar · Present Perfect', size=9, bold=False, color=MUTED, align=PP_ALIGN.LEFT)


def btn(s, x, y, w, t, target, fill=GOLD, color=INK, size=18):
    return card(s, x, y, w, 0.62, fill=fill, line=None, t=t, target=target, size=size, color=color)


