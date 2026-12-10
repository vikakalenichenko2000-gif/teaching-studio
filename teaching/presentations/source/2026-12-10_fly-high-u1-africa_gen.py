"""Fly High · Unit 1 «He's from Africa» — short team deck: words, grammar (to be: I'm / you're / he's…, be from), spelling."""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lingo_show import B, R, end_slide, page, quiz  # noqa: E402

OUT = R + '2026-12-10_fly-high-u1-hes-from-africa_A1/'
S = []

WORDS = [('Africa', '🌍', 'Африка', 'Ziggy is from Africa.'), ('airport', '🛫', 'аеропорт', 'I’m at the airport.'),
         ('aunt', '👩', 'тітка', 'My aunt is my mum’s sister.'), ('uncle', '👨', 'дядько', 'My uncle is my dad’s brother.'),
         ('cousin', '🧒', 'двоюрідний брат / сестра', 'My cousin is my aunt’s son.'), ('holiday', '🏖️', 'канікули, відпустка', 'Ziggy is here on holiday.')]


def reveal(items, fs=22, pad=10):
    rows = ''.join(f'<div class="fix" style="grid-template-columns:minmax(0,1.3fr) minmax(0,1fr)"><div class="card qq" style="font-size:{fs}px;padding:{pad}px 16px">{a}</div>'
                   f'<div class="card good" style="font-size:{fs}px;padding:{pad}px 16px"><em>click to check</em><span>{b}</span></div></div>' for a, b in items)
    return f'<div class="g" style="gap:9px">{rows}</div><div class="row" style="margin-top:10px;justify-content:flex-end"><button class="nb go" data-all>SHOW ANSWERS</button></div>'


def flips(pairs, cols=3):
    cells = ''.join(f'<div class="card flip"><div class="v">{a}</div><div class="q">?</div><div class="a">{b}</div></div>' for a, b in pairs)
    return f'<div class="g" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cells}</div><div class="row" style="margin-top:14px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>'


# 1 TITLE
S.append({'html': '''<div style="position:absolute;inset:0">
 <div class="tag" style="display:inline-block">FLY HIGH · UNIT 1</div>
 <div style="font:800 88px/1.02 'Playfair Display',Georgia,serif;margin-top:22px;letter-spacing:-.02em">He’s from Africa!</div>
 <div class="m" style="font-size:24px;margin-top:14px">New words · I’m / you’re / he’s · Where are you from? · Spelling</div>
 <div class="row" style="margin-top:44px;gap:16px"><button class="nb go" data-go="1" style="height:58px;font-size:22px;padding:0 30px">Start ›</button><button class="nb" data-reset>New game: 0 : 0</button></div>
 <div class="m" style="margin-top:26px;font-size:16px;max-width:640px">Click a team at the top to choose who answers. Correct answer = +10 points. Wrong answer = the other team’s turn.</div>
 <img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:10px;bottom:-10px;height:560px">
</div>''', 'notes': '≈ 20–25 хв: слова (3 слайди) → граматика (4) → спелінг (3).\nКоманди A і B; правильна відповідь у квізі сама додає +10. Стрілки ← → гортають, F — повний екран.'})

# 2 WORDS
cards = ''.join(f'<div class="card" style="text-align:center;padding:14px 10px"><div style="font-size:64px;line-height:1.1">{e}</div>'
                f'<div class="row" style="justify-content:center;gap:8px;margin-top:6px"><b style="font-size:32px">{w}</b>'
                f'<button class="spk" data-say="{w}" aria-label="Listen: {w}">🔊</button></div>'
                f'<div class="m" style="font-size:17px;margin-top:4px" data-say="{ex}">{ex}</div>'
                f'<div style="font-size:15px;color:var(--mut,#6b6383);margin-top:4px">{ua}</div></div>' for w, e, ua, ex in WORDS)
S.append({'tag': 'NEW WORDS', 'title': 'Listen and repeat', 'sub': 'Click 🔊 — listen and say the word. Click the sentence to hear it.',
          'html': f'<div class="g c3" style="gap:14px">{cards}</div>',
          'notes': 'Хором: слово → речення. aunt [ɑːnt], uncle [ˈʌŋkl], cousin [ˈkʌzn] — звертайте увагу на вимову.\nПитання: Have you got an aunt? What’s your cousin’s name?'})

# 3 WORDS: flip UA → EN
S.append({'tag': 'NEW WORDS · MEMORY', 'title': 'How do you say it in English?', 'sub': 'Say the word, then click the card to check.',
          'html': flips([(f'{e} {ua}', f'<b style="font-size:30px">{w}</b>') for w, e, ua, _ in WORDS]),
          'notes': 'Команда по черзі: учень каже слово англійською, потім відкриває картку. Правильно — +10 кнопкою вгорі.'})

# 4 WORDS: team quiz
WQ = [('Your mum’s sister is your …', ['aunt', 'uncle', 'cousin'], 0, 'aunt'),
      ('Your dad’s brother is your …', ['cousin', 'uncle', 'aunt'], 1, 'uncle'),
      ('Your aunt’s son or daughter is your …', ['uncle', 'aunt', 'cousin'], 2, 'cousin'),
      ('Planes land and take off at the …', ['holiday', 'airport', 'Africa'], 1, 'airport'),
      ('No school! We go to the sea. We’re on …', ['holiday', 'airport', 'cousin'], 0, 'holiday'),
      ('Zebras and elephants live in …', ['airport', 'holiday', 'Africa'], 2, 'Africa')]
for i, (q, opts, ok, w) in enumerate(WQ):
    S.append({'tag': f'WORDS · TEAM GAME · {i + 1}/6', 'title': 'Choose the word', 'sub': 'Choose the team, then click the answer.',
              'html': quiz(f'w{i}', q.replace('…', B()), opts, ok, w, f'{w} — {[x for x in WORDS if x[0] == w][0][2]}', 'Look at the pictures on slide 2.', say=q.replace('…', w)),
              'notes': 'Правильна відповідь +10 автоматично, неправильна — хід іншої команди.'})

# 5 GRAMMAR: Learn
S.append({'tag': 'GRAMMAR · TO BE', 'title': 'I am → I’m', 'sub': 'Long form and short form. Say both!',
          'html': '''<div class="g c3" style="gap:14px">
<div class="card" style="font-size:30px;padding:18px"><b>I am</b> → <b class="k">I’m</b><div class="m" style="font-size:19px;margin-top:8px" data-say="I'm a tiger. I'm strong!">I’m a tiger. I’m strong!</div></div>
<div class="card" style="font-size:30px;padding:18px"><b>you / we / they are</b> → <b class="k">you’re · we’re · they’re</b><div class="m" style="font-size:19px;margin-top:8px" data-say="We're coming to the zoo.">We’re coming to the zoo.</div></div>
<div class="card" style="font-size:30px;padding:18px"><b>he / she / it is</b> → <b class="k">he’s · she’s · it’s</b><div class="m" style="font-size:19px;margin-top:8px" data-say="He's a zebra. It's a beautiful day!">He’s a zebra. It’s a beautiful day!</div></div>
</div>
<div class="card hi" style="margin-top:16px;font-size:20px"><b class="k">’</b> = a missing letter: I <s>a</s>m → I’m · he <s>i</s>s → he’s · they <s>a</s>re → they’re</div>''',
          'notes': 'Апостроф «з’їдає» літеру. Хором: I am — I’m, he is — he’s…\nПриклади з історії: It’s a beautiful day! I’m at the airport. He’s a zebra.'})

# 6 GRAMMAR: be from
S.append({'tag': 'GRAMMAR · BE FROM', 'title': 'Where are you from?', 'sub': 'Click a sentence to hear it. Then ask your friend!',
          'html': '''<div class="g c2" style="gap:14px">
<div class="card" style="font-size:26px;padding:18px;line-height:1.5"><div data-say="Where are you from?"><b class="k">Where are you from?</b></div>
<div data-say="I'm from Ukraine.">— I’m from Ukraine. 🇺🇦</div><div data-say="We're from Greece.">We’re from Greece. 🇬🇷</div><div data-say="They're from Argentina.">They’re from Argentina. 🇦🇷</div></div>
<div class="card" style="font-size:26px;padding:18px;line-height:1.5"><div data-say="Where's Ziggy from?"><b class="k">Where’s Ziggy from?</b></div>
<div data-say="He's from Africa.">— He’s from Africa. 🌍</div><div data-say="She's from England.">She’s from England. 🇬🇧</div><div data-say="He's from France.">He’s from France. 🇫🇷</div></div>
</div>
<div class="card hi" style="margin-top:16px;font-size:20px">Boy → <b>his</b> flag · Girl → <b>her</b> flag: <span data-say="Taras is from Ukraine. His flag is blue and yellow.">Taras is from Ukraine. <b>His</b> flag is blue and yellow.</span></div>''',
          'notes': 'Ланцюжок: учень питає сусіда Where are you from? — I’m from… Потім про друга: He’s / She’s from…\nHis / her — тільки як у підручнику (his flag / her flag).'})

# 7 GRAMMAR quiz am/is/are
GQ = [('I … from Ukraine.', 0, 'am'), ('Ziggy … a zebra.', 1, 'is'), ('We … at the airport.', 2, 'are'),
      ('My aunt and uncle … on holiday.', 2, 'are'), ('It … a beautiful day!', 1, 'is'), ('You … my cousin.', 2, 'are')]
for i, (q, ok, w) in enumerate(GQ):
    S.append({'tag': f'GRAMMAR · TEAM GAME · {i + 1}/6', 'title': 'am, is or are?', 'sub': 'Choose the team, then click the answer.',
              'html': quiz(f'g{i}', q.replace('…', B()), ['am', 'is', 'are'], ok, w, {'am': 'I → am', 'is': 'he / she / it → is', 'are': 'you / we / they → are'}[w],
                           'I → am · he/she/it → is · you/we/they → are', say=q.replace('…', w)),
              'notes': 'Після правильної відповіді попросіть сказати коротку форму: I’m / he’s / we’re…'})

# 8 GRAMMAR short forms flip
S.append({'tag': 'GRAMMAR · SHORT FORMS', 'title': 'Make it short!', 'sub': 'Say the short form, then click to check.',
          'html': flips([('I am from Kyiv.', 'I’m from Kyiv.'), ('He is my uncle.', 'He’s my uncle.'), ('She is my aunt.', 'She’s my aunt.'),
                         ('We are on holiday.', 'We’re on holiday.'), ('They are at the airport.', 'They’re at the airport.'), ('It is a zebra.', 'It’s a zebra.')]),
          'notes': 'Учень читає довгу форму і каже коротку. Відкрити картку — перевірити.'})

# 9 SPELLING: missing letters
S.append({'tag': 'SPELLING · 1', 'title': 'Missing letters', 'sub': 'Write the words in your notebook. Then click to check.',
          'html': reveal([('A f r _ c a 🌍', 'Afr<b class="k">i</b>ca'), ('a _ r p _ r t 🛫', 'a<b class="k">i</b>rp<b class="k">o</b>rt'),
                          ('a u _ t 👩', 'au<b class="k">n</b>t'), ('u n c _ e 👨', 'unc<b class="k">l</b>e'),
                          ('c _ u s _ n 🧒', 'c<b class="k">o</b>us<b class="k">i</b>n'), ('h _ l i d _ y 🏖️', 'h<b class="k">o</b>lid<b class="k">a</b>y')]),
          'notes': 'Пишуть у зошиті (онлайн — у чат), потім перевірка кліком. Africa — завжди з великої літери!'})

# 10 SPELLING: scrambled
S.append({'tag': 'SPELLING · 2', 'title': 'Mixed-up letters', 'sub': 'Put the letters in order. Then click to check.',
          'html': reveal([('t · n · u · a', 'aunt'), ('l · c · e · u · n', 'uncle'), ('s · n · i · u · c · o', 'cousin'),
                          ('p · i · o · t · r · a · r', 'airport'), ('d · l · y · i · h · o · a', 'holiday'), ('r · a · c · i · f · A', 'Africa')]),
          'notes': 'Командами на час: хто перший правильно склав слово — +10 (кнопкою вгорі).'})

# 11 SPELLING BEE
bee = ''.join(f'<div class="fix" style="grid-template-columns:minmax(0,1fr) minmax(0,1.4fr)"><div class="card qq" style="font-size:22px;padding:10px 16px">'
              f'<button class="spk" data-say="{w}" aria-label="Listen: word {i + 1}">🔊</button>&nbsp; Word {i + 1}</div>'
              f'<div class="card good" style="font-size:22px;padding:10px 16px"><em>click to check</em><span>{w} — {"-".join(w.upper())}</span></div></div>'
              for i, w in enumerate(['cousin', 'holiday', 'uncle', 'airport', 'aunt', 'Africa']))
S.append({'tag': 'SPELLING BEE', 'title': 'Listen and spell', 'sub': 'Click 🔊, listen, and spell the word letter by letter. Then click to check.',
          'html': f'<div class="g" style="gap:9px">{bee}</div><div class="row" style="margin-top:10px;justify-content:flex-end"><button class="nb go" data-all>SHOW ANSWERS</button></div>',
          'notes': 'Spelling bee: учень з команди називає слово по буквах англійською (c-o-u-s-i-n). Правильно — +10.\nНаприкінці: диктант з 6 слів у зошиті.'})

S.append(end_slide('Homework: write the 6 new words 3 times and 3 sentences: I’m from… · My aunt is… · My cousin is…'))

if __name__ == '__main__':
    os.makedirs(OUT + 'img', exist_ok=True)
    src = R + '2026-12-07_gateway4-u1-looks-present-tenses_B1plus/img/'
    for f in ('cat.webp', 'trophy.webp'):
        shutil.copy(src + f, OUT + 'img/' + f)
    open(OUT + 'index.html', 'w').write(page('He’s from Africa · Fly High Unit 1', 'fh-u1-africa', S))
    print(OUT, len(S), 'slides')
