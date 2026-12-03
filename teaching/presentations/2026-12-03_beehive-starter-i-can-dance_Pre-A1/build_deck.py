"""Beehive Starter U5 «I can dance!» — Google Slides game deck (.pptx for Drive conversion)."""
import sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = sys.argv[1] if len(sys.argv) > 1 else 'deck.pptx'
A = 'img/a/'
IMG = 'img/'
VIDEO = 'https://www.youtube.com/watch?v=n5VNFhfPcGw'

NAVY, WHITE, GOLD, LILAC, PURPLE = '152547', 'FFFFFF', 'EDC35F', 'E1D4F8', '7C5AA1'
PINK, BLUE, GREEN, ORANGE, RED = 'E86A92', '2F80ED', '3E9A36', 'F2994A', 'E25555'
PX, NU = 'Press Start 2P', 'Nunito'
TILE = [PINK, BLUE, GREEN, ORANGE, PURPLE]

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
I = Inches


def rgb(h):
    return RGBColor.from_string(h)


# ---------- primitives ----------
def rect(s, x, y, w, h, fill=None, line=None, lw=2.25, shape=MSO_SHAPE.RECTANGLE):
    sh = s.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
    sh.shadow.inherit = False
    if fill:
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
    else:
        sh.line.fill.background()
    return sh


def text(sh, t, font=NU, size=20, color=NAVY, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, wrap=True):
    tf = sh.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'):
        setattr(tf, m, I(0.04))
    lines = t.split('\n')
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln
        r.font.name = font; r.font.size = Pt(size); r.font.bold = bold
        r.font.color.rgb = rgb(color)
    return sh


def label(s, x, y, w, h, t, **kw):
    sh = rect(s, x, y, w, h)
    return text(sh, t, **kw)


def link(sh, target):
    if target is None:
        return
    if isinstance(target, str):
        sh.click_action.hyperlink.address = target
    else:
        sh.click_action.target_slide = target


def block(s, x, y, w, h, fill=WHITE, t=None, target=None, d=0.08, **kw):
    """Pixel-game block button: navy drop block + face with navy outline."""
    sh0 = rect(s, x + d, y + d, w, h, fill=NAVY)
    sh = rect(s, x, y, w, h, fill=fill, line=NAVY, lw=2.5)
    if t is not None:
        text(sh, t, **kw)
    link(sh0, target); link(sh, target)
    return sh


def pic(s, name, x, y, w=None, h=None, target=None, folder=A):
    """Fit picture inside box (x,y,w,h), centered, aspect kept."""
    path = folder + name + '.png'
    iw, ih = Image.open(path).size
    if w and h:
        sc = min(w / iw, h / ih)
        pw, ph = iw * sc, ih * sc
        px, py = x + (w - pw) / 2, y + (h - ph) / 2
    elif w:
        pw, ph = w, w * ih / iw; px, py = x, y
    else:
        ph, pw = h, h * iw / ih; px, py = x, y
    p = s.shapes.add_picture(path, I(px), I(py), I(pw), I(ph))
    link(p, target)
    return p


def bg(s, name):
    s.shapes.add_picture(IMG + name + '.png', 0, 0, prs.slide_width, prs.slide_height)


def notes(s, t):
    s.notes_slide.notes_text_frame.text = t


def hint(s, t, dark=False):
    label(s, 0.3, 6.86, 12.7, 0.5, t, size=12, bold=False, color=NAVY if dark else WHITE, align=PP_ALIGN.LEFT)


def shadow_title(s, t, x, y, w, h, size=30, color=NAVY, sh_color=WHITE, align=PP_ALIGN.CENTER):
    label(s, x + 0.05, y + 0.05, w, h, t, font=PX, size=size, color=sh_color, align=align, wrap=False)
    label(s, x, y, w, h, t, font=PX, size=size, color=color, align=align, wrap=False)


def play_icon(s, x, y, size, color=NAVY, back=False):
    tri = rect(s, x, y, size, size, fill=color, shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
    tri.rotation = 270 if back else 90
    return tri


def nav_btn(s, x, y, w, t, target, fill=GOLD, back=False):
    b = block(s, x, y, w, 0.72, fill=fill, target=target)
    if back:
        play_icon(s, x + 0.22, y + 0.2, 0.32, back=True)
        lb = label(s, x + 0.55, y, w - 0.65, 0.72, t, font=PX, size=15)
    else:
        lb = label(s, x + 0.12, y, w - 0.65, 0.72, t, font=PX, size=15)
        play_icon(s, x + w - 0.52, y + 0.2, 0.32)
    link(lb, target)
    return b


# ---------- slide registry (create in final order first, fill later) ----------
ORDER = ['cover', 'map', 'w1', 'w2', 'boxes', 'path', 'miss1', 'miss2', 'first1', 'first2',
         'who', 'video', 't1', 't2', 't3', 't4', 'act', 'turn', 'win']
MAIN = len(ORDER)
BOX = ['jump', 'sing', 'kick', 'drums', 'climb', 'dance', 'throw', 'piano', 'run', 'walk']
LET = [('A', 'apple'), ('B', 'ball'), ('C', 'cat'), ('D', 'dog'), ('E', 'egg'), ('F', 'fish'), ('G', 'goat'),
       ('H', 'hat'), ('I', 'icecream'), ('J', 'juice'), ('K', 'kite'), ('L', 'lion'), ('M', 'monster'),
       ('N', 'nest'), ('O', 'octopus')]
ROUNDS = ['miss1', 'miss2', 'first1', 'first2', 't1', 't2', 't3', 't4']
ORDER += ['box%d' % i for i in range(1, 11)] + ['let' + L for L, _ in LET]
for r in ROUNDS:
    ORDER += ['yes_' + r, 'oops_' + r]
S = {k: prs.slides.add_slide(BLANK) for k in ORDER}

WORD = {'walk': 'walk', 'kick': 'kick', 'climb': 'climb', 'jump': 'jump', 'run': 'run', 'throw': 'throw',
        'dance': 'dance', 'sing': 'sing', 'piano': 'play the piano', 'drums': 'play the drums',
        'icecream': 'ice cream'}


def w(k):
    return WORD.get(k, k)


def hud(s, tag, title, key, title_color=NAVY, sh_color=WHITE):
    block(s, 0.3, 0.28, 2.35, 0.56, fill=NAVY, t=tag, font=PX, size=12, color=WHITE, d=0.05)
    shadow_title(s, title, 2.9, 0.22, 7.0, 0.7, size=24, color=title_color, sh_color=sh_color)
    # XP bar (progress through the lesson)
    i = ORDER.index(key)
    frac = max(0.06, min(1, i / (MAIN - 1)))
    label(s, 9.95, 0.3, 0.6, 0.5, 'XP', font=PX, size=12, color=title_color)
    rect(s, 10.55, 0.36, 1.6, 0.38, fill=WHITE, line=NAVY, lw=2)
    rect(s, 10.59, 0.40, 1.52 * frac, 0.30, fill=GREEN)
    # home -> map
    hb = block(s, 12.38, 0.26, 0.62, 0.6, fill=GOLD, target=S['map'], d=0.05)
    pic(s, 'house', 12.43, 0.3, 0.52, 0.52, target=S['map'])


def card(s, x, y, w_, h_, img, word=None, target=None, speaker=False, word_size=24, pill=GOLD):
    block(s, x, y, w_, h_, fill=WHITE, target=target)
    ph = 0.62 if word else 0
    pic(s, img, x + 0.15, y + 0.12, w_ - 0.3, h_ - ph - 0.32, target=target)
    if word:
        p = rect(s, x + 0.18, y + h_ - ph - 0.14, w_ - 0.36, ph, fill=pill, line=NAVY, lw=1.75)
        text(p, word, size=word_size)
        link(p, target)
    if speaker:
        c = rect(s, x + w_ - 0.5, y - 0.22, 0.62, 0.62, fill=WHITE, line=NAVY, lw=2, shape=MSO_SHAPE.OVAL)
        pic(s, 'speaker', x + w_ - 0.43, y - 0.15, 0.48, 0.48)


# ================= MAIN SLIDES =================
# 1 cover
s = S['cover']; bg(s, 'bg_sky')
block(s, 0.8, 0.45, 3.3, 0.5, fill=WHITE, t='Lingo English School', size=15, d=0.05)
shadow_title(s, 'I CAN DANCE!', 0.75, 1.3, 8.4, 1.0, size=46, color=WHITE, sh_color=NAVY, align=PP_ALIGN.LEFT)
block(s, 0.8, 2.55, 5.2, 0.6, fill=WHITE, t='Beehive Starter - Unit 5 - Story', size=18, d=0.05)
pic(s, 'monkey', 0.7, 4.75, h=2.05)
pic(s, 'bd_dance', 2.95, 4.55, h=2.25)
nav_btn(s, 5.45, 5.6, 3.0, 'START', S['map'])
pic(s, 'lingo-px', 8.85, 2.25, h=4.55, folder=IMG)
pic(s, 'coin', 6.5, 2.5, 0.6, 0.6); pic(s, 'coin', 12.2, 1.1, 0.55, 0.55); pic(s, 'star', 7.2, 3.3, 0.5, 0.5)
hint(s, 'Урок-гра: повторення слів з can · літери A–O · мультик «I can dance!» · завдання. Натисніть START.')
notes(s, 'Привітання: Hello! Hello, Lingo! Покажіть героїв: a monkey, a bird. Сьогодні ми граємо: 4 світи на карті.\n'
         'Lingo Coins: давайте монетку за кожен пройдений рівень.')

# 2 map
s = S['map']; bg(s, 'bg_sky')
hud(s, 'MAP', 'WORLD MAP', 'map')
tiles = [(1.85, 3.85, '1', 'CAN', 'dance', 'w1'), (4.8, 1.55, '2', 'A - O', None, 'path'),
         (7.75, 3.85, '3', 'CARTOON', 'tv', 'who'), (10.7, 1.55, '4', 'TASKS', 'star', 't1')]
# dotted path
pts = [(t[0] + 1.15, t[1] + 1.15) for t in tiles]
for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
    for k in range(1, 8):
        f = k / 8
        rect(s, x1 + (x2 - x1) * f - 0.07, y1 + (y2 - y1) * f - 0.07, 0.14, 0.14, fill=WHITE, line=NAVY, lw=1)
for x, y, n, cap, ic, tgt in tiles:
    block(s, x, y, 2.3, 2.3, fill=WHITE, target=S[tgt])
    if ic:
        pic(s, ic, x + 0.3, y + 0.18, 1.7, 1.35, target=S[tgt])
    else:
        l = label(s, x, y + 0.2, 2.3, 1.3, 'ABC', font=PX, size=34, color=PURPLE); link(l, S[tgt])
    l = label(s, x, y + 1.62, 2.3, 0.55, cap, font=PX, size=13); link(l, S[tgt])
    b = rect(s, x - 0.25, y - 0.25, 0.7, 0.7, fill=GOLD, line=NAVY, lw=2, shape=MSO_SHAPE.OVAL)
    text(b, n, font=PX, size=16); link(b, S[tgt])
pic(s, 'lingo-px', 0.2, 4.75, h=2.05, folder=IMG)
hint(s, 'Карта світів: натисніть на світ. Кнопка з будиночком у кутку завжди повертає сюди.')
notes(s, 'Світ 1 — слова з can (повторення). Світ 2 — літери A–O. Світ 3 — мультик. Світ 4 — завдання до мультика.\n'
         'Ідемо по порядку, але можна повертатися через будиночок.')

# 3 listen & do 1
s = S['w1']; bg(s, 'bg_sky')
hud(s, 'WORLD 1-1', 'LISTEN & DO!', 'w1')
for i, k in enumerate(['walk', 'kick', 'climb', 'jump', 'run', 'throw']):
    x = 0.75 + (i % 3) * 4.04; y = 1.25 + (i // 3) * 2.75
    card(s, x, y, 3.7, 2.5, k, w(k), speaker=True, word_size=26)
hint(s, 'Натисніть на СЛОВО — прозвучить. Діти повторюють і показують рух. (Звук вставляється один раз — див. нотатки)')
notes(s, 'Listen and do: натискайте на жовту табличку зі словом — звучить слово. Діти повторюють і роблять рух.\n'
         'Варіант: Simon says — Simon says jump! (стрибаємо), Kick! (без Simon says — стоїмо).\n'
         'ЗВУК: Вставка → Аудіо → оберіть файл слова з Google Диска → значок звуку перетягніть на табличку, розтягніть на все слово → '
         'Параметри форматування → Відтворення аудіо: «Після натискання»; Коригування → Прозорість 100%, якщо така опція є (інакше залиште значок поруч зі словом).')

# 4 listen & do 2
s = S['w2']; bg(s, 'bg_sky')
hud(s, 'WORLD 1-2', 'LISTEN & DO!', 'w2')
for i, k in enumerate(['dance', 'sing', 'piano', 'drums']):
    card(s, 0.55 + i * 3.1, 1.45, 2.85, 4.6, k, w(k), speaker=True, word_size=22)
hint(s, 'Натисніть на СЛОВО — прозвучить. Танцюємо, співаємо, «граємо» на піаніно й барабанах.')
notes(s, 'Нові слова минулого уроку: dance, sing, play the piano, play the drums.\n'
         'Гра «Show me!»: вчитель каже слово — діти показують рух; потім дитина показує рух — клас вгадує.\n'
         'Can you sing? — Yes, I can! / No, I can’t. (великий палець угору / вниз)')

# 5 mystery boxes
s = S['boxes']; bg(s, 'bg_sky')
hud(s, 'WORLD 1-3', 'MYSTERY BOX', 'boxes')
for i in range(10):
    x = 0.9 + (i % 5) * 2.35; y = 1.3 + (i // 5) * 2.7
    tgt = S['box%d' % (i + 1)]
    block(s, x, y, 2.0, 2.15, fill=WHITE, target=tgt)
    pic(s, 'gift', x + 0.25, y + 0.35, 1.5, 1.55, target=tgt)
    b = rect(s, x - 0.22, y - 0.22, 0.72, 0.72, fill=GOLD, line=NAVY, lw=2, shape=MSO_SHAPE.OVAL)
    text(b, str(i + 1), font=PX, size=15); link(b, tgt)
hint(s, 'Дитина називає число (one… ten) → натисніть коробку → дія. Can you…? Yes, I can! → усі показують рух.')
notes(s, 'Mystery box: дитина обирає число англійською. Відкриваємо — там дія. Вчитель: Can you jump? Діти: Yes, I can! і стрибають.\n'
         'Кнопка BOXES повертає до коробок. Відкриті номери запам’ятовуйте (або відмічайте на дошці).')

# 6 letter path
s = S['path']; bg(s, 'bg_lilac')
hud(s, 'WORLD 2-1', 'LETTERS A - O', 'path')
for i, (L, _) in enumerate(LET):
    x = 0.85 + (i % 5) * 2.0; y = 1.3 + (i // 5) * 1.82
    block(s, x, y, 1.7, 1.45, fill=TILE[i % 5], t=L + L.lower(), target=S['let' + L], size=44, color=WHITE)
pic(s, 'lingo-px', 10.95, 3.95, h=2.75, folder=IMG)
hint(s, 'Діти називають літеру → натисніть → картинка: A — apple! Потім разом «пишемо» літеру пальцем у повітрі.')
notes(s, 'Повторення літер A–O. Дитина називає літеру, вчитель натискає — з’являється слово на цю літеру.\n'
         'Слова-підказки: apple, ball, cat, dog, egg, fish, goat, hat, ice cream, juice, kite, lion, monster, nest, octopus '
         '(за потреби замініть на слова з вашого підручника).\n'
         'Кнопка LETTERS повертає до доріжки.')

# 7-8 what's missing
for key, seq, opts, ans, tag in [('miss1', 'AB?D', 'KCO', 'C', 'WORLD 2-2'), ('miss2', 'LM?O', 'NHB', 'N', 'WORLD 2-3')]:
    s = S[key]; bg(s, 'bg_lilac')
    hud(s, tag, "WHAT'S MISSING?", key)
    x0 = (13.333 - (4 * 1.9 + 3 * 0.35)) / 2
    for i, ch in enumerate(seq):
        f = GOLD if ch == '?' else TILE[i]
        block(s, x0 + i * 2.25, 1.35, 1.9, 1.9, fill=f, t=ch if ch == '?' else ch + ch.lower(),
              size=54, color=NAVY if ch == '?' else WHITE)
    x0 = (13.333 - (3 * 1.75 + 2 * 0.85)) / 2
    for i, ch in enumerate(opts):
        tgt = S['yes_' + key] if ch == ans else S['oops_' + key]
        block(s, x0 + i * 2.6, 4.15, 1.75, 1.75, fill=WHITE, t=ch + ch.lower(), target=tgt, size=50, color=PURPLE)
    pic(s, 'think', 11.2, 4.35, 1.4, 1.4)
    hint(s, 'Діти читають ряд уголос і шукають пропущену літеру. Натисніть відповідь унизу.')
    notes(s, 'What’s missing? Разом проговорюємо ряд: A, B… what’s missing? Дитина виходить і натискає літеру внизу.\n'
             'Правильно — YES! і далі; неправильно — OOPS і спроба ще раз.')

# 9-10 first letter
for key, img, opts, ans, tag in [('first1', 'dog', 'BDO', 'D', 'WORLD 2-4'), ('first2', 'lion', 'JIL', 'L', 'WORLD 2-5')]:
    s = S[key]; bg(s, 'bg_lilac')
    hud(s, tag, 'FIRST LETTER?', key)
    block(s, 1.0, 1.3, 4.9, 4.9, fill=WHITE)
    pic(s, img, 1.3, 1.6, 4.3, 4.3)
    for i, ch in enumerate(opts):
        tgt = S['yes_' + key] if ch == ans else S['oops_' + key]
        block(s, 6.75 + i * 2.15, 2.75, 1.8, 1.8, fill=TILE[(i + 1) % 5], t=ch + ch.lower(), target=tgt, size=50, color=WHITE)
    hint(s, 'Вчитель тягне перший звук: d-d-dog! Яка літера? Дитина натискає літеру.')
    notes(s, 'First letter: назвіть слово, протягуючи перший звук (d-d-d-dog / l-l-l-lion). Which letter? Дитина натискає.')

# 11 who is in the cartoon (pre-watching)
s = S['who']; bg(s, 'bg_jungle')
hud(s, 'WORLD 3-1', 'WHO IS IT?', 'who')
pic(s, 'monkey', 1.4, 3.0, h=3.8)
pic(s, 'bird', 8.8, 3.2, h=3.6)
for x in (3.2, 10.6):
    b = rect(s, x, 1.25, 1.3, 1.3, fill=WHITE, line=NAVY, lw=2.5, shape=MSO_SHAPE.OVAL_CALLOUT)
    pic(s, 'question', x + 0.3, 1.38, 0.7, 0.7)
pic(s, 'lingo-px', 5.75, 3.6, h=3.2, folder=IMG)
hint(s, 'Перед переглядом: Who is it? — A monkey! A bird! Хто вміє танцювати? Хто — лазити? Покажіть пальчиком!')
notes(s, 'Перед мультиком. Who is it? It’s a monkey. It’s a bird.\n'
         'Прогноз: Who can climb? Who can dance? Діти показують пальцем на героя. Перевіримо в мультику!\n'
         'Завдання на перегляд: «Коли почуєте No, I can’t — покажіть великий палець униз».')

# 12 video
s = S['video']; bg(s, 'bg_night')
hud(s, 'WORLD 3-2', 'WATCH!', 'video', title_color=WHITE, sh_color=NAVY)
rect(s, 2.25, 1.15, 8.83, 5.15, fill='3A2A5C', line=GOLD, lw=4)
scr = rect(s, 2.45, 1.35, 8.43, 4.74, fill='0F0A24', line=NAVY, lw=2)
text(scr, 'Вставте сюди відео: Вставка → Відео → За URL', size=14, bold=False, color='C9B6F0', anchor=MSO_ANCHOR.BOTTOM)
pl = rect(s, 5.95, 2.75, 1.45, 1.45, fill=GOLD, line=NAVY, lw=3, shape=MSO_SHAPE.OVAL)
link(pl, VIDEO)
tri = play_icon(s, 6.48, 3.15, 0.65); link(tri, VIDEO)
pic(s, 'lingo-px', 0.25, 4.15, h=2.6, folder=IMG)
pic(s, 'popcorn', 11.35, 4.4, 1.7, 1.9)
nb = block(s, 4.95, 6.45, 3.4, 0.62, fill=GOLD, target=VIDEO, d=0.05)
lb = label(s, 4.95, 6.45, 3.4, 0.62, 'YOUTUBE', font=PX, size=14); link(lb, VIDEO)
notes(s, 'Мультик «I can dance!»: ' + VIDEO + '\n'
         'Як вставити: Вставка → Відео → За URL → вставте посилання → розтягніть відео на темний екран (закриє напис і кнопку).\n'
         'Кнопка YOUTUBE відкриває мультик у новій вкладці (запасний варіант).\n'
         'Дивимось 2 рази: 1) просто дивимось; 2) діти показують рухи разом з героями й кажуть No, I can’t.')

# 13-14 who can ...?
for key, act, right, tag, title in [('t1', 'climb', 'monkey', 'WORLD 4-1', 'WHO CAN CLIMB?'),
                                     ('t2', 'dance', 'bird', 'WORLD 4-2', 'WHO CAN DANCE?')]:
    s = S[key]; bg(s, 'bg_jungle')
    hud(s, tag, title, key)
    block(s, 5.15, 1.05, 3.0, 1.55, fill=WHITE)
    pic(s, act, 5.3, 1.12, 2.1, 1.4)
    pic(s, 'question', 7.35, 1.45, 0.7, 0.7)
    for x, who in [(1.3, 'monkey'), (8.2, 'bird')]:
        tgt = S['yes_' + key] if who == right else S['oops_' + key]
        block(s, x, 2.85, 3.8, 3.65, fill=WHITE, target=tgt)
        pic(s, who, x + 0.25, 3.05, 3.3, 3.25, target=tgt)
    hint(s, f'Who can {act}? Дитина натискає на героя. Відповідь: The {right} can {act}!')
    notes(s, f'Who can {act}? The monkey or the bird? Дитина натискає на героя.\n'
             f'Після YES! усі разом: Look! I can {act}! (і показуємо рух)')

# 15 can the bird jump?
s = S['t3']; bg(s, 'bg_jungle')
hud(s, 'WORLD 4-3', 'CAN IT JUMP?', 't3')
block(s, 1.2, 1.3, 5.6, 4.9, fill=WHITE)
pic(s, 'bird', 1.45, 1.55, 2.9, 4.4)
pic(s, 'jump', 4.2, 2.3, 2.4, 2.4)
pic(s, 'question', 5.6, 1.5, 0.8, 0.8)
for x, ic, f, ok in [(7.55, 'up', 'BDEBB0', False), (10.2, 'down', 'FFC9D6', True)]:
    tgt = S['yes_t3'] if ok else S['oops_t3']
    block(s, x, 2.25, 2.3, 2.6, fill=f, target=tgt)
    pic(s, ic, x + 0.3, 2.45, 1.7, 1.7, target=tgt)
    l = label(s, x, 4.15, 2.3, 0.6, 'Yes, I can.' if ic == 'up' else 'No, I can’t.', size=18); link(l, tgt)
hint(s, 'Can you jump, Bird? Діти показують пальцем угору чи вниз і натискають. Відповідь: No, I can’t.')
notes(s, 'У мультику пташка не вміє стрибати. Вчитель (голосом мавпочки): Can you jump? Діти (голосом пташки): No, I can’t!\n'
         'Можна ще запитати: Can you kick? — No, I can’t. Can you climb? — No, I can’t.')

# 16 the end?
s = S['t4']; bg(s, 'bg_jungle')
hud(s, 'WORLD 4-4', 'THE END?', 't4')
for i, k in enumerate(['mk_climb', 'mk_kick', 'bd_dance']):
    tgt = S['yes_t4'] if k == 'bd_dance' else S['oops_t4']
    x = 0.85 + i * 4.0
    block(s, x, 1.45, 3.6, 3.9, fill=WHITE, target=tgt)
    pic(s, k, x + 0.2, 1.65, 3.2, 3.5, target=tgt)
    b = rect(s, x + 1.42, 5.55, 0.75, 0.75, fill=GOLD, line=NAVY, lw=2, shape=MSO_SHAPE.OVAL)
    text(b, str(i + 1), font=PX, size=16); link(b, tgt)
hint(s, 'Що було в кінці мультика? Дитина натискає картинку. Потім — ролі: мавпочка і пташка.')
notes(s, 'What happens at the end? Діти пригадують кінцівку і натискають картинку.\n'
         'Відповідь: пташка танцює — Look! I can dance! — Wow!\n'
         'Додатково: розставте картинки по порядку (1–2–3), як у мультику.')

# 17 act it out
s = S['act']; bg(s, 'bg_jungle')
hud(s, 'WORLD 4-5', 'ACT IT OUT!', 'act')
panels = [('monkey', 'wave', 'Hello!'), ('monkey', 'climb', 'Look! I can climb.\nCan you climb?'),
          ('bird', 'down', 'No, I can’t.'), ('bird', 'dance', 'Look! I can dance.'), ('monkey', 'wow', 'Wow!')]
for i, (who, ic, line) in enumerate(panels):
    x = 0.45 + i * 2.55
    block(s, x, 1.3, 2.3, 4.6, fill=WHITE)
    b = rect(s, x + 0.25, 1.5, 1.8, 1.6, fill='FFF4CF', line=NAVY, lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT)
    pic(s, ic, x + 0.45, 1.62, 1.4, 1.3)
    pic(s, who, x + 0.2, 3.35, 1.9, 1.75)
    label(s, x + 0.05, 5.1, 2.2, 0.75, line, size=12, bold=True)
hint(s, 'Діти «читають» картинки в бульбашках: половина класу — мавпочки, половина — пташки. Потім у парах.')
notes(s, 'Рольова гра без читання: дивимось на картинку в бульбашці й кажемо репліку.\n'
         '1) Hello! — Hi!  2) Look! I can climb. Can you climb?  3) No, I can’t.  (так само з kick і jump)\n'
         '4) Is it my turn? — Yes, it is.  Look! I can dance.  5) Wow!\n'
         'Найсміливіші пари показують сценку перед класом — Lingo Coin.')

# 18 your turn
s = S['turn']; bg(s, 'bg_sand')
hud(s, 'WORLD 4-6', 'LOOK! I CAN...', 'turn')
acts = ['walk', 'kick', 'climb', 'jump', 'run', 'throw', 'dance', 'sing', 'piano', 'drums']
for i, k in enumerate(acts):
    x = 0.6 + (i % 5) * 2.45; y = 1.35 + (i // 5) * 2.65
    block(s, x, y, 2.15, 2.3, fill=WHITE)
    pic(s, k, x + 0.12, y + 0.12, 1.9, 2.05)
hint(s, 'Дитина торкається картинки і каже: Look! I can jump! — і показує. Клас: Wow!', dark=False)
notes(s, 'Твоя черга: дитина виходить, обирає картинку і каже Look! I can … (dance / sing / play the drums…) і показує дію.\n'
         'Клас відповідає Wow! як мавпочка в мультику. За кожну сценку — Lingo Coin.')

# 19 win
s = S['win']; bg(s, 'bg_yes')
shadow_title(s, 'YOU WIN!', 2.2, 0.55, 8.9, 1.2, size=54, color=WHITE, sh_color=NAVY)
pic(s, 'trophy', 4.9, 2.0, 3.5, 3.5)
pic(s, 'lingo-px', 0.8, 2.35, h=4.3, folder=IMG)
pic(s, 'bd_dance', 9.0, 3.0, h=2.9)
for x, y in [(4.0, 2.3), (8.6, 2.0), (4.6, 5.0), (8.1, 5.2)]:
    pic(s, 'coin', x, y, 0.7, 0.7)
label(s, 3.9, 5.75, 5.5, 0.8, 'Great job! Bye-bye!', size=34, color=NAVY)
nav_btn(s, 10.1, 6.55, 2.9, 'MAP', S['map'], back=True)
hint(s, 'Підсумок: що ми вміємо? I can dance! I can jump!… Порахуйте Lingo Coins.', dark=True)
notes(s, 'Підсумок: What can you do? — I can… Кожна дитина називає одну дію.\nBye-bye! See you!')

# ================= HIDDEN-AREA SLIDES (reached only by clicks) =================
for i, k in enumerate(BOX):
    s = S['box%d' % (i + 1)]; bg(s, 'bg_yes')
    shadow_title(s, 'BOX %d' % (i + 1), 0.6, 0.35, 5.0, 0.8, size=30, color=WHITE, sh_color=NAVY, align=PP_ALIGN.LEFT)
    block(s, 0.9, 1.35, 6.0, 4.8, fill=WHITE)
    pic(s, k, 1.15, 1.55, 5.5, 4.4)
    block(s, 7.5, 1.55, 5.0, 1.1, fill=GOLD, t=w(k), size=40)
    label(s, 7.5, 2.95, 5.0, 0.8, 'Can you %s?' % w(k), size=26)
    block(s, 7.6, 3.95, 2.3, 1.3, fill='BDEBB0')
    pic(s, 'up', 7.75, 4.05, 0.9, 0.9); label(s, 8.6, 3.95, 1.3, 1.3, 'Yes,\nI can!', size=15)
    block(s, 10.15, 3.95, 2.3, 1.3, fill='FFC9D6')
    pic(s, 'down', 10.3, 4.05, 0.9, 0.9); label(s, 11.15, 3.95, 1.3, 1.3, 'No,\nI can’t.', size=15)
    nav_btn(s, 9.6, 6.45, 3.1, 'BOXES', S['boxes'], back=True)
    notes(s, f'Can you {w(k)}? — Yes, I can! Усі показують дію. Повернення: кнопка BOXES.')

for i, (L, k) in enumerate(LET):
    s = S['let' + L]; bg(s, 'bg_lilac')
    block(s, 1.0, 1.0, 4.6, 4.6, fill=TILE[i % 5], t=L + L.lower(), size=150, color=WHITE)
    block(s, 6.4, 0.85, 5.9, 4.6, fill=WHITE)
    pic(s, k, 6.7, 1.1, 5.3, 4.1)
    block(s, 7.35, 5.75, 4.0, 0.95, fill=GOLD, t=w(k), size=36)
    nav_btn(s, 1.0, 6.2, 3.4, 'LETTERS', S['path'], back=True)
    notes(s, f'{L} — {w(k)}. Діти повторюють: {L}, {L}, {w(k)}! «Пишемо» літеру пальцем у повітрі. Повернення: LETTERS.')

YES = {'miss1': ('miss2', 'C', 'A, B, C, D!'), 'miss2': ('first1', 'N', 'L, M, N, O!'),
       'first1': ('first2', 'dog', 'D - dog!'), 'first2': ('who', 'lion', 'L - lion!'),
       't1': ('t2', 'mk_climb', 'The monkey can climb!'), 't2': ('t3', 'bd_dance', 'The bird can dance!'),
       't3': ('t4', 'bird', 'No, I can’t.'), 't4': ('act', 'bd_dance', 'Look! I can dance! Wow!')}
for r in ROUNDS:
    nxt, img, say = YES[r]
    s = S['yes_' + r]; bg(s, 'bg_yes')
    shadow_title(s, 'YES!', 0.8, 0.6, 5.5, 1.3, size=64, color=WHITE, sh_color=NAVY, align=PP_ALIGN.LEFT)
    block(s, 6.6, 0.9, 5.8, 4.5, fill=WHITE)
    if len(img) == 1:
        label(s, 6.6, 0.9, 5.8, 4.5, img + img.lower(), size=150, color=PURPLE)
    else:
        pic(s, img, 6.85, 1.1, 5.3, 4.1)
    label(s, 0.8, 2.3, 5.6, 1.4, say, size=30)
    for x in (1.0, 2.0, 3.0):
        pic(s, 'coin', x, 4.0, 0.8, 0.8)
    label(s, 3.9, 4.0, 1.4, 0.8, '+1', font=PX, size=24)
    nav_btn(s, 9.4, 6.15, 3.0, 'NEXT', S[nxt])
    notes(s, 'Правильно! Разом повторюємо: ' + say + ' Lingo Coin. Далі — NEXT.')
    s = S['oops_' + r]; bg(s, 'bg_oops')
    shadow_title(s, 'OOPS!', 0.8, 0.9, 6.0, 1.3, size=60, color=PINK, sh_color=NAVY, align=PP_ALIGN.LEFT)
    label(s, 0.8, 2.5, 6.0, 1.0, 'Try again!', size=40)
    pic(s, 'lingo-px-l', 8.2, 1.4, h=4.6, folder=IMG)
    pic(s, 'think', 7.1, 1.2, 1.3, 1.3)
    nav_btn(s, 0.9, 4.4, 4.2, 'TRY AGAIN', S[r], back=True)
    notes(s, 'Не страшно! Try again! Повертаємось і пробуємо ще раз.')

prs.save(OUT)
print('saved', OUT, len(prs.slides._sldIdLst), 'slides')
