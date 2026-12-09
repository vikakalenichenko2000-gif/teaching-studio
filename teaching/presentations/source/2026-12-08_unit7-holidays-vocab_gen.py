"""Unit 7 Vocabulary — Holidays! Interactive team-show deck on lingo_show (warming up + new words + practice + mini-test)."""
import os
import random
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lingo_show import B, R, end_slide, page, quiz  # noqa: E402

OUT = R + '2026-12-08_unit7-holidays-vocabulary_A2/'
S = []


def vcard(w, ipa, d, ua):
    return (f'<div class="card vc"><div class="row" style="gap:8px"><b class="w">{w}</b>'
            f'<button class="spk" data-say="{w}" aria-label="Listen: {w}">🔊</button><span class="ipa">{ipa}</span></div>'
            f'<div class="df"><span class="ex" data-say="{d}">{d}</span></div><div class="ua">{ua}</div></div>')


def vgrid(cards, cols=3):
    return f'<div class="g c{cols}" style="gap:12px">' + ''.join(vcard(*c) for c in cards) + '</div>'


def reveal(items, fs=20, pad=9, left='1.5fr', right='1fr'):
    rows = ''.join(f'<div class="fix" style="grid-template-columns:minmax(0,{left}) minmax(0,{right})"><div class="card qq" style="font-size:{fs}px;padding:{pad}px 16px">{a}</div>'
                   f'<div class="card good" style="font-size:{fs}px;padding:{pad}px 16px"><em>click to check</em><span>{b}</span></div></div>' for a, b in items)
    return f'<div class="g" style="gap:8px">{rows}</div><div class="row" style="margin-top:10px;justify-content:flex-end"><button class="nb go" data-all>SHOW ANSWERS</button></div>'


def flips(pairs, cols=3, cls='sm'):
    cells = ''.join(f'<div class="card flip {cls}"><div class="v">{a}</div><div class="q">?</div><div class="a">{b}</div></div>' for a, b in pairs)
    return f'<div class="g" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cells}</div><div class="row" style="margin-top:14px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>'


def bank(words):
    return '<div class="row" style="gap:10px;flex-wrap:wrap;margin-bottom:8px">' + ''.join(f'<span class="pill gold" style="padding:5px 14px;font-size:20px">{w}</span>' for w in words) + '</div>'


# 1 ---------- TITLE
S.append({'html': '''<div style="position:absolute;inset:0">
 <div class="tag" style="display:inline-block">UNIT 7 · VOCABULARY</div>
 <div style="font:800 92px/1.02 'Playfair Display',Georgia,serif;margin-top:22px;letter-spacing:-.02em">Holidays!</div>
 <div class="m" style="font-size:24px;margin-top:14px">What we do on holiday · How we travel · What we take with us</div>
 <div class="row" style="margin-top:44px;gap:16px"><button class="nb go" data-go="1" style="height:58px;font-size:22px;padding:0 30px">Start the show ›</button><button class="nb" data-reset>New game: 0 : 0</button></div>
 <div class="m" style="margin-top:26px;font-size:16px;max-width:640px">Click a team at the top to choose who answers. Correct answer = +10 points automatically. Wrong answer = the other team’s turn.</div>
 <img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:10px;bottom:-10px;height:560px">
</div>''', 'notes': 'Секції: Warming up ≈5 хв · New words ≈20 хв (слова + 5 вправ) · бонус: командна гра і міні-тест.\nКоманди A і B. Якщо учень один — Team A = учень, Team B = вчитель. Правильна відповідь у грі сама додає +10, неправильна передає хід. Бали правляться кнопками − / +. Стрілки ← → гортають слайди, F — повний екран.'})

# 2 ---------- WARMING UP: holiday chat
CHAT = ['Where did you go on your last holiday?', 'Sea or mountains? Why?', 'What do you always take with you on holiday?',
        'Did you travel by plane, train or car last summer?', 'What’s your dream holiday?', 'Do you like taking photos on holiday?']
S.append({'tag': 'WARMING UP · HOLIDAY CHAT · 3 MIN', 'title': 'Holiday chat', 'sub': 'Open a card and answer the question.',
          'html': flips([(f'Card {i + 1}', q) for i, q in enumerate(CHAT)], cols=3, cls=''),
          'notes': 'Holiday chat: 3 хв усно. Учень обирає картку (номер), відкриває і відповідає.\nПідтримувати Past Simple у відповідях про минулі канікули: I went… / We travelled by… / I took…'})

# 3 ---------- WARMING UP: holiday quiz T/F
TF = [('1. You need a passport to travel to another country.', '<b class="gr">TRUE</b>'),
      ('2. A ferry is a type of plane.', '<b style="color:var(--red)">FALSE</b> — it’s a boat'),
      ('3. Tourists often buy presents for their family.', '<b class="gr">TRUE</b>'),
      ('4. You can take photos with your phone.', '<b class="gr">TRUE</b>'),
      ('5. A suitcase is a place where planes land.', '<b style="color:var(--red)">FALSE</b> — it’s a big bag')]
S.append({'tag': 'WARMING UP · HOLIDAY QUIZ · 2 MIN', 'title': 'True or false?', 'sub': 'What do you think? Say TRUE or FALSE, then click to check.',
          'html': reveal(TF, fs=22, pad=11),
          'notes': 'Holiday quiz: 2 хв. Якщо учень не знає слів ferry чи suitcase — не пояснювати, а сказати, що зараз їх вивчимо.\nКлюч: 1 T · 2 F · 3 T · 4 T · 5 F.'})

# 4 ---------- NEW WORDS: activities
ACT = [('buy presents', '/baɪ ˈpreznts/', 'I always buy presents for my family.', 'купувати подарунки'),
       ('do water sports', '/duː ˈwɔːtə spɔːts/', 'We do water sports at the sea.', 'займатися водними видами спорту'),
       ('go camping', '/ɡəʊ ˈkæmpɪŋ/', 'We go camping in the mountains.', 'їздити в похід з наметом'),
       ('go sightseeing', '/ɡəʊ ˈsaɪtsiːɪŋ/', 'Tourists go sightseeing in Lviv.', 'оглядати визначні місця'),
       ('go to the beach', '/ɡəʊ tə ðə biːtʃ/', 'Let’s go to the beach after lunch!', 'ходити на пляж'),
       ('lie on the beach', '/laɪ ɒn ðə biːtʃ/', 'My mum loves to lie on the beach.', 'лежати на пляжі'),
       ('ride a bike', '/raɪd ə baɪk/', 'I ride a bike in the park.', 'кататися на велосипеді'),
       ('stay at a hotel', '/steɪ ət ə həʊˈtel/', 'We stayed at a hotel near the sea.', 'зупинятися в готелі'),
       ('take photos', '/teɪk ˈfəʊtəʊz/', 'Dad takes photos of everything!', 'фотографувати')]
S.append({'tag': 'NEW WORDS · 1 HOLIDAY ACTIVITIES', 'title': 'What do we do on holiday?', 'sub': 'Click 🔊 to listen. Read the example. Repeat.', 'ua': 1,
          'html': vgrid(ACT),
          'notes': 'Учень слухає (🔊), повторює, читає приклад уголос (клік по прикладу — озвучка).\nВимова: sightseeing /ˈsaɪtsiːɪŋ/. Кнопка Hide UA ховає переклад — перевірте, чи пам’ятають.'})

# 5-6 ---------- NEW WORDS: travel
TRAVEL = [('airport', '/ˈeəpɔːt/', 'Our plane leaves the airport at 9 a.m.', 'аеропорт'),
          ('coach', '/kəʊtʃ/', 'We went to Kraków by coach.', 'автобус (для далеких поїздок)'),
          ('ferry', '/ˈferi/', 'We took a ferry to the island.', 'пором'),
          ('flight', '/flaɪt/', 'The flight was three hours long.', 'рейс, переліт'),
          ('guidebook', '/ˈɡaɪdbʊk/', 'The guidebook has a lot of useful tips.', 'путівник'),
          ('map', '/mæp/', 'Can you find the hotel on the map?', 'мапа'),
          ('passport', '/ˈpɑːspɔːt/', 'Don’t forget your passport!', 'паспорт'),
          ('station', '/ˈsteɪʃn/', 'The train leaves the station at 6.', 'вокзал, станція'),
          ('suitcase', '/ˈsuːtkeɪs/', 'My suitcase is very heavy.', 'валіза'),
          ('ticket', '/ˈtɪkɪt/', 'I’ve got two tickets for the train.', 'квиток'),
          ('tour guide', '/ˈtʊə ɡaɪd/', 'The tour guide showed us the old town.', 'гід, екскурсовод'),
          ('tourist', '/ˈtʊərɪst/', 'There are a lot of tourists in summer.', 'турист')]
for part, words in ((1, TRAVEL[:6]), (2, TRAVEL[6:])):
    S.append({'tag': f'NEW WORDS · 2 TRAVEL WORDS · {part}/2', 'title': 'How do we travel?' if part == 1 else 'What do we take? Who do we meet?',
              'sub': 'Click 🔊 to listen. Read the example. Repeat.', 'ua': 1, 'html': vgrid(words),
              'notes': 'Учень читає вголос. Перевірити вимову: suitcase /ˈsuːtkeɪs/, guidebook, coach /kəʊtʃ/.\nVocabulary разом ≈ 7 хв (3 слайди).'})

# 7 ---------- EX 1: verbs
EX1 = [('1. I always ' + B() + ' presents for my family.', 'buy'), ('2. Do you like to ' + B() + ' water sports?', 'do'),
       ('3. Let’s ' + B() + ' camping in the mountains!', 'go'), ('4. I love to ' + B() + ' on the beach and read.', 'lie'),
       ('5. Can you ' + B() + ' a bike?', 'ride'), ('6. We ' + B() + ' at a hotel near the sea.', 'stay <span class="m">(or stayed)</span>'),
       ('7. Don’t forget to ' + B() + ' photos!', 'take')]
S.append({'tag': 'EXERCISE 1 · 2 MIN', 'title': 'Holiday activities: choose the verb', 'sub': 'Say the missing verb. Then click to check.',
          'html': bank(['do', 'lie', 'buy', 'take', 'stay', 'ride', 'go']) + reveal(EX1, fs=18, pad=3, left='2.2fr'),
          'notes': 'Drag words: 2 хв. Учень називає дієслово, клік — перевірка.\nКлюч: 1 buy · 2 do · 3 go · 4 lie · 5 ride · 6 stay (у прикладі на сторінці — stayed) · 7 take.'})

# 8 ---------- EX 2: match
PAIRS = [('airport', 'planes take off and land here'), ('coach', 'a big bus for long trips'), ('ferry', 'a boat for people and cars'),
         ('guidebook', 'a book with information for tourists'), ('passport', 'you need it to go to another country'),
         ('station', 'trains stop here'), ('suitcase', 'a big bag for your clothes'), ('tour guide', 'a person who shows tourists a city')]
tiles = [(w, k) for k, p in enumerate(PAIRS) for w in p]
random.Random(4).shuffle(tiles)
S.append({'tag': 'EXERCISE 2 · MATCHING GAME · 3 MIN', 'title': 'Word + meaning', 'sub': 'Click a word and its meaning. A pair = +10. Wrong = the other team’s turn.',
          'html': '<div class="match" id="m1">' + ''.join(f'<button class="mt" data-m="{k}" style="font-size:{22 if " " not in w or len(w) < 12 else 18}px">{w}</button>' for w, k in tiles) + '</div>',
          'notes': 'Matching: 3 хв. Пари: airport — planes take off and land here · coach — a big bus for long trips · ferry — a boat for people and cars · guidebook — a book with information for tourists · passport — you need it to go to another country · station — trains stop here · suitcase — a big bag for your clothes · tour guide — a person who shows tourists a city.'})

# 9 ---------- EX 3: sort
SORT = [('station', 'Transport &amp; places'), ('coach', 'Transport &amp; places'), ('tour guide', 'People'), ('guidebook', 'Things to take'),
        ('airport', 'Transport &amp; places'), ('suitcase', 'Things to take'), ('map', 'Things to take'), ('ticket', 'Things to take'),
        ('passport', 'Things to take'), ('tourist', 'People'), ('flight', 'Transport &amp; places'), ('ferry', 'Transport &amp; places')]
S.append({'tag': 'EXERCISE 3 · 2 MIN', 'title': 'Sort the words', 'sub': 'Transport &amp; places · Things to take · People — where does the word go? Click to check.',
          'html': '<div class="row" style="gap:12px;margin-bottom:12px">' + ''.join(f'<span class="pill {c}" style="padding:6px 16px;font-size:20px">{t}</span>' for t, c in [('Transport &amp; places', 'gold'), ('Things to take', 'lil'), ('People', 'oli')]) + '</div>'
                  + flips(SORT, cols=6),
          'notes': 'Sort the words: 2 хв. Ключ: Transport and places — station, coach, airport, flight, ferry · Things to take — guidebook, suitcase, map, ticket, passport · People — tour guide, tourist.\nflight — це подорож літаком, а не місце: якщо учень покладе його в іншу групу й пояснить, приймайте.'})

# 10 ---------- EX 4: spelling
SP = [('1. квиток', 'ticket'), ('2. валіза', 'suitcase'), ('3. паспорт', 'passport'), ('4. путівник', 'guidebook'),
      ('5. пором', 'ferry'), ('6. турист', 'tourist'), ('7. оглядати визначні місця — go ' + B(), 'sightseeing'), ('8. фотографувати — ' + B() + ' photos', 'take')]
S.append({'tag': 'EXERCISE 4 · SPELLING · 3 MIN', 'title': 'Spelling check', 'sub': 'Write the word in English (notebook or chat). Then click to check the spelling.',
          'html': '<div class="g c2" style="gap:8px 18px">' + ''.join(f'<div class="fix" style="grid-template-columns:minmax(0,1.4fr) minmax(0,1fr)"><div class="card qq" style="font-size:19px;padding:9px 14px">{a}</div><div class="card good" style="font-size:20px;padding:9px 14px"><em>click to check</em><span>{b}</span></div></div>' for a, b in SP)
                  + '</div><div class="row" style="margin-top:12px;justify-content:flex-end"><button class="nb go" data-all>SHOW ANSWERS</button></div>',
          'notes': 'Spelling: 3 хв. Учень пише слово (зошит / чат), потім звіряємо по буквах.\nКлюч: ticket · suitcase · passport · guidebook · ferry · tourist · sightseeing · take.'})

# 11-14 ---------- TEAM GAME
Q = [('q1', 'Don’t forget your ' + B() + '! You need it at the airport.', ['guidebook', 'passport', 'coach'], 1, 'passport', 'You need a passport to go to another country.', 'паспорт', 'Do not forget your passport! You need it at the airport.'),
     ('q2', 'We took a ' + B() + ' to the island. It carries people and cars.', ['ferry', 'flight', 'station'], 0, 'ferry', 'A ferry is a boat for people and cars.', 'пором', 'We took a ferry to the island.'),
     ('q3', 'The ' + B() + ' showed us the old town.', ['tourist', 'tour guide', 'map'], 1, 'tour guide', 'A tour guide shows tourists a city.', 'гід', 'The tour guide showed us the old town.'),
     ('q4', 'In Lviv we went ' + B() + ': we saw the Opera House and the old churches.', ['camping', 'sightseeing', 'water sports'], 1, 'sightseeing', 'go sightseeing = visit famous places', 'оглядати визначні місця', 'In Lviv we went sightseeing.'),
     ('q5', 'My ' + B() + ' is very heavy — there are too many clothes in it!', ['ticket', 'suitcase', 'airport'], 1, 'suitcase', 'A suitcase is a big bag for your clothes.', 'валіза', 'My suitcase is very heavy.'),
     ('q6', 'We didn’t go by plane. We went by ' + B() + ' — a big bus for long trips.', ['coach', 'ferry', 'flight'], 0, 'coach', 'A coach is a big bus for long trips.', 'автобус для далеких поїздок', 'We went by coach.')]
for i, (qid, sent, opts, ok, fill, why, hint, say) in enumerate(Q):
    S.append({'tag': f'TEAM GAME · {i + 1}/6 · 10 POINTS', 'title': 'Choose the correct word', 'sub': 'Choose the team at the top, then click the answer.',
              'html': quiz(qid, sent, opts, ok, fill, why, hint, say),
              'notes': 'Командна гра: правильна відповідь +10 автоматично, неправильна — хід іншої команди. Кнопка 🔊 у реченні після відповіді озвучує речення.'})

# 15 ---------- EX 5: your perfect holiday
PERF = ['Do you prefer to go camping or stay at a hotel?', 'What do you put in your suitcase?', 'Do you like to go sightseeing? Where?',
        'Train, coach, plane or ferry — what’s your favourite?', 'What presents do you buy on holiday?']
S.append({'tag': 'EXERCISE 5 · SPEAKING · 3 MIN', 'title': 'Your perfect holiday', 'sub': 'Open a card and answer with the new words. Full sentences, please!',
          'html': flips([(f'Card {i + 1}', q) for i, q in enumerate(PERF)] + [('Bonus', 'Describe your perfect holiday in 3 sentences.')], cols=3, cls='')
                  + '<div class="card hi" style="margin-top:6px;font-size:18px"><b class="k">Help:</b> I prefer to … because … · I always put … in my suitcase. · My favourite is the … because … · I usually buy … for …</div>',
          'notes': 'Your perfect holiday: 3 хв усно, повними реченнями, з новими словами.\nBonus — для сильних учнів.'})

# 16 ---------- MINI-TEST
MT = [('1. A big bag for your clothes', 'suitcase'), ('2. You need it to go to another country', 'passport'), ('3. Planes take off and land here', 'airport'),
      ('4. I always ' + B() + ' photos on holiday.', 'take'), ('5. We ' + B() + ' at a hotel near the sea last summer.', 'stayed'),
      ('6. Let’s go ' + B() + ' in the old town!', 'sightseeing'), ('7. путівник = ?', 'guidebook')]
S.append({'tag': 'MINI-TEST · 5 MIN', 'title': 'Check yourself', 'sub': 'Write the answers in your notebook. Then click to check.',
          'html': reveal(MT, fs=19, pad=7),
          'notes': 'Міні-тест: учні пишуть відповіді в зошиті (онлайн — у чат), потім перевіряємо кліком по рядку або SHOW ANSWERS.\n6–7 правильних — Lingo Coin.'})

# 17 ---------- END
S.append(end_slide('Winners get Lingo Coins. Homework: the worksheet “Holidays!” (PDF) and 5 sentences about your last holiday with the new words.'))

if __name__ == '__main__':
    os.makedirs(OUT + 'img', exist_ok=True)
    src = R + '2026-12-07_gateway4-u1-looks-present-tenses_B1plus/img/'
    for f in ('cat.webp', 'trophy.webp'):
        shutil.copy(src + f, OUT + 'img/' + f)
    open(OUT + 'index.html', 'w').write(page('Holidays Vocabulary Show', 'u7-holidays-vocab', S, theme='dark'))
    print(OUT, len(S), 'slides')
