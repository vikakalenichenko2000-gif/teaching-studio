"""Go Getter 4 · 3.2 Grammar — Present Perfect (ever / never). 15-min teen game-show deck."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *  # lib = 2026-12-07_gg4_teen_lib.py  # noqa: F401,F403  (prs, primitives, colours; OUT = argv[1]; images from ./img)

ORDER = ['title', 'hook', 'use', 'form', 'evernever', 'v3', 'v3_a', 'q1', 'q2', 'q3', 'q4', 'q5', 'q6',
         'fix', 'fix_a', 'bingo', 'q7', 'cheat', 'end']
ROUNDS = ['q1', 'q2', 'q3', 'q4', 'q5', 'q6', 'q7']
for r in ROUNDS: ORDER += ['yes_' + r, 'no_' + r]
S = {k: prs.slides.add_slide(BLANK) for k in ORDER}


def bgonly(s): s.shapes.add_picture(A + 'bg.png', 0, 0, prs.slide_width, prs.slide_height)


# 1 title
s = S['title']; bgonly(s)
logo(s, 0.8, 0.6, big=True)
card(s, 0.8, 2.0, 3.6, 0.45, fill=LIL, line=None, t='GO GETTER 4 · 3.2 GRAMMAR', size=13, color=INK)
label(s, 0.75, 2.55, 8.0, 1.3, 'Have you ever…?', font=PF, size=62, align=PP_ALIGN.LEFT)
label(s, 0.8, 3.8, 7.6, 0.6, 'Present Perfect · ever & never', size=24, bold=False, color=MUTED, align=PP_ALIGN.LEFT)
card(s, 0.8, 4.75, 3.3, 0.9, fill=PANEL, line=GOLD, t=[[('TEAM A   ', GOLD), ('0', TXT)]], size=22)
card(s, 4.35, 4.75, 3.3, 0.9, fill=PANEL, line=LIL, t=[[('TEAM B   ', LIL), ('0', TXT)]], size=22)
btn(s, 0.8, 6.1, 2.6, 'START  ›', S['hook'])
pic(s, 'cat', 8.9, 1.2, h=5.9)
notes(s, '15 хв, повторення Present Perfect (ever / never). 2 команди, кожен раунд = 10 балів. Кнопки працюють у режимі «Слайд-шоу».')

# 2 hook
s = S['hook']; base(s, 'WARM-UP · 2 MIN', 'Hands up if it’s TRUE for you!', 'Read the sentence. True for you? Hand up!', 'hook')
HOOK = [('game', 'I’ve played Minecraft for 5 hours non-stop.'), ('sushi', 'I’ve eaten sushi.'),
        ('mic', 'I’ve been to a real concert.'), ('fire', 'I’ve never posted a TikTok.'),
        ('sleep', 'I’ve fallen asleep during a film.'), ('phone', 'I’ve never broken my phone screen.')]
for i, (ic, t) in enumerate(HOOK):
    x = 0.5 + (i % 2) * 6.2; y = 2.3 + (i // 2) * 1.5
    card(s, x, y, 5.95, 1.3)
    pic(s, ic, x + 0.2, y + 0.2, 0.9, 0.9)
    label(s, x + 1.25, y + 0.1, 4.6, 1.1, t, size=19, align=PP_ALIGN.LEFT)
notes(s, 'Читаєте речення — учні піднімають руку, якщо це правда про них. Запитуйте 1–2 учнів: Really? When did you…?\n'
         'Зверніть увагу: усі речення — про досвід у житті, без «коли». Це і є Present Perfect.')

# 3 use
s = S['use']; base(s, 'STEP 1 · WHEN?', 'Present Perfect = your life experience', 'Something happened in your life. WHEN? — not important!', 'use')
rect(s, 0.9, 3.45, 10.6, 0.08, fill=MUTED)
tri = rect(s, 11.45, 3.27, 0.45, 0.45, fill=MUTED, shape=MSO_SHAPE.ISOSCELES_TRIANGLE); tri.rotation = 90
label(s, 0.7, 3.7, 2.0, 0.4, 'birth', size=14, bold=False, color=MUTED)
for x in (2.6, 4.7, 6.9):
    rect(s, x, 3.29, 0.4, 0.4, fill=GOLD, shape=MSO_SHAPE.OVAL)
    label(s, x - 0.3, 2.65, 1.0, 0.55, '?', size=26, color=GOLD)
card(s, 10.0, 2.55, 1.6, 0.6, fill=LIL, line=None, t='NOW', size=18, color=INK)
card(s, 0.5, 4.35, 6.0, 1.95, fill=PANEL2, line=GOLD, lw=2,
     t=[[('Present Perfect', GOLD)], [('I’ve been to Lviv.', TXT)], [('(sometime in my life — no date)', MUTED)]], size=20)
card(s, 6.8, 4.35, 6.0, 1.95, fill=PANEL, line=LINE,
     t=[[('Past Simple', LIL)], [('I went to Lviv last summer.', TXT)], [('(we say WHEN → Past Simple)', MUTED)]], size=20)
notes(s, 'Головна ідея: Present Perfect — це досвід «за все життя», час не називаємо.\n'
         'Щойно з’являється «коли» (yesterday, last summer, in 2024, two days ago) — Past Simple.\n'
         'Часто розмова така: Have you ever been to Lviv? — Yes, I have. — When did you go? — Last summer.')

# 4 form
s = S['form']; base(s, 'STEP 2 · HOW?', 'have / has + V3', 'V3 = past participle: played, watched … been, eaten, seen', 'form')
FORM = [('+', GREEN, [[('I', TXT), ('’ve', GOLD), (' watched all seasons of ', TXT), ('Stranger Things', LIL), ('.', TXT)],
                      [('She', TXT), ('’s', GOLD), (' won a Brawl Stars tournament.', TXT)]]),
        ('−', RED, [[('We ', TXT), ('haven’t', GOLD), (' seen the new Marvel film.', TXT)],
                    [('He ', TXT), ('hasn’t', GOLD), (' finished the game yet.', TXT)]]),
        ('?', LIL, [[('Have', GOLD), (' you ever ', TXT), ('tried', GOLD), (' bubble tea?', TXT)],
                    [('Yes, I ', TXT), ('have', GOLD), ('. / No, I ', TXT), ('haven’t', GOLD), ('.', TXT)]])]
for i, (sg, c, lines) in enumerate(FORM):
    y = 2.3 + i * 1.45
    card(s, 0.5, y, 1.1, 1.25, fill=c, line=None, t=sg, size=40, color=INK)
    card(s, 1.75, y, 7.6, 1.25, fill=PANEL, line=None, t=lines, size=19, align=PP_ALIGN.LEFT)
card(s, 9.6, 2.3, 3.2, 4.15, fill=PANEL2, line=GOLD, lw=2,
     t=[[('I / you / we / they', LIL)], [('have → ’ve', TXT)], [('haven’t', TXT)], [('', TXT)],
        [('he / she / it', LIL)], [('has → ’s', TXT)], [('hasn’t', TXT)]], size=18)
notes(s, 'Формула: have/has + V3. he/she/it → has. Короткі відповіді: Yes, I have / No, I haven’t (без V3!).\n'
         'Попросіть учнів сказати 1 речення «+» і 1 «−» про себе.')

# 5 ever & never
s = S['evernever']; base(s, 'STEP 3 · EVER & NEVER', 'ever = in your life · never = not ever', 'Place: have / has + ever / never + V3', 'evernever')
card(s, 0.5, 2.3, 6.0, 2.2, fill=PANEL2, line=LIL, lw=2,
     t=[[('EVER', LIL)], [('Questions', MUTED)], [('Have you ', TXT), ('ever', GOLD), (' met a famous person?', TXT)],
        [('Has he ', TXT), ('ever', GOLD), (' ridden a roller coaster?', TXT)]], size=19)
card(s, 6.8, 2.3, 6.0, 2.2, fill=PANEL2, line=GOLD, lw=2,
     t=[[('NEVER', GOLD)], [('Positive verb!', MUTED)], [('I’ve ', TXT), ('never', GOLD), (' been to Japan.', TXT)],
        [('She’s ', TXT), ('never', GOLD), (' eaten sushi.', TXT)]], size=19)
card(s, 0.5, 4.75, 6.0, 1.5, fill=PANEL, line=RED, lw=2,
     t=[[('✗ ', RED), ('I haven’t never been to Japan.', TXT)], [('✓ ', GREEN), ('I’ve never been to Japan.', TXT)]], size=19)
card(s, 6.8, 4.75, 6.0, 1.5, fill=PANEL, line=LINE,
     t=[[('go → ', TXT), ('been', GOLD), (' (been there and back)', MUTED)], [('I’ve never ', TXT), ('been', GOLD), (' scuba diving.', TXT)]], size=19)
notes(s, 'never вже містить «ні» → дієслово стверджувальне: I’ve never…, не «I haven’t never».\n'
         'ever — переважно в питаннях: Have you ever…? Про досвід з go використовуємо been: I’ve been to Paris.')

# 6-7 V3
V3 = [('be', 'been'), ('do', 'done'), ('see', 'seen'), ('eat', 'eaten'), ('win', 'won'), ('ride', 'ridden'),
      ('break', 'broken'), ('fly', 'flown'), ('swim', 'swum'), ('take', 'taken'), ('write', 'written'), ('fall', 'fallen')]
for key, ans in [('v3', False), ('v3_a', True)]:
    s = S[key]; base(s, 'BOSS LEVEL · 2 MIN', 'V3 fast round', 'Teams take turns. Correct V3 = 1 point.' if not ans else 'Check! Which ones were tricky?', key)
    for i, (v, p) in enumerate(V3):
        x = 0.5 + (i % 4) * 3.12; y = 2.3 + (i // 4) * 1.5
        card(s, x, y, 2.85, 1.25)
        label(s, x + 0.1, y + 0.1, 2.65, 0.5, v, size=24)
        label(s, x + 0.1, y + 0.62, 2.65, 0.5, p if ans else '?', size=24, color=GOLD if ans else MUTED)
    if not ans: btn(s, 10.3, 6.35, 2.55, 'ANSWERS  ›', S['v3_a'])
    notes(s, 'Неправильні дієслова: учитель називає інфінітив, команда — V3. Бонус: речення з Have you ever + V3?')

# 8-13 + lie quiz
Q = {
    'q1': ('ROUND 1', 'I ___ a horror film alone at night.', ['haven’t never watched', 'have never watched', 'has never watched'], 1,
           'I have never watched a horror film alone at night.', 'never + positive verb: have never + V3.'),
    'q2': ('ROUND 2', '___ you ever ___ sushi?', ['Did … eaten', 'Have … ate', 'Have … eaten'], 2,
           'Have you ever eaten sushi?', 'Have + you + ever + V3 (eat → eaten).'),
    'q3': ('ROUND 3', 'My sister ___ to a K-pop concert.', ['has been', 'have been', 'has went'], 0,
           'My sister has been to a K-pop concert.', 'she → has + V3 (go → been).'),
    'q4': ('ROUND 4', '“Have you ever beaten your dad at EA FC?”  “Yes, I ___ !”', ['did', 'have', 'beaten'], 1,
           'Yes, I have!', 'Short answer: Yes, I have. / No, I haven’t.'),
    'q5': ('ROUND 5', 'I ___ Wednesday on Netflix last weekend.', ['watched', 'have watched', 'have watch'], 0,
           'I watched Wednesday on Netflix last weekend.', 'last weekend = WHEN → Past Simple!'),
    'q6': ('ROUND 6', 'My brother ___ his phone screen three times!', ['has broke', 'have broken', 'has broken'], 2,
           'My brother has broken his phone screen three times!', 'he → has + V3 (break → broken).'),
    'q7': ('BONUS · LINGO’S LIE', 'Lingo the cat says… Which one is the LIE?',
           ['I’ve been to space.', 'I’ve never eaten fish.', 'I’ve won a gaming tournament.'], 1,
           'LIE: “I’ve never eaten fish.” Lingo LOVES fish!', 'Now your turn: 2 truths + 1 lie about you!'),
}
NEXT = {'q1': 'q2', 'q2': 'q3', 'q3': 'q4', 'q4': 'q5', 'q5': 'q6', 'q6': 'fix', 'q7': 'cheat'}
for k, (tag, sent, opts, ok, full, why) in Q.items():
    s = S[k]
    if k == 'q7':
        base(s, tag + ' · 10 POINTS', 'Two truths and a lie', 'Click the sentence that is NOT true.', k)
        card(s, 0.5, 2.3, 8.6, 1.0, fill=PANEL2, line=LIL, t=sent, size=24)
        for i, o in enumerate(opts):
            tgt = S['yes_' + k] if i == ok else S['no_' + k]
            card(s, 0.5, 3.55 + i * 1.05, 8.6, 0.88, fill=PANEL, line=GOLD, t=o, target=tgt, size=22, lw=2)
        pic(s, 'cat', 9.6, 1.9, h=5.0)
    else:
        base(s, tag + ' · 10 POINTS', 'Choose the correct answer', 'Click your answer. Correct = 10 points for your team.', k)
        card(s, 0.5, 2.35, 12.3, 1.55, fill=PANEL2, line=LIL, t=sent, size=30)
        for i, o in enumerate(opts):
            tgt = S['yes_' + k] if i == ok else S['no_' + k]
            card(s, 0.5 + i * 4.18, 4.4, 3.95, 1.15, fill=PANEL, line=GOLD, t=o, target=tgt, size=23, lw=2)
        pic(s, 'think', 11.75, 5.75, 1.05, 1.05)
    notes(s, 'Команда радиться 10 секунд, потім учень натискає відповідь. Правильно — 10 балів. Неправильно — хід іншої команди.')
    y = S['yes_' + k]; base(y, 'CORRECT · +10', 'Yes! Well done!', None, 'yes_' + k)
    card(y, 0.5, 2.1, 9.6, 1.5, fill=PANEL2, line=GREEN, lw=2.5, t=full, size=28)
    card(y, 0.5, 3.85, 9.6, 0.9, fill=PANEL, line=None, t=why, size=20, color=GOLD)
    pic(y, 'trophy', 10.6, 2.0, 2.2, 2.2)
    btn(y, 9.9, 6.2, 2.9, 'NEXT  ›', S[NEXT[k]], fill=GREEN)
    notes(y, 'Попросіть учня пояснити правило своїми словами. +10 балів.')
    n = S['no_' + k]; base(n, 'NOT QUITE', 'Try again!', None, 'no_' + k)
    card(n, 0.5, 2.1, 9.6, 1.2, fill=PANEL2, line=RED, lw=2.5, t='Hint: ' + (why if k != 'q7' else 'Think: what do cats love to eat?'), size=24)
    pic(n, 'think', 10.8, 1.9, 1.9, 1.9)
    btn(n, 0.5, 6.2, 3.3, '‹  TRY AGAIN', S[k], fill=RED)
    notes(n, 'Право відповіді переходить до іншої команди.')

# 14-15 fix the mistakes
FIX = [('I have never ate sushi.', 'I have never eaten sushi.'),
       ('She haven’t seen the new Spider-Man film.', 'She hasn’t seen the new Spider-Man film.'),
       ('I haven’t never played Roblox.', 'I’ve never played Roblox.'),
       ('I have seen that video yesterday.', 'I saw that video yesterday.')]
for key, ans in [('fix', False), ('fix_a', True)]:
    s = S[key]; base(s, 'EDITOR MODE · 2 MIN', 'Fix the mistakes', 'One mistake in each sentence. Correct = 10 points.' if not ans else 'Corrected', key)
    for i, (bad, good) in enumerate(FIX):
        yy = 2.3 + i * 1.12
        card(s, 0.5, yy, 6.0, 0.95, fill=PANEL, line=RED, t=bad, size=18, align=PP_ALIGN.LEFT)
        card(s, 6.75, yy, 6.05, 0.95, fill=PANEL2 if ans else BG, line=GREEN if ans else LINE, t=good if ans else '?',
             size=18, color=GREEN if ans else MUTED, align=PP_ALIGN.LEFT if ans else PP_ALIGN.CENTER)
    if not ans: btn(s, 10.3, 6.4, 2.5, 'CHECK  ›', S['fix_a'])
    notes(s, 'Типові помилки: V2 замість V3, have/has, подвійне заперечення, Present Perfect з «yesterday».')

# 16 bingo / find someone who
s = S['bingo']; base(s, 'SPEAKING · 3 MIN', 'Find someone who has…', 'Ask: “Have you ever…?”  Yes? → ask more: “When did you…?”', 'bingo')
BINGO = [('coaster', 'ridden a really scary roller coaster'), ('star', 'met a famous person'), ('fire', 'gone viral online'),
         ('sleep', 'stayed up all night'), ('plane', 'flown on a plane'), ('boba', 'tried bubble tea'),
         ('ghost', 'watched an anime series'), ('headph', 'sung karaoke'), ('broken', 'forgotten a friend’s birthday')]
for i, (ic, t) in enumerate(BINGO):
    x = 0.5 + (i % 3) * 3.0; y = 2.25 + (i // 3) * 1.5
    card(s, x, y, 2.8, 1.32)
    pic(s, ic, x + 0.12, y + 0.26, 0.8, 0.8)
    label(s, x + 0.95, y + 0.08, 1.8, 1.16, t, size=14, align=PP_ALIGN.LEFT)
card(s, 9.6, 2.25, 3.2, 4.3, fill=PANEL2, line=GOLD, lw=2,
     t=[[('A: ', GOLD), ('Have you ever flown on a plane?', TXT)], [('B: ', LIL), ('Yes, I have.', TXT)],
        [('A: ', GOLD), ('When did you fly?', TXT)], [('B: ', LIL), ('Last summer. I flew to …', TXT)], [('', TXT)],
        [('Present Perfect → Past Simple', MUTED)]], size=16, align=PP_ALIGN.LEFT)
notes(s, 'Онлайн: учні по черзі ставлять питання одне одному. Офлайн: ходять по класу.\n'
         'Мета — 3 «Yes» за 2 хвилини + одне уточнення в Past Simple. Потім звіт: Anna has flown on a plane. She flew to Spain last summer.')

# 17 cheat sheet
s = S['cheat']; base(s, 'CHEAT SHEET', 'Present Perfect in 30 seconds', None, 'cheat')
CH = [('USE', GOLD, 'Life experience.\nNo time mentioned.\nI’ve tried sushi.'),
      ('FORM', LIL, 'have / has + V3\nhaven’t / hasn’t + V3\nHave you … ? Has she … ?'),
      ('EVER / NEVER', OLIVE, 'Have you ever …?\nI’ve never … (no “not”!)\ngo → been'),
      ('VS PAST SIMPLE', 'FFFFFF', 'When? → Past Simple\nyesterday, last week,\nin 2025, two days ago')]
for i, (h, c, t) in enumerate(CH):
    x = 0.5 + i * 3.12
    card(s, x, 1.9, 2.9, 0.62, fill=c, line=None, t=h, size=16, color=INK)
    card(s, x, 2.65, 2.9, 3.6, fill=PANEL, line=None, t=t, size=18, bold=False, anchor=MSO_ANCHOR.TOP)
btn(s, 10.3, 6.4, 2.5, 'FINISH  ›', S['end'])
notes(s, 'Підсумок: учні закривають очі, ви ставите 4 питання: Коли вживаємо? Формула? Де never? Що з yesterday?')

# 18 end
s = S['end']; bgonly(s)
logo(s, 0.8, 0.6, big=True)
label(s, 0.75, 2.1, 8.0, 1.2, 'And the winner is…', font=PF, size=54, align=PP_ALIGN.LEFT)
card(s, 0.8, 3.65, 3.3, 0.9, fill=PANEL, line=GOLD, t=[[('TEAM A   ', GOLD), ('__', TXT)]], size=22)
card(s, 4.35, 3.65, 3.3, 0.9, fill=PANEL, line=LIL, t=[[('TEAM B   ', LIL), ('__', TXT)]], size=22)
label(s, 0.8, 4.85, 7.6, 0.95, 'Homework idea: write 2 things you’ve done and 1 you’ve never done — one is a lie!',
      size=19, bold=False, color=MUTED, align=PP_ALIGN.LEFT)
pic(s, 'coin', 6.6, 1.4, 0.9, 0.9)
pic(s, 'cat', 8.9, 1.2, h=5.9)
btn(s, 0.8, 6.1, 2.6, '‹  START', S['title'], fill=LIL)
notes(s, 'Підрахуйте бали, переможцям — Lingo Coins. На наступному уроці — «Two truths and a lie» з домашніх речень.')

prs.save(OUT)
print('saved', len(ORDER), 'slides')
