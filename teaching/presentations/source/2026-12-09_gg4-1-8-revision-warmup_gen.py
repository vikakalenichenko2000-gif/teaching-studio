"""Go Getter 4 · Unit 1.8 Language Revision — warm-up revision deck (10–15 min), team game show, no speech.
Explains everything in 1.8 with NEW examples (the book exercises are done on the platform):
clothes & patterns, accessories, hair, personality opposites (un-/dis-), Past Simple, Past Continuous, when/while,
telling a story & reacting, -ed/-ing adjectives, /s/ vs /ʃ/, tricky spellings."""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lingo_show import B, R, end_slide, page, quiz, title_slide  # noqa: E402

OUT = R + '2026-12-09_gg4-1-8-revision-warmup_A2/'
S = []

# Lingo brand theme (shared/brand-guide.md): light lilac "notebook" ground, navy text, purple accent,
# gold for buttons/coins, olive ground for grammar slides. Overrides the engine's dark default for this deck only.
BRAND = r"""
:root{color-scheme:light;--bg:#D9CBF3;--set:#EEE6FB;--pan:#FFFFFF;--pan2:#F4EEFF;--line:#D6C8F0;--ink:#152547;--mut:#55607E;--lil:#7C5AA1;--gold:#EDC35F;--oli:#C4CBA7;--grn:#2E9E5B;--red:#D64545;--navy:#152547;--amb:#8F5E00}
#stage{background-color:#EEE6FB;background-image:linear-gradient(#E1D4F8 1px,transparent 1px),linear-gradient(90deg,#E1D4F8 1px,transparent 1px);background-size:32px 32px;border-bottom:8px solid #7C5AA1}
#stage:has(.slide.sec-gram:not([hidden])){background-color:#F1F3E8;background-image:linear-gradient(#DDE2CB 1px,transparent 1px),linear-gradient(90deg,#DDE2CB 1px,transparent 1px);border-bottom-color:#878C74}
.tag{background:#7C5AA1;color:#fff}
.sec-gram .tag{background:#C4CBA7;color:#152547}
.sec-gram .card,.sec-gram .box{border-color:#D3D9BC}
.card,.box{box-shadow:0 3px 0 #E1D4F8}
.sec-gram .card,.sec-gram .box{box-shadow:0 3px 0 #DDE2CB}
.team{background:#fff}.team .mini{background:#F1EBFF;color:#152547}
#ta .nm{color:var(--amb)}
.nb{background:#fff;color:#152547}.nb.go{background:#EDC35F;border-color:#EDC35F;color:#152547}
.bar{background:#E1D4F8}.bar i{background:#7C5AA1}
.note{background:#FFFFFFf7;border-color:#7C5AA1;color:#152547;box-shadow:0 6px 20px #15254722}
.k{color:var(--amb)}.l{color:#7C5AA1}.gr{color:#1E7F46}.r{color:#C23434}
.hi{background:#fff;border:2px solid #7C5AA1}
.blank{border-bottom-color:#7C5AA1;color:#7C5AA1}
.flip .a{color:#7C5AA1}.flip.open{border-color:#7C5AA1;background:#FBF8FF}
.opt{background:#fff;border-color:#7C5AA1}.opt:hover{background:#F4EEFF}
.opt.ok,.opt.ok:hover{background:var(--grn);border-color:var(--grn);color:#fff}.opt.bad{color:#C23434}
.fb.y{color:#1E7F46}.fb.n{color:#C23434}
.fix .good{color:var(--mut)}.fix.open .good{color:#1E7F46;border-color:var(--grn);background:#F0FBF4}
.pick.on{background:#FFF6DC}.mt:hover,.ex:hover{background:#F4EEFF}.mt.sel{background:#FFF1C9}
.toast{background:#EDC35F;color:#152547}
.ua{color:#7C5AA1}
"""

XCSS = BRAND + r"""
.sw{height:86px;border-radius:14px;border:2px solid var(--line)}
.sw-check{background:repeating-linear-gradient(0deg,#7C5AA199 0 14px,transparent 14px 28px),repeating-linear-gradient(90deg,#7C5AA199 0 14px,#FFFFFF 14px 28px)}
.sw-stripe{background:repeating-linear-gradient(90deg,#EDC35F 0 12px,#152547 12px 26px)}
.sw-spot{background:radial-gradient(circle,#7C5AA1 0 7px,transparent 8px) 0 0/30px 30px,#E1D4F8}
.box{background:var(--pan);border:1px solid var(--line);border-radius:16px;padding:14px 18px}
.box h4{margin:0 0 6px;font-size:14px;letter-spacing:.08em;color:var(--lil)}
.big{font-size:22px;line-height:1.6}
.tl{position:relative;height:120px;margin:6px 10px 0}
.tl .long{position:absolute;left:0;right:0;top:46px;height:26px;border-radius:13px;background:linear-gradient(90deg,#7C5AA133,#7C5AA1)}
.tl .long span{position:absolute;left:16px;top:-30px;color:var(--lil);font-weight:800;font-size:18px}
.tl .bolt{position:absolute;left:58%;top:20px;width:6px;height:78px;background:#D9A21E;border-radius:3px}
.tl .bolt span{position:absolute;left:14px;top:-6px;color:var(--amb);font-weight:800;font-size:18px;white-space:nowrap}
.ph{display:inline-block;background:var(--pan2);border:1px solid var(--line);border-radius:12px;padding:8px 14px;margin:5px 6px 0 0;font-weight:800;font-size:20px}
"""


def flips(pairs, cols=4, cls='sm', fs=None, minh=None):
    st = f' style="font-size:{fs}px"' if fs else ''
    mh = f' style="min-height:{minh}px"' if minh else ''
    cells = ''.join(f'<div class="card flip {cls}"{mh}><div class="v"{st}>{a}</div><div class="q">?</div><div class="a">{b}</div></div>' for a, b in pairs)
    return (f'<div class="g" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cells}</div>'
            '<div class="row" style="margin-top:14px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>')


def qs(qid, tag, sent, opts, ok, fill, why, hint, note):
    S.append({'tag': tag, 'title': 'Choose the correct answer', 'sub': 'Choose the team at the top, then click the answer.',
              'html': quiz(qid, sent, opts, ok, fill, why, hint, None, 'c3'),
              'notes': 'Команда радиться 10 секунд. Правильно — +10 автоматично, неправильно — хід іншої команди.\n' + note})


# 1 ---------- TITLE
t = title_slide('GO GETTER 4 · UNIT 1.8 · LANGUAGE REVISION', 'Unit 1<br>Revision Warm-up',
                'Clothes · Hair · Personality · Past Simple &amp; Past Continuous · Stories')
t['notes'] = ('10–15 хв перед вправами 1.8 на платформі. Тут лише пояснення й короткі перевірки на нових реченнях — вправи підручника діти роблять самі.\n'
              'Поділіть клас на 2 команди. Клік на команду вгорі — вона відповідає; правильна відповідь у раунді сама дає +10. ← → гортають слайди, F — повний екран.')
S.append(t)

# 2 ---------- WARM-UP
PH = ['I’m feeling excited.', 'I’m doing just fine.', 'Today is boring.', 'I’m doing great.', 'I was at home all day.', 'This day is the most awful of all.']
S.append({'tag': 'WARM-UP · 2 MIN', 'title': 'How are things?', 'sub': 'Choose a phrase that is true for you and say why. Use the past: “…because yesterday I…”',
          'html': '<div>' + ''.join(f'<span class="ph">{p}</span>' for p in PH) + '</div>'
                  '<div class="box" style="margin-top:20px"><h4>SPOT THE MISTAKE</h4>'
                  '<div class="fix" style="margin-top:6px"><div class="card bad" style="font-size:22px">This day is the most awful <b>from</b> all.</div>'
                  '<div class="card good" style="font-size:22px"><em>click to check</em><span>the most awful <b>of</b> all ✔</span></div></div></div>',
          'notes': 'Кожен учень обирає фразу й пояснює: «I’m feeling excited because yesterday I got a new phone.» — одразу розігріваємо Past Simple.\n'
                   'Помилка з картинки уроку: the most … of all (не from all).'})

# 3 ---------- CLOTHES & PATTERNS
S.append({'tag': 'VOCABULARY · CLOTHES', 'title': 'Patterns and opposites', 'sub': 'Describe what you are wearing today: pattern + clothes.',
          'html': '<div class="g c3" style="gap:14px">'
                  '<div class="box"><div class="sw sw-check"></div><div class="big"><b>checked</b> — a checked shirt</div><div class="ua">у клітинку</div></div>'
                  '<div class="box"><div class="sw sw-stripe"></div><div class="big"><b>striped</b> — a striped scarf</div><div class="ua">у смужку</div></div>'
                  '<div class="box"><div class="sw sw-spot"></div><div class="big"><b>spotted</b> — a spotted dress</div><div class="ua">у горошок</div></div></div>'
                  '<div class="g c2" style="gap:14px;margin-top:14px">'
                  '<div class="box big"><b class="k">baggy</b> ≠ <b class="k">tight</b> &nbsp;<span class="m">(baggy jeans · a tight T-shirt)</span><br><b class="k">smart</b> ≠ <b class="k">casual</b> &nbsp;<span class="m">(a party · the weekend)</span></div>'
                  '<div class="box big"><b class="k">socks</b> ≠ <b class="k">tights</b> &nbsp;<span class="m">(feet · legs + feet)</span><br><b class="k">sandals</b> ≠ <b class="k">boots</b> &nbsp;<span class="m">(summer · winter)</span></div></div>',
          'notes': 'checked / striped / spotted — прикметник стоїть перед річчю: a checked shirt.\nsmart — ошатний (весілля, ресторан), casual — повсякденний. baggy — широкий, tight — тісний.\n'
                   'Попросіть 2–3 учнів описати свій одяг: «I’m wearing baggy jeans and a striped jumper.»'})

# 4 ---------- ACCESSORIES
ACC = [('You wear it round your wrist.', 'a bracelet'), ('You wear them in your ears.', 'earrings'), ('You wear it on your finger.', 'a ring'),
       ('It holds up your trousers.', 'a belt'), ('A man wears it with a smart shirt.', 'a tie'), ('You wear it round your neck when it’s cold.', 'a scarf'),
       ('Jewellery round your neck.', 'a necklace'), ('You wear it over a T-shirt when it’s cool.', 'a jumper')]
S.append({'tag': 'VOCABULARY · ACCESSORIES', 'title': 'What is it?', 'sub': 'Read the clue, say the word, then click.',
          'html': flips(ACC, cols=4, fs=19, minh=130),
          'notes': 'Аксесуари з уроку: bracelet, necklace, earrings, belt, scarf, tie + jumper (диктант). Звертайте увагу на a / an / без артикля (earrings — множина).'})

# 5 ---------- HAIR
S.append({'tag': 'VOCABULARY · HAIR', 'title': 'Hairstyles', 'sub': 'Describe someone in your family: length → style → colour + hair.',
          'html': '<div class="g c3" style="gap:14px">'
                  '<div class="box big"><h4>1 · LENGTH</h4>long · medium-length · short</div>'
                  '<div class="box big"><h4>2 · STYLE</h4>straight · wavy · curly</div>'
                  '<div class="box big"><h4>3 · COLOUR</h4>blond · brown · dark · red<br><b class="k">dyed</b> <span class="m">= фарбоване</span></div></div>'
                  '<div class="box big" style="margin-top:14px;font-size:24px">My cousin’s got <b>short curly red</b> hair. &nbsp;·&nbsp; Her hair is <b>dyed</b> blue!</div>'
                  '<div class="g c2" style="gap:14px;margin-top:14px"><div class="box big"><b class="k">a beard</b> — on the chin · <b class="k">a moustache</b> — above the mouth</div>'
                  '<div class="box big">He’s <b class="k">bald</b>. <span class="m">(not “bald hair”)</span> · <b>straight</b> — silent <b>gh</b>!</div></div>',
          'notes': 'Порядок прикметників: довжина → форма → колір + hair. dyed — фарбоване (від dye). bald — про людину.\nstraight: gh не читається — це слово часто в диктанті.'})

# 6 ---------- PERSONALITY
PER = [('friendly', 'unfriendly'), ('honest', 'dishonest'), ('hard-working', 'lazy'), ('generous', 'selfish'), ('talkative', 'shy'), ('serious', 'funny')]
S.append({'tag': 'VOCABULARY · PERSONALITY', 'title': 'Opposites', 'sub': 'Say the opposite, then click. Who in your family is …?',
          'html': flips(PER, cols=6, cls='', minh=120)
                  + '<div class="box big" style="margin-top:14px"><b class="k">un-</b> + friendly → unfriendly &nbsp;·&nbsp; <b class="k">dis-</b> + honest → dishonest'
                  '<div class="ua">Префікси un- і dis- роблять слово протилежним. Але не завжди: hard-working ↔ lazy, generous ↔ selfish.</div></div>',
          'notes': 'Протилежності з таблиці вправи 3 (без самої таблиці). Після кожної пари — питання: «Who is the most talkative person in your family?»'})

# 7-9 ---------- VOCAB CHECK
qs('v1', 'VOCABULARY CHECK · ROUND 1/3', 'It’s my sister’s wedding, so I need something ' + B() + '.', ['casual', 'smart', 'baggy'], 1, 'smart',
   'smart = for special occasions.', 'Is a wedding a special day?', 'smart — ошатний.')
qs('v2', 'VOCABULARY CHECK · ROUND 2/3', 'These jeans are too ' + B() + '. I can’t sit down!', ['tight', 'baggy', 'spotted'], 0, 'tight',
   'tight = too small for your body.', 'Big or small jeans?', 'tight — тісний.')
qs('v3', 'VOCABULARY CHECK · ROUND 3/3', 'Ben never helps at home and sleeps all day. He’s so ' + B() + '!', ['generous', 'honest', 'lazy'], 2, 'lazy',
   'lazy ≠ hard-working.', 'He doesn’t like work…', 'lazy — лінивий.')

# 10 ---------- PAST SIMPLE
S.append({'tag': 'GRAMMAR · PAST SIMPLE', 'title': 'Past Simple: finished actions', 'sub': 'yesterday · last week · two days ago · in 2020',
          'html': '<div class="g c3" style="gap:14px">'
                  '<div class="box big"><h4>+</h4>Lily <b>lost</b> her phone.<br>She <b>looked</b> everywhere.<div class="ua">-ed або 2-га форма</div></div>'
                  '<div class="box big"><h4>−</h4>She <b class="k">didn’t</b> <b>find</b> it.<div class="ua">didn’t + 1-ша форма</div></div>'
                  '<div class="box big"><h4>?</h4><b class="k">Did</b> she <b>look</b> in her bag?<br>Yes, she did. / No, she didn’t.<br><b class="k">Where did</b> she <b>go</b>?</div></div>'
                  '<div class="box big" style="margin-top:14px"><span class="r">✗</span> She didn’t <s>found</s> it. → <span class="gr">✓</span> didn’t <b>find</b> &nbsp;·&nbsp; '
                  '<span class="r">✗</span> Where did she <s>went</s>? → <span class="gr">✓</span> did she <b>go</b></div>',
          'notes': 'Після did / didn’t дієслово повертається в 1-шу форму. Попросіть учнів сказати 2 речення про вчорашній день: одне +, одне −.'})

# 11 ---------- IRREGULAR VERBS
IRR = [('have', 'had'), ('leave', 'left'), ('get', 'got'), ('forget', 'forgot'), ('find', 'found'), ('take', 'took'),
       ('wear', 'wore'), ('fall', 'fell'), ('see', 'saw'), ('run', 'ran'), ('come', 'came'), ('put', 'put')]
S.append({'tag': 'GRAMMAR · IRREGULAR VERBS', 'title': 'Quick-fire: irregular verbs', 'sub': 'Teams take turns: say the past form in 3 seconds, then click. Correct = +10 (the + button).',
          'html': flips(IRR, cols=6, cls='', minh=110),
          'notes': 'Неправильні дієслова з уроку 1.8 (had, left, got, forgot, found, took, wore, fell, saw, ran, came, put). Темп — швидкий.'})

# 12 ---------- PAST CONTINUOUS
S.append({'tag': 'GRAMMAR · PAST CONTINUOUS', 'title': 'Past Continuous: in progress', 'sub': 'An action that was happening at a moment in the past.',
          'html': '<div class="g c3" style="gap:14px">'
                  '<div class="box big"><h4>+</h4>At 8 p.m. I <b class="k">was</b> watch<b>ing</b> a series.<br>My parents <b class="k">were</b> cook<b>ing</b>.</div>'
                  '<div class="box big"><h4>−</h4>I <b class="k">wasn’t</b> sleep<b>ing</b>.<br>They <b class="k">weren’t</b> listen<b>ing</b>.</div>'
                  '<div class="box big"><h4>?</h4><b class="k">Were</b> you studying?<br>Yes, I was. / No, I wasn’t.<br><b class="k">What were</b> you <b>doing</b>?</div></div>'
                  '<div class="box big" style="margin-top:14px">I · he · she · it → <b class="k">was</b> &nbsp;&nbsp; we · you · they → <b class="k">were</b> &nbsp;&nbsp; + verb-<b>ing</b></div>'
                  '<div class="box big" style="margin-top:14px">Ask a partner: <i>What were you doing at 7 a.m. / 5 p.m. / 10 p.m. yesterday?</i></div>',
          'notes': 'Past Continuous — дія тривала в певний момент минулого. Учні в парах ставлять питання з останнього рядка (1 хв).'})

# 13 ---------- WHEN / WHILE
S.append({'tag': 'GRAMMAR · WHEN / WHILE', 'title': 'Long action + short action', 'sub': 'The long action is in Past Continuous. The short action interrupts it — Past Simple.',
          'html': '<div class="box"><div class="tl"><div class="long"><span>I was walking home… (Past Continuous)</span></div><div class="bolt"><span>…when it started to snow. (Past Simple)</span></div></div></div>'
                  '<div class="g c2" style="gap:14px;margin-top:14px">'
                  '<div class="box big"><h4>WHEN + SHORT ACTION</h4>I was taking a shower <b class="k">when</b> the phone <b>rang</b>.</div>'
                  '<div class="box big"><h4>WHILE + LONG ACTION</h4><b class="k">While</b> we <b>were having</b> dinner, the lights <b>went</b> out.</div></div>',
          'notes': 'Довга дія — Past Continuous, коротка, яка її перебила, — Past Simple. when зазвичай з короткою дією, while — з довгою.\n'
                   'Попросіть учнів закінчити: «I was sleeping when…», «While I was doing my homework, …».'})

# 14-17 ---------- GRAMMAR CHECK
qs('g1', 'GRAMMAR CHECK · ROUND 1/4', 'We ' + B() + ' a film when my little brother came in.', ['watched', 'were watching', 'was watching'], 1, 'were watching',
   'Long action (we) → were + -ing.', 'Which action was longer?', 'we → were watching.')
qs('g2', 'GRAMMAR CHECK · ROUND 2/4', 'While Kate was dancing, she ' + B() + ' over.', ['fell', 'was falling', 'falls'], 0, 'fell',
   'Short action → Past Simple: fell.', 'Falling over is quick…', 'fall → fell.')
qs('g3', 'GRAMMAR CHECK · ROUND 3/4', B() + ' you see the match yesterday?', ['Were', 'Was', 'Did'], 2, 'Did',
   'Past Simple question: Did + you + see.', 'see is not -ing here.', 'Did + 1-ша форма.')
qs('g4', 'GRAMMAR CHECK · ROUND 4/4', 'What ' + B() + ' at 10 p.m. last night?', ['did you doing', 'were you doing', 'you were doing'], 1, 'were you doing',
   'Question in Past Continuous: What + were + you + doing?', 'was / were comes before the person.', 'Порядок слів у питанні.')

# 18 ---------- STORIES & REACTIONS
S.append({'tag': 'COMMUNICATION', 'title': 'Tell a story — react to a story', 'sub': 'Use these phrases in your dialogue.',
          'html': '<div class="g c2" style="gap:14px">'
                  '<div class="box big"><h4>TELL</h4>Guess what happened (last weekend)?<br>Well, … &nbsp;·&nbsp; And then …<br>We had a lot of fun!</div>'
                  '<div class="box big"><h4>REACT</h4>What? &nbsp;·&nbsp; So what happened next?<br>No way! &nbsp;·&nbsp; Oh, no!<br>How embarrassing! &nbsp;·&nbsp; How funny! &nbsp;·&nbsp; Your poor dad!</div></div>'
                  '<div class="box big" style="margin-top:14px"><h4>-ED OR -ING?</h4>I was <b class="k">embarrassed</b>. <span class="m">(my feeling)</span> &nbsp;·&nbsp; It was <b class="k">embarrassing</b>. <span class="m">(the situation)</span><br>'
                  'bored / boring &nbsp;·&nbsp; surprised / surprising &nbsp;·&nbsp; excited / exciting</div>',
          'notes': 'Фрази з діалогу вправи 8. How + прикметник = «Як…!» (How funny!). -ed — почуття людини, -ing — ситуація: embarrassed / embarrassing.'})

# 19 ---------- REACT!
RE = [('I wore my sister’s pink trousers to school by mistake!', 'How embarrassing!'), ('A dog ate my homework this morning!', 'No way!'),
      ('My dad fell into the pool in his suit.', 'Your poor dad!'), ('My friend and I were wearing the same jumper!', 'How funny!'),
      ('I lost my phone on the bus.', 'Oh, no!'), ('I met a famous singer at the airport!', 'No way! / Lucky you!')]
S.append({'tag': 'COMMUNICATION · REACT!', 'title': 'How do you react?', 'sub': 'Read the news and react with a phrase. Then ask: “So what happened next?”',
          'html': flips(RE, cols=3, fs=20, minh=125),
          'notes': 'Один учень читає «новину», інший реагує й ставить питання What happened next? Інші варіанти теж приймайте (Oh, no! / How funny!).'})

# 20 ---------- PRONUNCIATION
SS = [('socks', '/s/'), ('shirt', '/ʃ/'), ('sandals', '/s/'), ('shorts', '/ʃ/'), ('scarf', '/s/'), ('shoes', '/ʃ/'), ('serious', '/s/'), ('shy', '/ʃ/'),
      ('selfish', '/s/ … /ʃ/'), ('fashion', '/ʃ/')]
S.append({'tag': 'PRONUNCIATION · /s/ or /ʃ/', 'title': 'Snake or shhh?', 'sub': 'Say the word: /s/ like a snake “sss”, /ʃ/ like “shhh — be quiet!”. Then click.',
          'html': flips(SS, cols=5, cls='', minh=96)
                  + '<div class="box big" style="margin-top:12px;text-align:center;font-size:26px">Tongue twister: <b>Six shy sheep wore short silk socks.</b></div>',
          'notes': '/s/ — як українське «с»; /ʃ/ — як «ш», але м’якше, губи трохи вперед. Буквосполучення sh → /ʃ/. selfish має обидва звуки.\nСкоромовку — 3 рази, щоразу швидше.'})

# 21 ---------- SPELLING
SPL = [('strait hair', 'stra<b>igh</b>t'), ('earings', 'ea<b>rr</b>ings'), ('jumpper', 'ju<b>m</b>per'), ('cheked shirt', 'che<b>ck</b>ed'),
       ('freindly', 'fr<b>ie</b>ndly'), ('talcative', 'tal<b>k</b>ative'), ('embarassing', 'emba<b>rr</b>a<b>ss</b>ing'), ('moustash', 'mousta<b>che</b>')]
S.append({'tag': 'SPELLING · BEFORE THE DICTATION', 'title': 'Fix the spelling', 'sub': 'Spell the word correctly letter by letter, then click.',
          'html': '<div class="g c2" style="gap:10px 18px">' + ''.join(f'<div class="fix"><div class="card bad" style="font-size:21px;padding:10px 16px">{a}</div><div class="card good" style="font-size:21px;padding:10px 16px"><em>click to check</em><span>{b}</span></div></div>' for a, b in SPL)
                  + '</div><div class="row" style="margin-top:12px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>',
          'notes': 'Слова, у яких найчастіше помиляються в диктанті 1.8: straight (gh), earrings (rr), jumper, checked (ck), friendly (ie), talkative (k), embarrassing (rr + ss), moustache.'})

# 22 ---------- END
S.append(end_slide('Great revision! Now open the platform and do the 1.8 exercises. Remember: long action — Past Continuous, short action — Past Simple.'))

if __name__ == '__main__':
    os.makedirs(OUT + 'img', exist_ok=True)
    for f in ('cat.webp', 'trophy.webp'):
        shutil.copy(R + '2026-12-07_gg4-1-7-writing-interactive/img/' + f, OUT + 'img/' + f)
    for s in S:
        if s.get('tag', '').startswith('GRAMMAR'):
            s['cls'] = 'sec-gram'
    open(OUT + 'index.html', 'w').write(page('Go Getter 4 · 1.8 Revision', 'gg4-1-8-rev', S, XCSS, quiet=True))
    print(OUT, len(S), 'slides')
