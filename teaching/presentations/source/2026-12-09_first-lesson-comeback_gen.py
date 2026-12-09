"""First lesson with a new adult student (26, used to know English, test = A2) — "My English Comeback", 60 min, A2+.
Diagnostic speaking ladder (A2 → A2+ → B1), lots of speaking, grammar revision, memes from the teacher's collection.
One student → solo star counter; no speech; teacher notes on every slide.
NO Lingo logo and NOT the Lingo palette (teacher's request): soft cream / dusty rose / peach / sage, plum text."""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lingo_show import B, R, page, quiz  # noqa: E402

OUT = R + '2026-12-09_first-lesson-comeback_A2plus/'
MEMES = R + 'assets/memes/'
S = []
USED = set()

XCSS = r"""
:root{color-scheme:light;--bg:#EADFD9;--set:#FBF6F2;--pan:#FFFFFF;--pan2:#F8EEEA;--line:#EAD8D1;--ink:#2E2433;--mut:#6E6070;--lil:#A84A63;--gold:#F2B48C;--oli:#C9D6C3;--grn:#2E7A57;--red:#C2453F;--navy:#2E2433;--ter:#A2512B;--sage:#4F6B4F}
#stage{background-color:#FBF6F2;background-image:radial-gradient(#EFDCD5 1.3px,transparent 1.7px);background-size:26px 26px;border-bottom:0}
#stage::after{content:'';position:absolute;left:0;right:0;bottom:0;height:6px;background:linear-gradient(90deg,#D98C9C,#F2B48C,#B5C9AE);z-index:5}
#stage:has(.slide.sec-gram:not([hidden])){background-color:#F3F5EF;background-image:radial-gradient(#DCE3D6 1.3px,transparent 1.7px)}
.lsn{line-height:1.05}.lsn b{display:block;font:700 24px 'Playfair Display',Georgia,serif}.lsn b i{color:#A84A63}
.lsn small{font-size:11px;letter-spacing:.16em;color:var(--mut);font-weight:800}
.tag{background:#A84A63;color:#fff}.sec-gram .tag{background:#4F6B4F}
.slide h2 em,.hero em{font-style:italic;color:#A84A63}.sec-gram h2 em{color:#4F6B4F}
.card,.box{border-color:#EAD8D1;box-shadow:0 4px 14px #A84A6314}.sec-gram .card,.sec-gram .box{border-color:#D6DFD0;box-shadow:0 4px 14px #4F6B4F14}
.box{background:#fff;border:1px solid #EAD8D1;border-radius:16px;padding:12px 18px}
.team{background:#fff;border-color:#EAD8D1}.team.act{border-color:#F2B48C;box-shadow:0 0 0 3px #F2B48C55}.team .nm{color:#A2512B}.team .mini{background:#F8EEEA;color:#2E2433}
.nb{background:#fff;color:#2E2433;border-color:#EAD8D1}.nb.go{background:#F2B48C;border-color:#F2B48C;color:#2E2433}.nb:disabled{opacity:.45}
.bar{background:#F1E3DD}.bar i{background:linear-gradient(90deg,#D98C9C,#F2B48C)}
.note{background:#FFFFFFf8;border-color:#A84A63;color:#2E2433;box-shadow:0 8px 24px #2E243322}
.k{color:#A2512B}.l{color:#A84A63}.gr{color:#2E7A57}.r{color:#C2453F}
.hi{background:#fff;border:2px solid #EAD8D1}
.blank{border-bottom-color:#A84A63;color:#A84A63;min-width:120px}
.flip .a{color:#A84A63}.flip.open{border-color:#A84A63;background:#FFF9F7}
.opt{background:#fff;border-color:#E2B9AB;color:#2E2433}.opt:hover{background:#FFF4EF}
.opt.ok,.opt.ok:hover{background:#2E7A57;border-color:#2E7A57;color:#fff}.opt.bad{color:#C2453F;border-color:#C2453F}
.fb.y{color:#2E7A57}.fb.n{color:#C2453F}
.fix .bad{border-color:#E7A29C;background:#FFF7F6}.fix .good{color:var(--mut)}.fix.open .good{color:#2E7A57;border-color:#2E7A57;background:#F1F8F3}
.pick.on{background:#FFF1E8;border-color:#F2B48C}
.mt:hover,.ex:hover{background:#FFF4EF}.mt.sel{background:#FFEBDD;border-color:#F2B48C}
.toast{background:#2E2433;color:#fff}
.chk i{border-color:#D9A3AE}.chk.on i{background:#2E7A57;border-color:#2E7A57}.chk.on i::after{color:#fff}
.task.on{border-color:#F2B48C}
textarea{background:#fff;color:#2E2433;border-color:#EAD8D1}
.hv .h-v{background:#F9D8C3;box-shadow:0 0 0 2px #F9D8C3;border-radius:4px}
.ha .h-a{background:#F3D3DB;box-shadow:0 0 0 2px #F3D3DB;border-radius:4px}
.hp .h-p{background:#D7E6D2;box-shadow:0 0 0 2px #D7E6D2;border-radius:4px}
.n.peach{background:#F9D8C3}.n.rose{background:#F3D3DB}.n.sage{background:#D7E6D2}
/* polaroid memes */
.pol{background:#fff;padding:9px 9px 0;border-radius:6px;box-shadow:0 10px 24px #2E243326;transform:rotate(var(--r,0deg));transition:transform .2s}
.pol img{display:block;width:100%;aspect-ratio:var(--ar,1);object-fit:cover;border-radius:3px;background:#F3ECE8}
.pol .cap{font:700 25px/1.05 'Caveat',cursive;text-align:center;padding:7px 4px 9px;color:#2E2433}
.pol.pick{cursor:pointer;border:0}.pol.pick:hover{transform:rotate(var(--r,0deg)) translateY(-4px)}
.pol.pick.on{transform:rotate(var(--r,0deg)) translateY(-8px);outline:4px solid #F2B48C;background:#fff}
/* hero */
.hero .big{font:800 82px/.98 'Playfair Display',Georgia,serif;letter-spacing:-.02em;margin-top:20px}
.hero .lead{font-size:24px;color:var(--mut);margin-top:18px;line-height:1.4}
/* speaking cards */
.ask{text-align:left;padding:14px 18px;display:flex;flex-direction:column;gap:6px;min-height:0}
.ask .no{font:800 13px 'Nunito';letter-spacing:.08em;color:#A84A63}
.ask .v{font-size:25px;line-height:1.22;font-weight:800}
.ask .q{font-size:16px;color:var(--mut);margin-top:auto}
.ask .a{font-size:20px;font-weight:700;font-style:italic;margin-top:auto;line-height:1.3}
.ask .q::before,.ask .a::before{content:'↳ '}
.lvl{display:inline-block;font:800 12px 'Nunito';letter-spacing:.06em;border-radius:6px;padding:2px 7px;margin-right:8px;vertical-align:2px;background:#F3ECE8;color:#6E6070}
.lvl.b1{background:#F3D3DB;color:#7E3248}.lvl.a2p{background:#F9D8C3;color:#7A3F1F}
.phr{font-size:19px;line-height:1.5}.phr b{color:#A84A63}
.sec-gram .phr b{color:#4F6B4F}
/* compact quizzes */
.qz .sent{font-size:25px;padding:15px 20px;text-align:left;border-radius:14px}
.qz .opts{margin-top:10px;gap:10px}
.qz .opt{font-size:22px;padding:12px 8px;border-radius:12px}
.qz .fb{margin-top:6px;font-size:16px;min-height:21px;text-align:left;font-weight:700}
.qz.tf .sent{font-size:20px;padding:12px 16px}.qz.tf .opt{font-size:19px;padding:9px}
.qnum{font:800 13px 'Nunito';letter-spacing:.08em;color:#4F6B4F;margin-bottom:4px}
/* tense flips */
.tf2 .flip{min-height:0;display:flex;flex-direction:column;justify-content:center;text-align:left;padding:12px 18px}
.tf2 .flip .v{font-size:21px;font-weight:700}.tf2 .flip .v b{color:#4F6B4F}
.tf2 .flip .q{font-size:15px;color:var(--mut)}.tf2 .flip .a{font-size:18px;color:#4F6B4F}
/* translate flips */
.tr{display:flex;gap:14px;align-items:center;text-align:left;padding:10px;cursor:pointer}
.tr img{width:168px;height:168px;object-fit:cover;border-radius:10px;flex:none}
.tr .v{font:800 12px 'Nunito';letter-spacing:.08em;color:var(--mut)}
.tr .q{font-size:21px;color:var(--mut);text-align:left}
.tr .a{font-size:23px;line-height:1.25;text-align:left}
/* misc */
.goal{display:flex;align-items:center;gap:12px;font-size:19px;font-weight:800;padding:14px 16px}
.goal .e{font-size:30px;line-height:1}
.chk{font-size:20px;padding:7px 0;line-height:1.3}
.spinout{font-size:46px;color:#A84A63;min-height:58px;text-align:center}
.ptext p{font-size:19.5px;line-height:1.55;margin:0 0 11px}
.wyr{font-size:21px;font-weight:700;padding:13px 18px}.wyr span{color:#A84A63}
.endbig{font:800 66px/1.02 'Playfair Display',Georgia,serif;letter-spacing:-.02em}
"""

HUD = '<div class="lsn"><b>My English <i>Comeback</i></b><small>LESSON 1 · A2+</small></div>'
HEAD = '\n<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&display=swap" rel="stylesheet">'


def pol(img, cap='', r=0, w=None, ar=None, pick=False, style=''):
    USED.add(img)
    st = f'--r:{r}deg;' + (f'width:{w}px;' if w else '') + (f'--ar:{ar};' if ar else '') + style
    c = f'<div class="cap">{cap}</div>' if cap else '<div style="height:9px"></div>'
    return f'<div class="pol{" pick" if pick else ""}" style="{st}"><img src="img/{img}.webp" alt="{cap or img}">{c}</div>'


def qz(qid, sent, opts, ok, fill, why, hint, label='', cls='c3', tf=False):
    lab = f'<div class="qnum">{label}</div>' if label else ''
    return f'<div class="qz{" tf" if tf else ""}">{lab}' + quiz(qid, sent, opts, ok, fill, why, hint, cls=cls) + '</div>'


# 1 ---------- TITLE
S.append({'html': f'''<div class="hero" style="position:absolute;inset:0">
 <div class="tag" style="display:inline-block;margin-top:34px">LESSON 1 · A2+ · 60 MIN</div>
 <div class="big">My English<br><em>Comeback</em></div>
 <div class="lead">You didn’t forget English. It’s just in airplane mode. ✈️<br>Today we switch it back on.</div>
 <div class="row" style="margin-top:38px;gap:14px"><button class="nb go" data-go="1" style="height:56px;font-size:21px;padding:0 28px">Let’s start ›</button><button class="nb" data-reset>Reset stars</button></div>
 <div class="m" style="margin-top:20px;font-size:16px;max-width:560px">Every correct first answer = +1 ★. Let’s see how many stars you collect today.</div>
 <div style="position:absolute;right:292px;top:14px;width:290px">{pol('doll-shock', 'me seeing the Present Perfect again', -6)}</div>
 <div style="position:absolute;right:8px;top:150px;width:310px">{pol('barbie-flex', 'me after this course', 5)}</div>
</div>''',
          'notes': 'Перше заняття, 60 хв. Мета: (1) познайомитися і зрозуміти цілі; (2) почути реальний рівень у мовленні (драбина A2 → A2+ → B1); (3) повторити ключову граматику; (4) дати план і домашнє.\nЗірки: правильна відповідь з першої спроби = +1 ★ (кнопки − / + вгорі — вручну). «Підказка вчителю» — ці нотатки, учениця їх не бачить, поки ви не натиснете.\nПід час розмови не виправляйте кожну помилку — записуйте їх собі (лист діагностики в плані уроку).'})

# 2 ---------- WARM-UP · MOOD
MOOD = [('rdj-relief', 'Finally… relief!', -3), ('harold', 'Smiling, but tired', 2), ('curtain-cat', 'Just hanging in there', -2),
        ('dog-glasses', 'Cool and focused', 3), ('anger', 'Don’t talk to me', -3), ('jim-thumbs', 'Everything’s great!', 2)]
S.append({'tag': 'WARM-UP · 2 MIN', 'title': 'How are you <em>really</em> today?', 'sub': 'Pick the meme that is you today — and tell me why.',
          'html': '<div class="g" style="grid-template-columns:repeat(6,minmax(0,1fr));gap:18px;padding:6px 4px 0">'
                  + ''.join(pol(i, c, r, pick=True) for i, c, r in MOOD) + '</div>'
                  + '<div class="box phr" style="margin-top:22px">Honestly, I’m <b>this one</b> because… · I feel a bit <b>tired / excited / stressed</b>… · '
                    '<b>It’s been</b> a long / busy / good week. · <b>I’ve just</b> finished work, so…</div>',
          'notes': '⏱ 2 хв. Почніть самі як модель: «Honestly, I’m Harold today: I’m smiling, but I’m a bit tired because I’ve had five lessons».\nСлухайте: чи будує речення з because, чи пробує It’s been… / I’ve just… (Present Perfect). Нічого не виправляйте — тільки записуйте.'})

# 3 ---------- WARM-UP · TWO TRUTHS AND A LIE
S.append({'tag': 'WARM-UP · 3 MIN', 'title': 'Two truths and a <em>lie</em>', 'sub': 'Tell me 3 facts about you: 2 are true, 1 is false. I guess the lie — then you guess mine!',
          'html': '<div class="row" style="align-items:flex-start;gap:26px"><div class="g" style="flex:1;gap:14px">'
                  + ''.join(f'<div class="card row" style="gap:16px;padding:16px 20px"><span class="pill" style="background:{bg};font-size:22px;min-width:44px;text-align:center">{n}</span>'
                            f'<div><div style="font-size:23px;font-weight:800">{t}</div><div class="m" style="font-size:17px;margin-top:2px">{e}</div></div></div>'
                            for n, bg, t, e in [(1, '#F9D8C3', 'Something you did as a child', 'When I was 7, I…'),
                                                (2, '#F3D3DB', 'Something you have never done', 'I’ve never…'),
                                                (3, '#D7E6D2', 'Something you’re going to do this year', 'This year I’m going to…')])
                  + '<div class="box phr">Follow-up: <b>Really? When was that?</b> · <b>Why?</b> · <b>How did you feel?</b></div></div>'
                  + f'<div style="width:300px;flex:none;padding-top:6px">{pol("dog-side-eye", "me trying to spot the lie", 3)}</div></div>',
          'notes': '⏱ 3 хв. Спершу ви: три факти, учениця вгадує неправду й ставить запитання. Потім вона.\nЦі три підказки «витягують» три часи: Past Simple (did / went / was), Present Perfect (I’ve never…), be going to. Позначте в листі діагностики, що з цього звучить природно.'})

# 4 ---------- GOALS
GOALS = [('💼', 'Work & career'), ('✈️', 'Travel'), ('🎬', 'Series without subtitles'), ('🌍', 'Moving abroad'),
         ('💬', 'Speaking with confidence'), ('🎧', 'Podcasts, YouTube, books'), ('📝', 'An exam or certificate'), ('🧠', 'Just for me — brain gym')]
S.append({'tag': 'ABOUT YOU · 3 MIN', 'title': 'Why English — and why <em>now</em>?', 'sub': 'Click everything that is true for you. Then tell me more about your top one.',
          'html': '<div class="g c4" style="gap:14px">' + ''.join(f'<div class="card pick goal"><span class="e">{e}</span>{t}</div>' for e, t in GOALS) + '</div>'
                  + '<div class="row" style="gap:20px;margin-top:20px;align-items:stretch"><div class="box phr" style="flex:1">'
                    '• When do you use English now — at work, online, when you travel?<br>'
                    '• What is the hardest part for you: <b>speaking</b>, <b>listening</b>, <b>grammar</b> or <b>words</b>?<br>'
                    '• What does “good English” mean for you? What do you want to <b>be able to do</b> in 6 months?</div>'
                  + f'<div style="width:220px;flex:none;margin-top:-6px">{pol("money-rain", "career goals", -3, ar="1.35")}</div></div>',
          'notes': '⏱ 3 хв. Запишіть її цілі своїми словами — від них залежить, які теми й матеріали брати далі (робоча лексика, серіали, подорожі, іспит).\nПитання «що найважче» — дуже важливе: порівняйте її відчуття з тим, що почуєте на драбині.'})

# 5 ---------- SELF-CHECK
CAN = [('a2', 'A2', 'I can talk about myself, my family and my job.'), ('a2', 'A2', 'I can describe my daily routine.'),
       ('a2', 'A2', 'I can talk about my last weekend or holiday.'), ('a2', 'A2', 'I can order food, buy tickets, ask for directions.'),
       ('a2p', 'A2+', 'I can talk about my experiences (Have you ever…?).'), ('a2p', 'A2+', 'I can talk about my plans for the future.'),
       ('a2p', 'A2+', 'I can compare things and give my opinion.'), ('b1', 'B1', 'I can tell a story about something that happened to me.'),
       ('b1', 'B1', 'I can follow a series episode with English subtitles.'), ('b1', 'B1', 'I can write a short email or message without a translator.')]
S.append({'tag': 'SELF-CHECK · 2 MIN', 'title': 'Your English <em>map</em>', 'sub': 'Tick what you can do now. Be honest — nobody is grading this. 🙂',
          'html': '<div class="row" style="align-items:flex-start;gap:24px"><div class="card" style="flex:1;padding:12px 22px"><div class="g c2" style="gap:2px 28px">'
                  + ''.join(f'<div class="chk"><i></i><span><span class="lvl {c}">{lv}</span>{t}</span></div>' for c, lv, t in CAN) + '</div></div>'
                  + f'<div style="width:230px;flex:none;padding-top:8px">{pol("math-lady", "me reading this list", 3, ar="1.1")}</div></div>',
          'notes': '⏱ 2 хв. Учениця сама клікає галочки. Не коментуйте — просто запам’ятайте (або сфотографуйте екран).\nПорівняйте з тим, що почуєте далі: часто люди, які «забули» мову, недооцінюють себе в розумінні й переоцінюють у граматиці.'})

# 6-8 ---------- SPEAKING LADDER
LADDER = [
    ('SPEAKING · STEP 1 · A2', 'Speaking ladder: <em>Step 1</em>', 'Answer in 2–3 sentences. Click a card for a follow-up question.', [
        ('Tell me about your job or studies.', 'What do you like most about it? What’s annoying?'),
        ('What does a typical weekday look like for you?', 'What time do you usually get up? What’s the best part of your day?'),
        ('What do you usually do at the weekend?', 'Who do you usually spend it with?'),
        ('Where do you live? Describe your home or area.', 'What is there near your home? Is it quiet or noisy?'),
        ('What are you watching or reading at the moment?', 'Why do you like it? Would you recommend it?'),
        ('What kind of food do you like? Can you cook?', 'What’s the best thing you can cook?')],
     '⏱ 4 хв. Рівень A2: Present Simple, Present Continuous, there is / are, can.\nСлухайте: -s у 3-й особі (she works), питання з do / does, I’m watching… для «зараз». Якщо відповідає легко й розгорнуто — не затримуйтеся, переходьте до Step 2.'),
    ('SPEAKING · STEP 2 · A2+', 'Speaking ladder: <em>Step 2</em>', 'The past and your experiences. Click a card for a follow-up question.', [
        ('What did you do last weekend?', 'What was the best moment?'),
        ('Tell me about your best trip.', 'Where did you go? Who with? What did you do there?'),
        ('How did you learn English at school?', 'What did you like or hate about it?'),
        ('Have you ever been abroad?', 'Where? When did you go? Did you speak English there?'),
        ('What were you like as a child?', 'What did you want to be when you grew up?'),
        ('What’s something new you have tried recently?', 'Did you like it? Would you do it again?')],
     '⏱ 4 хв. Рівень A2+: Past Simple (неправильні дієслова: went, saw, had, was / were), Present Perfect для досвіду + Past Simple для деталей.\nТипова помилка тих, хто повертається: «I have been there last year» → I went there last year. Записуйте, не перебивайте.'),
    ('SPEAKING · STEP 3 · B1 CHECK', 'Speaking ladder: <em>Step 3</em>', 'Opinions, plans and “what if”. It’s OK if this is hard — it’s our target!', [
        ('What are your plans for next year?', 'What are you going to do differently?'),
        ('If you could live in any country, where would you live?', 'Why? What would you miss about home?'),
        ('What’s the best decision you have ever made?', 'How did it change your life?'),
        ('Is social media good or bad for us?', 'How much time do you spend on your phone a day?'),
        ('What advice would you give to someone who wants to learn English?', 'What should they do every day?'),
        ('Describe a person who inspires you.', 'Why do they inspire you?')],
     '⏱ 3 хв. Перевірка B1: плани, умовні речення (If I could…, I would…), думка з аргументом, порада (should).\nЯкщо відповідає короткими фразами — це нормально для A2+, не тисніть. Візьміть 3–4 картки. Позначте, що вже «B1-ready».')]
for tag, title, sub, qs, notes in LADDER:
    S.append({'tag': tag, 'title': title, 'sub': sub,
              'html': '<div class="g c3" style="grid-template-rows:repeat(2,minmax(0,1fr));height:100%;gap:16px">'
                      + ''.join(f'<div class="card flip ask"><div class="no">QUESTION {i + 1}</div><div class="v">{q}</div><div class="q">click for a follow-up</div><div class="a">{a}</div></div>'
                                for i, (q, a) in enumerate(qs)) + '</div>',
              'notes': notes})

# 9 ---------- GRAMMAR · TENSE MAP
TENSES = [('I <b>work</b> from home on Fridays.', 'Present Simple — habits, facts'),
          ('I’<b>m reading</b> a great book at the moment.', 'Present Continuous — now, these days'),
          ('We <b>went</b> to Lviv last summer.', 'Past Simple — finished time in the past'),
          ('I’<b>ve never tried</b> surfing.', 'Present Perfect — life experience, no time'),
          ('I’<b>m going to start</b> yoga in January.', 'be going to — a plan'),
          ('It’s cold. I’<b>ll close</b> the window.', 'will — a decision right now')]
S.append({'tag': 'GRAMMAR · CHECK-UP · 3 MIN', 'cls': 'sec-gram', 'title': 'Grammar <em>check-up</em> 🩺', 'sub': 'Read the sentence and name the tense. Why this tense? Click to check.',
          'html': f'<div class="row" style="align-items:flex-start;gap:24px;height:100%"><div style="width:270px;flex:none;padding-top:10px">{pol("neuralyzer", "what 8 years without English did to my grammar", -3, ar="1.05")}</div>'
                  + '<div class="g c2 tf2" style="flex:1;grid-template-rows:repeat(3,minmax(0,1fr));height:100%;gap:14px">'
                  + ''.join(f'<div class="card flip"><div class="v">{s}</div><div class="q">Which tense?</div><div class="a">{t}</div></div>' for s, t in TENSES)
                  + '</div></div>',
          'notes': '⏱ 3 хв. Учениця читає речення вголос і називає час (можна українською) + пояснює, чому. Потім клік — перевірка.\nЦе швидка «карта часів»: далі на квізах будуть саме ці теми. Якщо плутає Present Perfect / Past Simple — це головна тема наступних уроків.'})

# 10-14 ---------- GRAMMAR QUIZZES (2 per slide)
QUIZ = [
    ('Present Simple or Continuous?', [
        ('gp1', f'She usually {B()} to work by bus.', ['goes', 'is going', 'go'], 0, 'goes',
         '<b>usually</b> = a habit → Present Simple. She → goes (+es).', '“Usually” = a habit. And remember: she → -s / -es.'),
        ('gp2', f'Can I call you back? I {B()} a meeting right now.', ['have', '’m having', 'had'], 1, '’m having',
         '<b>right now</b> → Present Continuous: am / is / are + -ing.', 'Is it a habit or is it happening now?')],
     '⏱ 1,5 хв. Після кожної відповіді попросіть пояснити «чому». Друга: have a meeting — дія, тому може бути в Continuous (на відміну від have = мати).'),
    ('Past Simple', [
        ('gs1', f'Last summer we {B()} to the sea for two weeks.', ['goed', 'went', 'have gone'], 1, 'went',
         '<b>Last summer</b> = finished time → Past Simple. go → <b>went</b> (irregular).', 'Go is irregular. And “last summer” is finished time.'),
        ('gs2', f'{B()} you watch the match yesterday?', ['Did', 'Do', 'Were'], 0, 'Did',
         'Past Simple question: <b>Did</b> + you + verb (no -ed).', 'A question in the past with a normal verb starts with…?')],
     '⏱ 1,5 хв. Попросіть 3 неправильні дієслова «з голови» (go – went – gone…). Якщо легко — ще 3.'),
    ('Present Perfect or Past Simple?', [
        ('gpp1', f'I {B()} sushi, but I’d love to try it!', ['’ve never eaten', 'never eat', 'didn’t eat'], 0, '’ve never eaten',
         'Life experience, no time → Present Perfect: have + 3rd form (eat → <b>eaten</b>).', 'We talk about your whole life, with no time. Which tense?'),
        ('gpp2', f'I {B()} him at a party two years ago.', ['’ve met', 'met', 'have meet'], 1, 'met',
         '<b>two years ago</b> = exact past time → Past Simple. Never “have met … ago”.', 'Look at “two years ago”.')],
     '⏱ 1,5 хв. Ключове правило: є точний час у минулому (ago, yesterday, in 2019) → Past Simple. Досвід без часу → Present Perfect.\nШвидко: «Have you ever…? — Yes, I have. I went there in…».'),
    ('The future: going to or will?', [
        ('gf1', f'I’ve bought the tickets! I {B()} visit my friend in Kraków next month.', ['am going to', 'going to', 'am go to'], 0, 'am going to',
         'A plan → <b>be going to</b> + verb: I am going to visit.', 'You need be (am / is / are) + going to + verb.'),
        ('gf2', f'“It’s so hot in here!” — “OK, I {B()} open the window.”', ['’ll', 'am going', 'opening'], 0, '’ll',
         'A decision at the moment of speaking → <b>will</b>: I’ll open it.', 'You decide right now. Which short word?')],
     '⏱ 1,5 хв. going to — план, вже вирішено; will — рішення «тут і зараз», обіцянка. Спитайте: «What are you going to do this weekend?»'),
    ('Comparisons & advice', [
        ('gm1', f'This is {B()} film I’ve ever seen!', ['the best', 'the better', 'the most good'], 0, 'the best',
         'good → better → <b>the best</b> (irregular superlative).', 'good → better → ?'),
        ('gm2', f'You look tired. You {B()} go to bed earlier.', ['should', 'must to', 'should to'], 0, 'should',
         'Advice → <b>should</b> + verb. Modal verbs never take “to”.', 'It’s advice. And modals never take “to”.')],
     '⏱ 1,5 хв. Після: «What’s the best film you’ve ever seen? Why?» — і одна порада для вас від неї: «You should…».')]
for k, (title, qs, notes) in enumerate(QUIZ):
    S.append({'tag': f'GRAMMAR · ROUND {k + 1} OF {len(QUIZ)}', 'cls': 'sec-gram', 'title': title, 'sub': 'Choose the correct answer. First try = +1 ★',
              'html': '<div class="g" style="gap:18px">' + ''.join(qz(*q, label=f'QUESTION {j + 1}') for j, q in enumerate(qs)) + '</div>',
              'notes': notes})

# 15 ---------- FIX THE MISTAKE
FIX = [('She don’t like mornings.', 'She <b>doesn’t</b> like mornings.'), ('I am agree with you.', 'I <b>agree</b> with you.'),
       ('I have seen him yesterday.', 'I <b>saw</b> him yesterday.'), ('I live here since 2020.', 'I<b>’ve lived</b> here since 2020.'),
       ('He said me the news.', 'He <b>told me</b> the news.'), ('I very like this song.', 'I <b>really</b> like this song.'),
       ('People is very friendly here.', 'People <b>are</b> very friendly here.'), ('Can you explain me the rule?', 'Can you explain <b>the rule to me</b>?')]
S.append({'tag': 'GRAMMAR · FIX IT · 3 MIN', 'cls': 'sec-gram', 'title': 'Fix the <em>mistake</em>', 'sub': 'Classic “comeback” mistakes. Say the correct sentence, then click to check.',
          'html': '<div class="g c2" style="gap:12px 20px">'
                  + ''.join(f'<div class="fix"><div class="card bad" style="font-size:21px;padding:14px 16px">{a}</div><div class="card good" style="font-size:21px;padding:14px 16px"><em>click to check</em><span>{b}</span></div></div>' for a, b in FIX)
                  + '</div><div class="row" style="margin-top:14px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>',
          'notes': '⏱ 3 хв. Типові помилки тих, хто «забув»: does / doesn’t, «I am agree», Present Perfect з yesterday, since + Present Simple, say / tell, very like, people is, explain me.\nЯкщо якісь із них ви вже чули від неї сьогодні — скажіть про це (м’яко): «You said… — now you know how to fix it».'})

# 16 ---------- HAVE YOU EVER
EVER = ['lost your phone', 'sung karaoke', 'met a famous person', 'cried at a film', 'fallen asleep at work', 'eaten something really strange',
        'forgotten a friend’s birthday', 'cut your own hair', 'been on TV', 'travelled alone', 'sent a message to the wrong person', 'broken a bone']
S.append({'tag': 'SPEAKING GAME · 5 MIN', 'title': 'Have you <em>ever</em>…?', 'sub': 'Spin and answer. If “yes” — tell the story: When? Where? What happened?',
          'html': '<div class="row" style="align-items:stretch;gap:24px"><div style="flex:1;display:flex;flex-direction:column;gap:16px">'
                  '<div class="card hi" style="padding:26px 20px"><div class="m" style="text-align:center;font-size:20px;font-weight:800">Have you ever…</div><div class="spinout">?</div></div>'
                  f'<div class="row" style="justify-content:center"><button class="nb go" data-spin="{"|".join(EVER)}" style="height:56px;font-size:22px;padding:0 34px">Spin ›</button></div>'
                  '<div class="box phr"><b>Yes, I have!</b> → I <b>lost</b> it last year in… · <b>No, I haven’t.</b> / <b>No, never.</b> → But I’d like to… / I hope I never will!<br>'
                  'Ask me too: <b>Have you ever…?</b> → <b>When did you…?</b> <b>What happened?</b></div></div>'
                  f'<div style="width:300px;flex:none;padding-top:10px">{pol("bean-camera", "me when I have a story to tell", 3, ar="1.1")}</div></div>',
          'notes': '⏱ 5 хв. Головна граматика уроку в живій розмові: Have you ever + 3-тя форма → Yes, I have → деталі в Past Simple.\nГрайте по черзі: вона питає вас теж. Якщо каже «I have lost it last year» — перепитайте «When? Last year? So… I lost it». 5–6 спінів достатньо.'})

# 17 ---------- DESCRIBE THE MEME
DESC = [('laptop-bite', -3, '1.15'), ('photo-board', 2, '1.15'), ('exit', -2, '1.15'), ('salt-bae', 3, '1.15')]
S.append({'tag': 'SPEAKING · 3 MIN', 'title': 'Describe the <em>meme</em>', 'sub': 'What is happening? How do they feel? When do YOU feel like this?',
          'html': '<div class="g c4" style="gap:26px;padding:0 10px">' + ''.join(pol(i, f'{n + 1}', r, ar=ar) for n, (i, r, ar) in enumerate(DESC)) + '</div>'
                  + '<div class="box phr" style="margin-top:22px">In picture 1, a woman <b>is biting</b>… · He <b>looks</b> tired / confused / proud. · '
                    '<b>Maybe</b> she… because… · <b>I feel like this when</b> I…</div>',
          'notes': '⏱ 3 хв. Present Continuous для опису (is biting, is taking a photo, is holding, is pointing, is putting salt) + looks + adjective + припущення (maybe / probably).\nОстаннє питання — найважливіше: «I feel like picture 1 when my laptop is slow / when I have a deadline».\nСлова, які можуть знадобитися: bite, a whiteboard, take a photo of, a sign, point at, sprinkle salt.'})

# 18 ---------- LOST IN TRANSLATION
TR = [('curtain-cat', 'I’m hanging in there.'), ('ferret', 'It was hard, so I gave up.'), ('bird-life', 'You only live once!'),
      ('kitten-serious', 'OK, the fun’s over. Let’s get serious.'), ('eye-drops', 'I can’t unsee this!'), ('spongebob-notes', 'Noted! Let me write that down.')]
for i, _ in TR:
    USED.add(i)
S.append({'tag': 'VOCABULARY · 4 MIN', 'title': 'Say it like a <em>native</em>', 'sub': 'These memes speak Ukrainian. How do we say it in natural English? Guess first, then click.',
          'html': '<div class="g c3" style="grid-template-rows:repeat(2,minmax(0,1fr));height:100%;gap:16px">'
                  + ''.join(f'<div class="card flip tr"><img src="img/{i}.webp" alt=""><div><div class="v">UA → EN</div><div class="q">In English?</div><div class="a">{a}</div></div></div>' for i, a in TR) + '</div>',
          'notes': '⏱ 4 хв. Приймайте будь-який природний варіант, потім покажіть «як скаже носій».\nКорисні фрази: hang in there (тримайся), give up – gave up (здатися), you only live once, the fun’s over, I can’t unsee this, noted.\nБонус-питання: «When did you last give up on something?» (Past Simple) · «What do you say to a friend who is stressed?» → Hang in there!'})

# 19 ---------- READING
TXT = ('<div class="ptext">'
       '<p style="font:700 23px \'Playfair Display\',Georgia,serif;margin-bottom:8px">“I forgot my English… or did I?”</p>'
       '<p>At school, English was my favourite subject. I <span class="h-v">watched</span> cartoons in English and I <span class="h-v">knew</span> all the songs by heart. '
       'Then I <span class="h-v">went</span> to university, <span class="h-v">found</span> a job and… <span class="h-v">stopped</span>. For eight years I <span class="h-v">didn’t speak</span> English at all.</p>'
       '<p>Last month my company <span class="h-v">asked</span> me to join an online meeting with partners from Canada. I <span class="h-v">understood</span> almost everything, '
       'but I <span class="h-v">couldn’t</span> say a word! That evening I <span class="h-v">decided</span> to start again.</p>'
       '<p>Since then I<span class="h-a">’ve found</span> a teacher, I<span class="h-a">’ve watched</span> two series with English subtitles and I<span class="h-a">’ve learned</span> forty new words. '
       'It <span class="h-a">hasn’t been</span> easy, but it’s fun!</p>'
       '<p>My plan? I<span class="h-p">’m going to speak</span> English every day — even to my cat. And next year I hope I<span class="h-p">’ll meet</span> those partners in person.</p>'
       '</div>')
TASKS = [('hv', 'peach', 'Find the Past Simple (finished past)'), ('ha', 'rose', 'Find the Present Perfect (since then → now)'), ('hp', 'sage', 'Find the future plans')]
S.append({'tag': 'READING · 4 MIN', 'title': 'Her English <em>comeback</em>', 'sub': 'Read Olya’s story (27). Then click a task to check the tenses.',
          'html': '<div class="row" style="align-items:flex-start;gap:22px;height:100%"><div class="card" style="flex:1;padding:16px 24px;height:100%">' + TXT + '</div>'
                  '<div style="width:300px;flex:none;display:flex;flex-direction:column;gap:12px">'
                  + ''.join(f'<button class="card task" data-hl="{c}"><span class="n {col}">{n + 1}</span><span style="font-size:17px;font-weight:700">{t}</span></button>' for n, (c, col, t) in enumerate(TASKS))
                  + '<div class="box phr" style="font-size:18px;line-height:1.45"><b>Since then</b> + Present Perfect = from that moment until now.<br><br>Which sentence is about <b>you</b>, too?</div></div></div>',
          'notes': '⏱ 4 хв. Учениця читає вголос (послухайте вимову: -ed у watched /t/, asked /t/, decided /ɪd/; understood, couldn’t).\nПотім вона шукає часи, а кнопки 1–3 підсвічують відповідь. Зверніть увагу: Since then + Present Perfect — «відтоді й досі».'})

# 20 ---------- READING · TRUE / FALSE
TF = [('rt1', 'At school, Olya didn’t like English.', 1, 'False — it was her <b>favourite</b> subject.', 'Read the first sentence again.'),
      ('rt2', 'She didn’t use English for eight years.', 0, 'True — “For eight years I didn’t speak English at all.”', 'Look at the end of paragraph 1.'),
      ('rt3', 'In the meeting, she didn’t understand the partners.', 1, 'False — she understood almost everything, but she <b>couldn’t speak</b>.', 'What could she do, and what couldn’t she do?'),
      ('rt4', 'She’s going to practise English every day.', 0, 'True — “I’m going to speak English every day.”', 'Read her plan in the last paragraph.')]
S.append({'tag': 'READING · CHECK · 2 MIN', 'title': 'True or <em>false</em>?', 'sub': 'Then tell me: is her story like yours? What happened to YOUR English?',
          'html': '<div class="g c2" style="gap:10px 22px">' + ''.join(qz(q, s, ['True', 'False'], ok, 'x', w, h, label=f'STATEMENT {n + 1}', cls='c2', tf=True) for n, (q, s, ok, w, h) in enumerate(TF)) + '</div>'
                  + '<div class="box phr" style="margin-top:10px">Your story: When did you stop using English? Why? <b>Have you ever</b> needed English and couldn’t speak? <b>What are you going to</b> do differently now?</div>',
          'notes': '⏱ 2 хв. Відповіді: 1 F, 2 T, 3 F, 4 T.\nПитання внизу — найцінніше: нехай розповість свою «історію з англійською» (Past Simple + Present Perfect + going to). Це й буде основа домашнього завдання.'})

# 21 ---------- WOULD YOU RATHER (bonus)
WYR = [('speak perfect English', 'play the piano perfectly'), ('live without coffee', 'live without social media for a month'),
       ('have a job you love with a small salary', 'a boring job with a big salary'), ('travel to the past', 'travel to the future'),
       ('watch a series in English without subtitles', 'read a whole book in English'), ('be able to read minds', 'be invisible for a day')]
S.append({'tag': 'BONUS · IF WE HAVE TIME', 'title': 'Would you <em>rather</em>…?', 'sub': 'Choose and explain: “I’d rather … because …”. Then ask me!',
          'html': '<div class="row" style="align-items:flex-start;gap:24px"><div class="g" style="flex:1;gap:11px">'
                  + ''.join(f'<div class="card wyr">…{a} <span>or</span> {b}?</div>' for a, b in WYR) + '</div>'
                  + f'<div style="width:260px;flex:none;padding-top:6px">{pol("umbrella-confused", "me choosing", -3, ar="1.15")}</div></div>',
          'notes': 'Бонус, якщо лишився час (або як розминка на наступний урок). I’d rather + дієслово без to. Сильніша відповідь: «I’d rather…, because if I…, I would…» — це вже B1.'})

# 22-23 ---------- MINI-TEST
MT = [
    [('t1', f'{B()} you ever been to London?', ['Have', 'Did', 'Were'], 0, 'Have', 'Experience → <b>Have</b> you ever been…?', 'been = 3rd form → which helper verb?'),
     ('t2', f'I {B()} my keys yesterday.', ['lost', 'have lost', 'lose'], 0, 'lost', '<b>yesterday</b> → Past Simple: lost.', 'Look at “yesterday”.'),
     ('t3', f'How {B()} cups of coffee do you drink a day?', ['many', 'much', 'lot'], 0, 'many', 'cups can be counted → how <b>many</b>.', 'Can you count cups?'),
     ('t4', f'My brother is {B()} than me.', ['taller', 'more tall', 'tallest'], 0, 'taller', 'Short adjective + -er + than: <b>taller</b>.', 'tall is a short adjective + than…')],
    [('t5', f'Shh! The baby {B()}.', ['is sleeping', 'sleeps', 'sleep'], 0, 'is sleeping', 'Happening now → <b>is sleeping</b>.', 'Is it happening now?'),
     ('t6', f'My birthday is {B()} the 5th of May.', ['on', 'in', 'at'], 0, 'on', 'Dates and days → <b>on</b>.', 'in May, but … the 5th of May?'),
     ('t7', f'It’s Mum’s birthday. I {B()} call her tonight.', ['’m going to', 'going to', 'will to'], 0, '’m going to', 'A plan → <b>I’m going to</b> call.', 'be + going to + verb.'),
     ('t8', f'You {B()} smoke here. It’s not allowed.', ['mustn’t', 'don’t must', 'mustn’t to'], 0, 'mustn’t', 'Not allowed → <b>mustn’t</b> + verb.', 'Negative modal, no “to”.')]]
for k, qs in enumerate(MT):
    S.append({'tag': f'MINI-TEST · PART {k + 1} OF 2', 'title': 'Mini-test: <em>let’s see!</em>' if k == 0 else 'Mini-test: <em>almost there!</em>',
              'sub': 'No help from me this time. 😉 First try = +1 ★' if k == 0 else 'My stars so far: <b class="k">★ <span class="fa"></span></b>',
              'html': '<div class="g c2" style="gap:14px 22px">' + ''.join(qz(*q, label=f'QUESTION {4 * k + j + 1}') for j, q in enumerate(qs)) + '</div>',
              'notes': '⏱ 2,5 хв на частину. Учениця відповідає сама, без підказок. Запишіть результат: скільки з 8 з першої спроби.\n'
                       + ('Відповіді: 1 Have · 2 lost · 3 many · 4 taller.' if k == 0 else 'Відповіді: 5 is sleeping · 6 on · 7 ’m going to · 8 mustn’t.\n7–8 — впевнений A2+; 5–6 — A2, базу треба підтягнути; менше 5 — починаємо з A2.')})

# 24 ---------- PLAN & HOMEWORK
FOCUS = [('🗣️', 'Speaking fluency'), ('🧩', 'Grammar accuracy'), ('📚', 'Real-life vocabulary'), ('🎧', 'Listening: series, podcasts'),
         ('✍️', 'Messages & emails'), ('🔊', 'Pronunciation')]
S.append({'tag': 'WRAP-UP · 3 MIN', 'title': 'Your plan & <em>homework</em>', 'sub': 'What should we focus on first? Click your top 2–3.',
          'html': '<div class="row" style="align-items:stretch;gap:22px"><div class="g c2" style="flex:1;gap:12px;align-content:start">'
                  + ''.join(f'<div class="card pick goal"><span class="e">{e}</span>{t}</div>' for e, t in FOCUS) + '</div>'
                  + '<div class="card" style="flex:1.15;padding:16px 22px;border:2px solid #F2B48C"><div class="lbl" style="color:#A2512B">HOMEWORK</div>'
                    '<div class="phr" style="margin-top:8px;font-size:20px;line-height:1.55">1. <b>Voice message, 1–2 min:</b> “My English story” — when you started, what happened, what you’re going to do now.<br>'
                    '2. <b>Watch one episode</b> of any series with English subtitles. Write down 5 phrases you like.<br>'
                    '3. <b>Write 3 sentences</b> with “I’ve never…” — true or false. I’ll guess!</div></div></div>',
          'notes': '⏱ 3 хв. Разом оберіть 2–3 фокуси курсу. Коротко скажіть, що почули: 2 сильні сторони + 2 зони росту (з листа діагностики).\nДомашнє 1 = її «історія» з читання й обговорення — на наступному уроці почніть саме з неї (і з виправлення типових помилок).'})

# 25 ---------- END
S.append({'end': 1, 'html': f'''<div class="hero" style="position:absolute;inset:0">
 <div class="endbig" style="margin-top:20px">Welcome back<br>to <em>English!</em></div>
 <div class="row" style="gap:16px;margin-top:26px"><div class="card" style="border:2px solid #F2B48C;font-size:30px;font-weight:800;padding:14px 26px">My stars today: <span class="k">★ <span class="fa"></span></span></div></div>
 <div class="lead" style="max-width:600px">See? It was all still there. 😉<br>See you next lesson!</div>
 <div class="row" style="gap:14px;margin-top:30px"><button class="nb" data-go="0">‹ Back to start</button></div>
 <div style="position:absolute;right:20px;top:0;width:400px">{pol("genius-tea", "you today, honestly", 4)}</div>
</div>''',
          'notes': 'Після уроку заповніть лист діагностики в плані уроку (teaching/lessons/…first-lesson-comeback…). Висновок про рівень + 3 пріоритети на наступні 4 уроки.'})


if __name__ == '__main__':
    os.makedirs(OUT + 'img', exist_ok=True)
    for f in sorted(USED):
        shutil.copy(MEMES + f + '.webp', OUT + 'img/' + f + '.webp')
    open(OUT + 'index.html', 'w').write(page('My English Comeback', 'first-lesson-comeback', S, XCSS, solo=True, quiet=True, theme='soft', hud_left=HUD, head=HEAD))
    print(OUT, len(S), 'slides,', len(USED), 'memes')
