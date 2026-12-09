"""Gateway B1+ (Gateway 4) Unit 1 — Review Challenge (~30 min): warm-up, speaking, quick recap of all words and
grammar rules, word check, grammar check, final test. Bright colourful theme on the lingo_show engine."""
import os
import random
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lingo_show import B, R, end_slide, page, quiz  # noqa: E402

OUT = R + '2026-12-09_gateway4-u1-review-test_B1plus/'
S = []

BRIGHT = r"""
:root{color-scheme:light;--bg:#2B1B5A;--set:#FFFBF2;--pan:#FFFFFF;--pan2:#F4EEFF;--line:#DCD3F0;--ink:#1B2350;--mut:#5B6385;--lil:#7C5AA1;--gold:#FFB703;--oli:#B9CB6E;--grn:#2DB56B;--red:#E5484D;--navy:#152547;--acc:#7C5AA1}
#stage{background-color:#FFFBF2;background-image:linear-gradient(90deg,#F0544F 0 20%,#FFB703 20% 40%,#1FA971 40% 60%,#2F80ED 60% 80%,#8E5CF7 80%),radial-gradient(#E9E0F8 1.6px,transparent 1.8px);background-size:100% 8px,28px 28px;background-repeat:no-repeat,repeat;border-bottom:8px solid var(--acc)}
.sec-warm{--acc:#F0544F}.sec-speak{--acc:#F28C28}.sec-recap{--acc:#2F80ED}.sec-words{--acc:#1FA971}.sec-gram{--acc:#8E5CF7}.sec-final{--acc:#E0457B}
.tag{background:var(--acc);color:#fff}
.slide h2{color:var(--ink)}
.card{box-shadow:0 3px 0 #E6DEF7}
.hi{background:#fff;border:2px solid var(--acc)}
.team{background:#fff}.team .mini{background:#F1EBFF}
.nb{background:#fff;color:var(--ink)}
.bar{background:#EEE7FA}.bar i{background:linear-gradient(90deg,#F0544F,#FFB703,#1FA971,#2F80ED,#8E5CF7)}
.k{color:#C2410C}.gr{color:#15803D}.r{color:#DC2626}.l{color:var(--lil)}
.blank{border-bottom-color:var(--acc);color:var(--acc)}
.flip .a{color:var(--acc)}.flip.open{border-color:var(--acc);background:#fff}
.opt{background:#fff;border-color:var(--acc)}.opt:hover{background:#F7F3FF}
.opt.ok,.opt.ok:hover{background:var(--grn);border-color:var(--grn);color:#fff}.fb.y{color:#15803D}.fb.n{color:#DC2626}
.mt{background:#fff}.mt:hover{background:#F7F3FF}.mt.sel{background:#FFF1C9;border-color:var(--gold)}.mt.ok,.mt.ok:hover{background:var(--grn);border-color:var(--grn);color:#fff}
.ex:hover{background:#F4EEFF}
.note{background:#FFFFFFf7;border-color:var(--acc);color:var(--ink)}
.ua{color:#7C5AA1}
.spk{background:#F1EBFF}
.fix .good{color:var(--mut)}.fix.open .good{color:#15803D;border-color:var(--grn);background:#F0FBF4}
.spinout{color:var(--acc)}
.chip{display:inline-block;border-radius:9px;padding:4px 11px;margin:4px 4px 0 0;font-weight:800;font-size:21px;border:1.5px solid #0000001a;color:var(--navy);cursor:pointer}
.chip:hover{filter:brightness(.95)}
.c1{background:#FFE1E0}.c2b{background:#FFE9C7}.c3b{background:#D7F5E6}.c4b{background:#DCEBFF}.c5{background:#EBE2FF}.c6{background:#FFDDEB}
.box{border-radius:16px;padding:14px 18px;color:var(--navy)}
.box h4{margin:0 0 6px;font-size:15px;letter-spacing:.06em}
.road{display:flex;gap:8px;flex-wrap:wrap}
.road span{border-radius:999px;padding:6px 14px;font-weight:800;color:#fff;font-size:16px}
"""


def chips(words, cls):
    return ''.join(f'<span class="chip {cls}" data-say="{w}">{w}</span>' for w in words)


def ex(text, say):
    return f'<span class="ex" data-say="{say}">{text}</span>'


def flips(pairs, cols=4, cls='sm'):
    cells = ''.join(f'<div class="card flip {cls}"><div class="v">{a}</div><div class="q">?</div><div class="a">{b}</div></div>' for a, b in pairs)
    return (f'<div class="g" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cells}</div>'
            '<div class="row" style="margin-top:14px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>')


def qslide(cls, qid, tag, sent, opts, ok, fill, why, hint, say, note, c='c3'):
    S.append({'cls': cls, 'tag': tag, 'title': 'Choose the correct answer', 'sub': 'Choose the team at the top, then click the answer.',
              'html': quiz(qid, sent, opts, ok, fill, why, hint, say, c),
              'notes': 'Команда радиться 10 секунд. Правильно — +10 автоматично, неправильно — хід іншої команди.\n' + note})


# 1 ---------- TITLE
S.append({'html': '''<div style="position:absolute;inset:0">
 <div class="tag" style="display:inline-block;background:#8E5CF7">GATEWAY B1+ · UNIT 1 · REVIEW</div>
 <div style="font:800 84px/1.02 'Playfair Display',Georgia,serif;margin-top:20px;letter-spacing:-.02em">Unit 1<br>Review Challenge</div>
 <div class="m" style="font-size:22px;margin-top:12px">Appearance · Synonyms · Present Simple &amp; Present Continuous</div>
 <div class="road" style="margin-top:22px;max-width:700px"><span style="background:#F0544F">1 Warm-up</span><span style="background:#F28C28">2 Speaking</span><span style="background:#2F80ED">3 Quick recap</span><span style="background:#1FA971">4 Word check</span><span style="background:#8E5CF7">5 Grammar check</span><span style="background:#E0457B">6 Final test</span></div>
 <div class="row" style="margin-top:30px;gap:16px"><button class="nb go" data-go="1" style="height:58px;font-size:22px;padding:0 30px">Start ›</button><button class="nb" data-reset>New game: 0 : 0</button></div>
 <div class="m" style="margin-top:18px;font-size:16px;max-width:640px">Click a team at the top to choose who answers. Correct answer = +10 points automatically. Wrong answer = the other team’s turn.</div>
 <img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:10px;bottom:-10px;height:540px">
</div>''', 'notes': 'Урок-повторення ≈ 30 хв: warm-up 3 · speaking 5 · нагадування 6 · перевірка слів 7 · перевірка граматики 6 · фінальний тест 4.\nКоманди A і B (якщо учень один — Team A = учень, Team B = вчитель). Правильна відповідь у квізі сама додає +10, неправильна передає хід. Бали можна правити − / +. ← → гортають слайди, F — повний екран.'})

# 2 ---------- WARM-UP: quick-fire
QF = ['What’s your best friend like? Use 3 adjectives.', 'Who do you look like in your family?', 'Describe your hair: length → style → colour.',
      'What do you usually do on Saturday mornings?', 'What are you doing these days that is new for you?', 'Who in your family has an annoying habit? “He’s always …-ing!”']
S.append({'cls': 'sec-warm', 'tag': 'WARM-UP · QUICK-FIRE · 2 MIN', 'title': 'Quick-fire questions', 'sub': 'Choose a card, open it and answer fast. Full sentences!',
          'html': flips([(f'Card {i + 1}', q) for i, q in enumerate(QF)], cols=3, cls=''),
          'notes': 'Швидкі питання: по 15–20 секунд на відповідь. Картки вже «підігрівають» усе з юніту: характер, зовнішність, Simple vs Continuous, always + -ing.'})

# 3 ---------- WARM-UP: personality spin
PERS = ['bossy', 'patient', 'talkative', 'arrogant', 'reliable', 'outgoing', 'determined', 'cheerful', 'shy', 'generous', 'hard-working', 'easy-going', 'sensitive', 'confident', 'lively', 'serious']
S.append({'cls': 'sec-warm', 'tag': 'WARM-UP · PERSONALITY · 1 MIN', 'title': 'Spin a personality', 'sub': 'Name a person (real or a character) who is like this. Say why.',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:22px">'
                  '<div class="card hi" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;height:320px">'
                  '<div class="spinout">ready?</div>'
                  f'<button class="nb go" data-spin="{"|".join(PERS)}" style="height:56px;font-size:22px;padding:0 34px">Spin</button></div>'
                  '<div class="card" style="font-size:21px;line-height:1.7"><b class="k">Say it!</b><br>… is really … because he / she always …<br>I’m not very … — I usually …'
                  '<div class="ua" style="margin-top:10px">Назви людину з такою рисою і поясни чому.</div></div></div>',
          'notes': 'Personality — лише розминка (учні ці слова знають). Кнопка Spin обирає і вимовляє слово.'})

# 4 ---------- SPEAKING: talk for 30 seconds
TOP = ['my best friend', 'my mum or dad', 'my favourite singer', 'a cartoon character', 'myself', 'a famous footballer', 'my grandma or grandad', 'a teacher I like']
S.append({'cls': 'sec-speak', 'tag': 'SPEAKING · 2 MIN', 'title': 'Talk for 30 seconds', 'sub': 'Spin a topic. Talk about looks, personality, habits and what they’re doing these days.',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:22px">'
                  '<div class="card hi" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;height:330px">'
                  '<div class="spinout" style="font-size:52px;text-align:center">topic?</div>'
                  f'<button class="nb go" data-spin="{"|".join(TOP)}" style="height:52px;font-size:21px;padding:0 30px">Spin a topic</button>'
                  '<div class="row" style="gap:14px"><span class="clock" style="font-size:40px;font-weight:900;font-variant-numeric:tabular-nums">00:30</span><button class="nb go" data-timer="30">Start timer</button></div></div>'
                  '<div class="g" style="gap:10px;align-content:start">'
                  '<div class="box c6"><h4>LOOKS</h4>He’s / She’s … · He’s got … hair.</div>'
                  '<div class="box c2b"><h4>PERSONALITY</h4>He / She seems … · People say he’s …</div>'
                  '<div class="box c3b"><h4>HABITS</h4>He usually … · She never …</div>'
                  '<div class="box c4b"><h4>THESE DAYS</h4>At the moment he’s … · This month she’s …</div></div></div>',
          'notes': '30 секунд на учня. Інша команда рахує: скільки слів з юніту прозвучало (кожне = +10 кнопкою +).\nТаймер: Start / Pause; щоб знову з 0:30 — перейдіть на інший слайд і назад.'})

# 5 ---------- SPEAKING: describe & guess
S.append({'cls': 'sec-speak', 'tag': 'SPEAKING · DESCRIBE &amp; GUESS · 3 MIN', 'title': 'Who is it?', 'sub': 'Think of someone everyone knows. Describe them — don’t say the name! The others guess.',
          'html': '<div class="g c3" style="gap:14px">'
                  '<div class="box c6" style="font-size:19px;line-height:1.6"><h4>1 · LOOKS</h4>He’s tall and well-built.<br>She’s got long curly fair hair.<br>He’s got a short dark beard.</div>'
                  '<div class="box c5" style="font-size:19px;line-height:1.6"><h4>2 · PERSONALITY</h4>She seems calm and bright.<br>He’s very sociable.<br>People think she’s gorgeous.</div>'
                  '<div class="box c4b" style="font-size:19px;line-height:1.6"><h4>3 · SIMPLE vs CONTINUOUS</h4>He usually wears a cap.<br>These days she’s working on a new film.<br>He’s always joking!</div></div>'
                  '<div class="row" style="margin-top:20px;gap:16px"><span class="clock" style="font-size:44px;font-weight:900;font-variant-numeric:tabular-nums">01:00</span><button class="nb go" data-timer="60">Start timer</button>'
                  '<span class="m" style="font-size:17px">Guess in 1 minute = +10 for both teams!</span></div>',
          'notes': 'Учень описує відому людину / персонажа / однокласника: зовнішність → характер → що зазвичай робить і що робить зараз. Інша команда вгадує.'})

# 6 ---------- RECAP: appearance words
S.append({'cls': 'sec-recap', 'tag': 'QUICK RECAP · WORDS 1 · 2 MIN', 'title': 'All the appearance words', 'sub': 'Read them fast. Click a word to hear it. Which ones do you forget?',
          'html': '<div class="g c2" style="gap:12px">'
                  f'<div class="box c1"><h4>BUILD &amp; HEIGHT</h4>{chips(["stocky", "strong", "thin", "well-built", "tall", "medium-height", "short"], "c1")}</div>'
                  f'<div class="box c2b"><h4>HAIR: COLOUR &amp; STYLE</h4>{chips(["dark", "fair", "blonde", "straight", "wavy", "curly", "spiky"], "c2b")} <span class="m" style="font-size:15px">+ He’s <b>bald</b>.</span></div>'
                  f'<div class="box c3b"><h4>HAIR LENGTH · FACE</h4>{chips(["long", "medium-length", "short", "beard", "moustache"], "c3b")}</div>'
                  f'<div class="box c4b"><h4>GENERAL: ordinary → wow!</h4>{chips(["plain", "cute", "pretty", "attractive", "good-looking", "gorgeous"], "c4b")}</div></div>'
                  '<div class="box c5" style="margin-top:12px;font-size:20px"><b>ORDER:</b> length → style → colour + hair · '
                  + ex('She’s got <b>long straight dark</b> hair.', 'She has got long straight dark hair.') + ' · ' + ex('He’s got a <b>short grey</b> beard.', 'He has got a short grey beard.')
                  + '<div class="ua">bald — про людину: He’s bald (не “bald hair”).</div></div>',
          'notes': 'Швидке нагадування: учні читають слова хором по групах, клік — озвучка. Питання: Яке слово ви найчастіше забуваєте?'})

# 7 ---------- RECAP: synonyms
SYN = [('beautiful', 'gorgeous'), ('handsome', 'good-looking'), ('slim', 'thin'), ('elderly', 'old'), ('bright', 'clever'), ('intelligent', 'clever'),
       ('childish', 'immature'), ('calm', 'relaxed'), ('relaxed', 'easy-going'), ('glad', 'happy'), ('sociable', 'outgoing'), ('difficult', 'hard')]
CARE = [('handsome / pretty', 'a handsome man · a pretty girl'), ('slim / thin', 'slim = compliment · thin can sound negative'),
        ('elderly / old', 'an elderly lady (polite) · an old phone ✗ an elderly phone'), ('glad / happy', 'I’m glad you came. · ✗ a glad girl → a happy girl'),
        ('childish / immature', 'both negative: “like a little kid”')]
S.append({'cls': 'sec-recap', 'tag': 'QUICK RECAP · WORDS 2 · 1 MIN', 'title': 'Synonyms ≈ and “be careful!”', 'sub': 'Similar meaning… but not always the same use.',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:14px">'
                  '<div class="box c3b"><h4>SYNONYMS ≈</h4><div class="g c2" style="gap:12px 10px">'
                  + ''.join(f'<div style="font-size:21px;font-weight:800">{ex(a, a)} <span class="m">≈</span> {ex(b, b)}</div>' for a, b in SYN) + '</div></div>'
                  '<div class="box c6"><h4>BE CAREFUL!</h4>'
                  + ''.join(f'<div style="font-size:20px;margin-top:12px;line-height:1.35"><span class="pill gold" style="padding:1px 8px;font-size:17px">{a}</span> {b}</div>' for a, b in CARE) + '</div></div>',
          'notes': 'Часткові синоніми: схоже значення, але різне вживання (handsome — про чоловіків, glad — не перед іменником, elderly — лише про людей і ввічливо).'})

# 8 ---------- RECAP: Simple vs Continuous
S.append({'cls': 'sec-recap', 'tag': 'QUICK RECAP · GRAMMAR 1 · 2 MIN', 'title': 'Present Simple vs Present Continuous', 'sub': 'Forms, uses and time words — click an example to hear it.',
          'html': '<div class="g c2" style="gap:14px">'
                  '<div class="box c2b" style="font-size:20px;line-height:1.75"><h4>PRESENT SIMPLE</h4>'
                  '<b>+</b> I play · she play<b class="k">s</b> &nbsp; <b>−</b> I <b class="k">don’t</b> play · he <b class="k">doesn’t</b> play &nbsp; <b>?</b> <b class="k">Do</b> you…? <b class="k">Does</b> she…?<br>'
                  '✔ habits &amp; routines: ' + ex('I go to the gym on Mondays.', 'I go to the gym on Mondays.') + '<br>'
                  '✔ always / generally true: ' + ex('A lot of teens play games.', 'A lot of teens play games.') + '<br>'
                  '✔ facts: ' + ex('Cats sleep a lot.', 'Cats sleep a lot.') + '<br>'
                  '<span class="m">always · usually · often · every day · on Mondays · twice a week</span></div>'
                  '<div class="box c4b" style="font-size:20px;line-height:1.75"><h4>PRESENT CONTINUOUS</h4>'
                  '<b>am / is / are + verb-ing</b> &nbsp; <b>−</b> isn’t / aren’t &nbsp; <b>?</b> <b class="k">Are</b> you…ing?<br>'
                  '✔ now / around now: ' + ex('I’m doing a test.', 'I am doing a test.') + '<br>'
                  '✔ temporary: ' + ex('Dad’s working from home this month.', 'Dad is working from home this month.') + '<br>'
                  '✔ changing: ' + ex('My English is getting better!', 'My English is getting better!') + '<br>'
                  '✔ annoying habit: ' + ex('She’s always taking my hoodies!', 'She is always taking my hoodies!') + '<br>'
                  '<span class="m">now · at the moment · currently · today · this week · these days</span></div></div>',
          'notes': 'Правила за Grammar reference підручника. Попросіть учня до кожного «✔» дати свій приклад (по черзі команди, +10 за правильний).'})

# 9 ---------- RECAP: frequency + state verbs
S.append({'cls': 'sec-recap', 'tag': 'QUICK RECAP · GRAMMAR 2 · 1 MIN', 'title': 'Word order &amp; state verbs', 'sub': 'Two rules people often forget!',
          'html': '<div class="g c2" style="gap:14px">'
                  '<div class="box c5" style="font-size:21px;line-height:1.9"><h4>HOW OFTEN? WHERE?</h4>'
                  'AFTER <b>be</b>: ' + ex('She’s <b class=k>never</b> late.', 'She is never late.') + '<br>'
                  'BEFORE the main verb: ' + ex('They <b class=k>rarely</b> eat out.', 'They rarely eat out.') + '<br>'
                  'after don’t / doesn’t: ' + ex('We don’t <b class=k>usually</b> wear a uniform.', 'We don’t usually wear a uniform.') + '<br>'
                  'expressions at the END: ' + ex('I check my phone <b class=k>ten times a day</b>.', 'I check my phone ten times a day.') + '</div>'
                  '<div class="box c1" style="font-size:20px;line-height:1.65"><h4>STATE VERBS → NO -ing</h4>'
                  '<b>feeling:</b> like, love, hate, want, prefer, need<br><b>thinking:</b> know, understand, believe, remember, mean<br>'
                  '<b>senses:</b> seem, look (= seem), sound, hear, smell<br><b>possession:</b> have (got), own, belong<br>'
                  '<span class="r">✗</span> I’m knowing → <span class="gr">✓</span> I know<br>'
                  '<b>BOTH:</b> I <b>have</b> a cat / We’re <b>having</b> lunch · I <b>think</b> it’s cool / I’m <b>thinking</b> about it</div></div>',
          'notes': 'Нагадування двох «пасток»: місце прислівника частотності й дієслова стану. Після цього — перевірка.'})

# 10 ---------- WORD CHECK: definitions
DEFS = [('with lots of small curls', 'curly'), ('hair on a man’s chin and cheeks', 'beard'), ('light-coloured hair or skin', 'fair'),
        ('big and strong, with a lot of muscle', 'well-built'), ('pretty and sweet, like a puppy', 'cute'), ('a polite word for old (about people)', 'elderly'),
        ('quick to learn and understand', 'bright'), ('short and standing up in sharp points', 'spiky')]
S.append({'cls': 'sec-words', 'tag': 'WORD CHECK · 1 · 2 MIN', 'title': 'Definition → word', 'sub': 'Teams take turns: say the word, then click to check. Correct = +10 (the + button).',
          'html': flips(DEFS, cols=4),
          'notes': 'Учитель читає дефініцію, команда називає слово. Бонус +10: вжити слово в реченні.'})

# 11 ---------- WORD CHECK: synonym pairs
PAIRS = [('handsome', 'good-looking'), ('beautiful', 'gorgeous'), ('intelligent', 'clever'), ('relaxed', 'easy-going'),
         ('happy', 'cheerful'), ('difficult', 'hard'), ('childish', 'immature'), ('slim', 'thin')]
tiles = [(w, k) for k, p in enumerate(PAIRS) for w in p]
random.Random(11).shuffle(tiles)
S.append({'cls': 'sec-words', 'tag': 'WORD CHECK · 2 · SYNONYM PAIRS · 2 MIN', 'title': 'Find the pairs', 'sub': 'Click two words with a similar meaning. A pair = +10. Wrong = the other team’s turn.',
          'html': '<div class="match" id="m1">' + ''.join(f'<button class="mt" data-m="{k}">{w}</button>' for w, k in tiles) + '</div>',
          'notes': 'Пари: handsome–good-looking, beautiful–gorgeous, intelligent–clever, relaxed–easy-going, happy–cheerful, difficult–hard, childish–immature, slim–thin.'})

# 12-16 ---------- WORD CHECK: quiz rounds
WQ = [('w1', 'My grandpa hasn’t got any hair. He’s ' + B() + '.', ['fair', 'bald', 'plain'], 1, 'bald', 'bald = with little or no hair on the head.', 'No hair at all…', 'My grandpa has not got any hair. He is bald.', 'bald — про людину.'),
      ('w2', 'She’s got ' + B() + ' hair.', ['curly long blonde', 'long curly blonde', 'blonde long curly'], 1, 'long curly blonde', 'length → style → colour + hair', 'Start with the length.', 'She has got long curly blonde hair.', 'Порядок: довжина → форма → колір.'),
      ('w3', 'What a ' + B() + ' baby! Look at her little nose!', ['cute', 'elderly', 'well-built'], 0, 'cute', 'cute = pretty and sweet (babies, pets).', 'Babies and puppies are…', 'What a cute baby!', 'cute — про малюків і тварин.'),
      ('w4', 'He’s tall and very ' + B() + ' — he looks like a film star.', ['pretty', 'handsome', 'plain'], 1, 'handsome', 'handsome — usually about men; pretty — about girls.', 'Which word is usually for men?', 'He is tall and very handsome.', 'handsome vs pretty.'),
      ('w5', 'That’s a really ' + B() + ' phone — it’s from 2010!', ['elderly', 'old'], 1, 'old', 'elderly is only for people (and polite).', 'Is a phone a person?', 'That is a really old phone.', 'elderly — лише про людей.')]
for i, (qid, sent, opts, ok, fill, why, hint, say, n) in enumerate(WQ):
    qslide('sec-words', qid, f'WORD CHECK · ROUND {i + 1}/5 · 10 POINTS', sent, opts, ok, fill, why, hint, say, n, 'c2' if len(opts) == 2 else 'c3')

# 17-24 ---------- GRAMMAR CHECK: quiz rounds
GQ = [('g1', 'Look! It ' + B() + ' outside! Let’s build a snowman!', ['snows', 'is snowing', 'snow'], 1, 'is snowing', 'Look! → happening now → Present Continuous.', 'Look at “Look!”', 'Look! It is snowing outside!', 'Зараз → Continuous.'),
      ('g2', 'Water ' + B() + ' at 100°C.', ['boils', 'is boiling', 'boil'], 0, 'boils', 'A scientific fact → Present Simple.', 'Is it a fact?', 'Water boils at one hundred degrees.', 'Факт → Simple.'),
      ('g3', 'I ' + B() + ' this word. What does it mean?', ['’m not knowing', 'don’t know', 'doesn’t know'], 1, 'don’t know', 'know = a state verb → no -ing. I → don’t.', 'know is a state verb.', 'I do not know this word.', 'Дієслово стану.'),
      ('g4', 'My cousin ' + B() + ' in Poland this year — she’s an exchange student.', ['lives', 'is living', 'live'], 1, 'is living', 'A temporary situation → Present Continuous.', 'Only for this year…', 'My cousin is living in Poland this year.', 'Тимчасово → Continuous.'),
      ('g5', 'Which sentence is correct?', ['We go often to the cinema.', 'We often go to the cinema.', 'Often we go always to the cinema.'], 1, '', 'Adverb of frequency goes BEFORE the main verb.', 'Where do adverbs go with a main verb?', 'We often go to the cinema.', 'Перед основним дієсловом.'),
      ('g6', 'Ugh! You ' + B() + ' your phone during dinner!', ['are always checking', 'always check', 'check always'], 0, 'are always checking', 'always + Present Continuous = an annoying habit.', 'It’s annoying!', 'You are always checking your phone during dinner!', 'always + Continuous — дратує.'),
      ('g7', B('___') + ' she usually ' + B('___') + ' to school by bus?', ['Is … go', 'Does … go', 'Does … goes'], 1, '', 'Does + she + go (no -s after does).', 'After does — no -s.', 'Does she usually go to school by bus?', 'Питання Present Simple.'),
      ('g8', 'We ' + B() + ' pizza right now — do you want some?', ['have', 'are having', 'has'], 1, 'are having', 'have = eat here (an action) → -ing is OK.', 'have pizza = eat it.', 'We are having pizza right now.', 'have як дія.')]
for i, (qid, sent, opts, ok, fill, why, hint, say, n) in enumerate(GQ):
    qslide('sec-gram', qid, f'GRAMMAR CHECK · ROUND {i + 1}/8 · 10 POINTS', sent, opts, ok, fill, why, hint, say, n)

# 25 ---------- GRAMMAR CHECK: fix the mistake
FIX = [('She is having long dark hair.', 'She <b>has (got)</b> long dark hair.'), ('I am liking this song.', 'I <b>like</b> this song.'),
       ('He doesn’t wears glasses.', 'He doesn’t <b>wear</b> glasses.'), ('My brother plays usually football on Sundays.', 'My brother <b>usually plays</b> football on Sundays.'),
       ('Look! The cat sleeps on my bed.', 'Look! The cat <b>is sleeping</b> on my bed.')]
S.append({'cls': 'sec-gram', 'tag': 'GRAMMAR CHECK · FIX IT · 2 MIN', 'title': 'Find and fix the mistake', 'sub': 'Teams take turns. Say the correct sentence, then click to check. Correct = +10.',
          'html': '<div class="g" style="gap:10px">' + ''.join(f'<div class="fix"><div class="card bad" style="font-size:20px;padding:10px 16px">{a}</div><div class="card good" style="font-size:20px;padding:10px 16px"><em>click to check</em><span>{b}</span></div></div>' for a, b in FIX)
                  + '</div><div class="row" style="margin-top:12px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>',
          'notes': 'Помилки: have (володіння) без -ing; like — дієслово стану; doesn’t + дієслово без -s; usually перед основним дієсловом; Look! → Continuous.'})

# 26 ---------- FINAL TEST
FT = [('1. A polite word for “old” (people)', 'elderly'), ('2. Hair that stands up in sharp points', 'spiky'),
      ('3. A synonym of “clever”', 'bright / intelligent'), ('4. Order: hair / wavy / short / brown', 'short wavy brown hair'),
      ('5. “a ___ girl”: glad or happy?', 'happy'), ('6. My mum ___ (work) in a hospital.', 'works'),
      ('7. Be quiet! The baby ___ (sleep).', 'is sleeping'), ('8. I ___ (not / believe) him.', 'don’t believe'),
      ('9. Order: always / is / she / cheerful', 'She is always cheerful.'), ('10. He ___ (always / lose) his keys! Grr!', 'is always losing')]
S.append({'cls': 'sec-final', 'tag': 'FINAL TEST · 4 MIN', 'title': 'Final test: 10 questions', 'sub': 'Write the answers in your notebook (online — in the chat). Then click to check. 1 point each.',
          'html': '<div class="g c2" style="gap:8px 16px">' + ''.join(f'<div class="fix" style="grid-template-columns:minmax(0,1.25fr) minmax(0,1fr)"><div class="card qq" style="font-size:17px;padding:8px 12px">{a}</div><div class="card good" style="font-size:17px;padding:8px 12px"><em>click</em><span>{b}</span></div></div>' for a, b in FT)
                  + '</div><div class="row" style="margin-top:12px;gap:14px;justify-content:flex-end"><span class="m" style="font-size:17px">9–10 ★★★ · 7–8 ★★ · 5–6 ★ · less — revise the recap slides!</span><button class="nb go" data-all>SHOW ANSWERS</button></div>',
          'notes': 'Фінальний тест: 4 хв на письмо, потім перевірка. 9–10 — Lingo Coin.\nЯкщо помилки в граматиці — поверніться до слайдів 8–9 (нагадування).'})

# 27 ---------- END
S.append(end_slide('Great revision! Winners get Lingo Coins. Homework: write 6 sentences about a family member — 2 about looks, 2 habits (Present Simple), 2 about these days (Present Continuous).'))

if __name__ == '__main__':
    os.makedirs(OUT + 'img', exist_ok=True)
    src = R + '2026-12-07_gateway4-u1-looks-present-tenses_B1plus/img/'
    for f in ('cat.webp', 'trophy.webp'):
        shutil.copy(src + f, OUT + 'img/' + f)
    open(OUT + 'index.html', 'w').write(page('Gateway Unit 1 Review', 'gw4-u1-review', S, BRIGHT))
    print(OUT, len(S), 'slides')
