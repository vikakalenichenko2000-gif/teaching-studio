"""Go Getter 4 · 1.7 Writing «My best friend» — 15-min teen game-show deck (pptx → Google Slides)."""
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
    label(s, 0.5, 7.02, 9, 0.3, 'Lingo English School · Go Getter 4 · 1.7 Writing · My best friend', size=9, bold=False, color=MUTED, align=PP_ALIGN.LEFT)


def btn(s, x, y, w, t, target, fill=GOLD, color=INK, size=18):
    return card(s, x, y, w, 0.62, fill=fill, line=None, t=t, target=target, size=size, color=color)


# ---------- registry ----------
ORDER = ['title', 'warm', 'verbs', 'verbs_a', 'q1', 'q2', 'q3', 'order', 'q4', 'q5', 'q6',
         'model', 'find', 'find_a', 'fix', 'fix_a', 'phrases', 'write', 'end']
ROUNDS = ['q1', 'q2', 'q3', 'q4', 'q5', 'q6']
MAINN = len(ORDER)
for r in ROUNDS: ORDER += ['yes_' + r, 'no_' + r]
S = {k: prs.slides.add_slide(BLANK) for k in ORDER}

# 1 title
s = S['title']; s.shapes.add_picture(A + 'bg.png', 0, 0, prs.slide_width, prs.slide_height)
logo(s, 0.8, 0.6, big=True)
card(s, 0.8, 2.0, 2.9, 0.45, fill=LIL, line=None, t='GO GETTER 4 · 1.7', size=13, color=INK)
label(s, 0.75, 2.6, 8.0, 1.3, 'My best friend', font=PF, size=66, align=PP_ALIGN.LEFT)
label(s, 0.8, 3.85, 7.6, 0.6, 'Writing show: verbs · adjectives · your text', size=22, bold=False, color=MUTED, align=PP_ALIGN.LEFT)
card(s, 0.8, 4.85, 3.3, 0.9, fill=PANEL, line=GOLD, t=[[('TEAM A   ', GOLD), ('0', TXT)]], size=22)
card(s, 4.35, 4.85, 3.3, 0.9, fill=PANEL, line=LIL, t=[[('TEAM B   ', LIL), ('0', TXT)]], size=22)
btn(s, 0.8, 6.15, 2.6, 'START  ›', S['warm'])
pic(s, 'cat', 8.9, 1.2, h=5.9)
notes(s, '15 хв. Поділіть групу на 2 команди (онлайн — по черзі учні). Бали рахуйте на дошці або в чаті: кожен раунд = 10 балів.\n'
         'Презентацію показуйте в режимі «Слайд-шоу» — тоді працюють кнопки.')

# 2 warm-up
s = S['warm']; base(s, 'WARM-UP · 2 MIN', 'What makes a great friend?', 'Choose your TOP 3. Then say why: “A great friend is … because …”', 'warm')
ADJ = [('kind', 'hug'), ('funny', 'laugh'), ('loyal', 'hands'), ('generous', 'gift'),
       ('talkative', 'chat'), ('honest', 'halo'), ('sporty', 'ball'), ('creative', 'art')]
for i, (wd, ic) in enumerate(ADJ):
    x = 0.5 + (i % 4) * 3.12; y = 2.35 + (i // 4) * 2.2
    card(s, x, y, 2.85, 1.95)
    pic(s, ic, x + 0.15, y + 0.4, 1.05, 1.05)
    label(s, x + 1.25, y + 0.3, 1.58, 1.3, wd, size=19, align=PP_ALIGN.LEFT)
notes(s, 'Кожен учень обирає 3 риси і пояснює одним реченням. Підкиньте опозиції: shy ↔ talkative, mean ↔ generous, serious ↔ funny.\n'
         'Ці прикметники знадобляться в абзаці Personality.')

# 3-4 irregular verbs
VERBS = [('meet', 'met'), ('come', 'came'), ('give', 'gave'), ('find', 'found'), ('think', 'thought'), ('understand', 'understood'),
         ('wear', 'wore'), ('tell', 'told'), ('become', 'became'), ('get', 'got'), ('make', 'made'), ('buy', 'bought')]
for key, ans in [('verbs', False), ('verbs_a', True)]:
    s = S[key]; base(s, 'IRREGULAR VERBS · 3 MIN', 'Past forms: fast round', 'Teams take turns. 1 correct form = 1 point. Think “how we met” stories!' if not ans else 'Check! Which ones were tricky?', key)
    for i, (v, p) in enumerate(VERBS):
        x = 0.5 + (i % 4) * 3.12; y = 2.3 + (i // 4) * 1.5
        card(s, x, y, 2.85, 1.25, fill=PANEL)
        label(s, x + 0.1, y + 0.1, 2.65, 0.5, v, size=24)
        label(s, x + 0.1, y + 0.62, 2.65, 0.5, p if ans else '?', size=24, color=GOLD if ans else MUTED)
    if not ans:
        btn(s, 10.3, 6.35, 2.55, 'ANSWERS  ›', S['verbs_a'])
    notes(s, 'Швидкий раунд: учитель називає дієслово, команда відповідає формою минулого часу. Наступний слайд — відповіді.\n'
             'Додатково: склади речення про першу зустріч з другом: We met… / She gave me… / I thought…')

# 5-7 & 9-11 quiz rounds
Q = {
    'q1': ('VERBS · ROUND 1', 'We ___ at a summer camp two years ago.', ['meeted', 'met', 'were meet'], 1,
           'We met at a summer camp two years ago.', 'meet → met (irregular verb).'),
    'q2': ('VERBS · ROUND 2', 'At first I ___ she was shy, but then …', ['thought', 'thinked', 'think'], 0,
           'At first I thought she was shy, but then …', 'think → thought.'),
    'q3': ('VERBS · ROUND 3', 'I ___ alone by the lake when she came and said hi.', ['sat was', 'was sitting', 'were sitting'], 1,
           'I was sitting alone by the lake when she came and said hi.', 'Long action (Past Continuous) + short action (Past Simple).'),
    'q4': ('ADJECTIVES · ROUND 4', 'She’s got ___ .', ['brown long hair', 'hair long brown', 'long brown hair'], 2,
           'She’s got long brown hair.', 'size → colour → noun'),
    'q5': ('ADJECTIVES · ROUND 5', 'He usually wears ___ .', ['a black new jacket', 'a new black jacket', 'a jacket new black'], 1,
           'He usually wears a new black jacket.', 'age → colour → noun'),
    'q6': ('ADJECTIVES · ROUND 6', 'They’ve got ___ .', ['a small old white dog', 'an old white small dog', 'a white small old dog'], 0,
           'They’ve got a small old white dog.', 'size → age → colour → noun'),
}
NEXT = {'q1': 'q2', 'q2': 'q3', 'q3': 'order', 'q4': 'q5', 'q5': 'q6', 'q6': 'model'}
for k, (tag, sent, opts, ok, full, why) in Q.items():
    s = S[k]; base(s, tag + ' · 10 POINTS', 'Choose the correct answer', 'Click your answer. Correct = 10 points for your team.', k)
    card(s, 0.5, 2.35, 12.3, 1.55, fill=PANEL2, line=LIL, t=sent, size=32)
    for i, o in enumerate(opts):
        tgt = S['yes_' + k] if i == ok else S['no_' + k]
        card(s, 0.5 + i * 4.18, 4.4, 3.95, 1.15, fill=PANEL, line=GOLD, t=o, target=tgt, size=24, lw=2)
    pic(s, 'think', 11.75, 5.75, 1.05, 1.05)
    notes(s, 'Команда радиться 10 секунд, потім учень натискає відповідь. Правильно — 10 балів.')
    y = S['yes_' + k]; base(y, 'CORRECT · +10', 'Yes! Well done!', None, 'yes_' + k)
    card(y, 0.5, 2.1, 9.6, 1.5, fill=PANEL2, line=GREEN, lw=2.5, t=full, size=30)
    card(y, 0.5, 3.85, 9.6, 0.9, fill=PANEL, line=None, t=why, size=20, color=GOLD)
    pic(y, 'trophy', 10.6, 2.0, 2.2, 2.2)
    btn(y, 9.9, 6.2, 2.9, 'NEXT  ›', S[NEXT[k]], fill=GREEN)
    notes(y, 'Попросіть пояснити правило своїми словами. +10 балів команді.')
    n = S['no_' + k]; base(n, 'NOT QUITE', 'Try again!', None, 'no_' + k)
    card(n, 0.5, 2.1, 9.6, 1.2, fill=PANEL2, line=RED, lw=2.5, t='Hint: ' + why, size=26)
    pic(n, 'think', 10.8, 1.9, 1.9, 1.9)
    btn(n, 0.5, 6.2, 3.3, '‹  TRY AGAIN', S[k], fill=RED)
    notes(n, 'Право відповіді переходить до іншої команди.')

# 8 adjective order
s = S['order']; base(s, 'ADJECTIVE ORDER · 3 MIN', 'Two adjectives? Keep the order!', 'Size → Age → Colour → Noun', 'order')
heads = [('SIZE', GOLD), ('AGE', LIL), ('COLOUR', OLIVE), ('NOUN', 'FFFFFF')]
rows = [('small', 'new', 'black', 'backpack'), ('long', '', 'dark', 'hair'), ('big', 'old', 'blue', 'hoodie'), ('', 'new', 'white', 'trainers')]
for j, (h, c) in enumerate(heads):
    card(s, 0.5 + j * 2.45, 2.3, 2.25, 0.62, fill=c, line=None, t=h, size=16, color=INK)
    for i, r in enumerate(rows):
        card(s, 0.5 + j * 2.45, 3.05 + i * 0.86, 2.25, 0.72, fill=PANEL if r[j] else BG, line=LINE, t=r[j] or '—', size=22,
             color=TXT if r[j] else LINE)
card(s, 10.5, 2.3, 2.3, 3.95, fill=PANEL2, line=LIL, t='a small new black backpack\n\nlong dark hair\n\na big old blue hoodie', size=15, bold=False)
btn(s, 10.5, 6.35, 2.3, 'PLAY  ›', S['q4'])
notes(s, 'Власні приклади (не з підручника). Учні складають ще 2 приклади про свій одяг: I’m wearing a … .\n'
         'Порядок: розмір → вік → колір → іменник.')

# 12 model text
s = S['model']; base(s, 'MODEL TEXT · 2 MIN', 'My best friend — by Mia', None, 'model')
P = [('1  APPEARANCE', GOLD, 'My best friend is called Lily. She’s quite short and slim, with long red hair and green eyes. '
      'She loves bright colours and usually wears a big yellow raincoat and old white trainers.'),
     ('2  HOW WE MET', LIL, 'We met two years ago at a summer camp. I was sitting alone by the lake when Lily came and gave me half of her sandwich. '
      'We started talking and found out we both love animals. At first I thought she was too loud, but then I understood she was just really friendly.'),
     ('3  PERSONALITY', OLIVE, 'Lily is kind and very funny. She always makes me laugh, even on bad days. '
      'She’s a bit messy, but she’s the most loyal friend in the world!')]
y = 1.75
for (h, c, t), hh in zip(P, (1.35, 1.95, 1.25)):
    card(s, 0.5, y, 2.35, hh, fill=c, line=None, t=h, size=14, color=INK)
    card(s, 3.0, y, 8.3, hh, fill=PANEL, line=None, t=t, size=16, bold=False, align=PP_ALIGN.LEFT)
    y += hh + 0.15
pic(s, 'cat', 11.45, 3.6, h=3.3)
notes(s, 'Учні читають текст по абзацах уголос. Питання: What does Lily look like? How did they meet? What is she like?\n'
         'Звертайте увагу на структуру: 3 абзаци = вигляд, як познайомились, характер.')

# 13-14 find in the text
FIND = [('Find 5 irregular verbs in the past.', 'met · was · came · gave · found out · thought · understood'),
        ('Find 2 nouns with two adjectives before them.', 'a big yellow raincoat · old white trainers'),
        ('Find a long action interrupted by a short one.', 'I was sitting alone by the lake when Lily came'),
        ('Find a sentence that shows a change of opinion.', 'At first I thought she was too loud, but then …')]
for key, ans in [('find', False), ('find_a', True)]:
    s = S[key]; base(s, 'TEXT DETECTIVE · 2 MIN', 'Find it in Mia’s text', 'Team race: the first team to find it gets 10 points.' if not ans else 'Answers', key)
    for i, (q, a) in enumerate(FIND):
        yy = 2.3 + i * 1.12
        card(s, 0.5, yy, 0.8, 0.95, fill=GOLD, line=None, t=str(i + 1), size=24, color=INK)
        card(s, 1.45, yy, 5.2, 0.95, fill=PANEL, line=None, t=q, size=16, align=PP_ALIGN.LEFT)
        card(s, 6.8, yy, 6.0, 0.95, fill=PANEL2 if ans else BG, line=GREEN if ans else LINE, t=a if ans else '?', size=16,
             color=GREEN if ans else MUTED, align=PP_ALIGN.LEFT if ans else PP_ALIGN.CENTER)
    if not ans: btn(s, 10.3, 6.4, 2.5, 'ANSWERS  ›', S['find_a'])
    notes(s, 'Можна повернутися на попередній слайд з текстом. Перевірка — наступний слайд.')

# 15-16 fix the mistakes
FIX = [('She has got blonde long hair.', 'She has got long blonde hair.'),
       ('We meeted at a football club.', 'We met at a football club.'),
       ('I was play tennis when he asked to join.', 'I was playing tennis when he asked to join.'),
       ('He always wears old big sweaters.', 'He always wears big old sweaters.')]
for key, ans in [('fix', False), ('fix_a', True)]:
    s = S[key]; base(s, 'EDITOR MODE · 2 MIN', 'Fix the mistakes', 'Each sentence has a mistake. Correct it = 10 points.' if not ans else 'Corrected', key)
    for i, (bad, good) in enumerate(FIX):
        yy = 2.3 + i * 1.12
        card(s, 0.5, yy, 6.0, 0.95, fill=PANEL, line=RED, t=bad, size=18, align=PP_ALIGN.LEFT)
        card(s, 6.75, yy, 6.05, 0.95, fill=PANEL2 if ans else BG, line=GREEN if ans else LINE, t=good if ans else '?',
             size=18, color=GREEN if ans else MUTED, align=PP_ALIGN.LEFT if ans else PP_ALIGN.CENTER)
    if not ans: btn(s, 10.3, 6.4, 2.5, 'CHECK  ›', S['fix_a'])
    notes(s, 'Типові помилки з письма: порядок прикметників, неправильні дієслова, Past Continuous, місце always.')

# 17 phrase bank
s = S['phrases']; base(s, 'PHRASE BANK', 'Useful language for your text', None, 'phrases')
COLS = [('APPEARANCE', GOLD, ['She’s quite tall / of medium height.', 'He’s got short curly hair.', 'She usually wears …',
                              'He always looks …']),
        ('HOW WE MET', LIL, ['We met … years ago at / in …', 'I was … when he/she …', 'We became friends because …',
                             'At first I thought …, but then …']),
        ('PERSONALITY', OLIVE, ['She’s really … and a bit …', 'He always makes me laugh.', 'She’s the kind of person who …',
                                'He’s … but he’s also …'])]
for j, (h, c, items) in enumerate(COLS):
    x = 0.5 + j * 4.15
    card(s, x, 1.85, 3.95, 0.6, fill=c, line=None, t=h, size=16, color=INK)
    card(s, x, 2.6, 3.95, 3.9, fill=PANEL, line=None, t='\n\n'.join(items), size=16, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)
notes(s, 'Учні обирають по 1 фразі з кожної колонки і кажуть речення про свого друга усно — розминка перед письмом.')

# 18 writing time
s = S['write']; base(s, 'WRITING TIME', 'Write about your best friend', '80–100 words · 3 paragraphs', 'write')
STEPS = [('1  PLAN', 'Make notes: looks · how you met · personality'), ('2  WRITE', 'One paragraph for each part. Use the phrase bank.'),
         ('3  CHECK', 'Adjective order · past forms · spelling')]
for i, (h, t) in enumerate(STEPS):
    card(s, 0.5, 2.35 + i * 1.3, 2.3, 1.1, fill=[GOLD, LIL, OLIVE][i], line=None, t=h, size=18, color=INK)
    card(s, 2.95, 2.35 + i * 1.3, 5.6, 1.1, fill=PANEL, line=None, t=t, size=17, bold=False, align=PP_ALIGN.LEFT)
card(s, 8.85, 2.35, 3.95, 3.7, fill=PANEL2, line=GOLD, lw=2,
     t='CHECKLIST\n\n☐ 3 paragraphs\n☐ 2 nouns with 2 adjectives\n☐ 3+ irregular past verbs\n☐ was / were + -ing … when …\n☐ 3 personality adjectives',
     size=16, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP)
notes(s, 'Письмо — вдома або в кінці уроку. Перевірка за чеклістом: учні обмінюються текстами і ставлять галочки один одному.')

# 19 end
s = S['end']; s.shapes.add_picture(A + 'bg.png', 0, 0, prs.slide_width, prs.slide_height)
logo(s, 0.8, 0.6, big=True)
label(s, 0.75, 2.2, 8.0, 1.2, 'And the winner is…', font=PF, size=54, align=PP_ALIGN.LEFT)
card(s, 0.8, 3.75, 3.3, 0.9, fill=PANEL, line=GOLD, t=[[('TEAM A   ', GOLD), ('__', TXT)]], size=22)
card(s, 4.35, 3.75, 3.3, 0.9, fill=PANEL, line=LIL, t=[[('TEAM B   ', LIL), ('__', TXT)]], size=22)
label(s, 0.8, 5.0, 7.5, 0.6, 'Winners get Lingo Coins. Now write about YOUR best friend!', size=20, bold=False, color=MUTED, align=PP_ALIGN.LEFT)
pic(s, 'coin', 6.6, 1.5, 0.9, 0.9)
pic(s, 'cat', 8.9, 1.2, h=5.9)
btn(s, 0.8, 6.15, 2.6, '‹  START', S['title'], fill=LIL)
notes(s, 'Підрахуйте бали, переможцям — Lingo Coins. Домашнє завдання: текст 80–100 слів за чеклістом.')

prs.save(OUT)
print('saved', len(ORDER), 'slides')
