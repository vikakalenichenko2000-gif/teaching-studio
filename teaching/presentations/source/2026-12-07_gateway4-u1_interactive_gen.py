"""Gateway B1+ (Gateway 4) Unit 1: personality warm-up, appearance + synonyms vocabulary,
Present Simple vs Present Continuous review. Interactive artifact deck built on lingo_show."""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lingo_show import B, R, end_slide, page, quiz  # noqa: E402

OUT = R + '2026-12-07_gateway4-u1-looks-present-tenses_B1plus/'
S = []


def vcard(w, ipa, d, ua, syn=None):
    chip = f'<span class="syn">≈ {syn}</span>' if syn else ''
    return (f'<div class="card vc"><div class="row" style="gap:8px"><b class="w">{w}</b>'
            f'<button class="spk" data-say="{w}" aria-label="Listen: {w}">🔊</button><span class="ipa">{ipa}</span>{chip}</div>'
            f'<div class="df">{d}</div><div class="ua">{ua}</div></div>')


def vgrid(cards, cols=4):
    return f'<div class="g c{cols}" style="gap:14px">' + ''.join(vcard(*c) for c in cards) + '</div>'


def reveal(items, btn='SHOW ANSWERS', fs=20, pad=10):
    rows = ''.join(f'<div class="fix" style="grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)"><div class="card qq" style="font-size:{fs}px;padding:{pad}px 16px">{a}</div>'
                   f'<div class="card good" style="font-size:{fs}px;padding:{pad}px 16px"><em>click to check</em><span>{b}</span></div></div>' for a, b in items)
    return f'<div class="g" style="gap:10px">{rows}</div><div class="row" style="margin-top:12px;justify-content:flex-end"><button class="nb go" data-all>{btn}</button></div>'


def ex(text, say):
    return f'<span class="ex" data-say="{say}">{text}</span>'


def qslide(qid, tag, sent, opts, ok, fill, why, hint, say, notes, cls='c3', title='Choose the correct answer'):
    S.append({'tag': tag + ' · 10 POINTS', 'title': title, 'sub': 'Choose the team at the top, then click the answer.',
              'html': quiz(qid, sent, opts, ok, fill, why, hint, say, cls), 'notes': notes})


# 1 ---------- TITLE
S.append({'html': '''<div style="position:absolute;inset:0">
 <div class="tag" style="display:inline-block">GATEWAY B1+ · UNIT 1</div>
 <div style="font:800 80px/1.02 'Playfair Display',Georgia,serif;margin-top:22px;letter-spacing:-.02em">Looks &amp;<br>Present Tenses</div>
 <div class="m" style="font-size:23px;margin-top:14px">Personality warm-up · Appearance · Synonyms<br>Present Simple vs Present Continuous</div>
 <div class="row" style="margin-top:40px;gap:16px"><button class="nb go" data-go="1" style="height:58px;font-size:22px;padding:0 30px">Start the show ›</button><button class="nb" data-reset>New game: 0 : 0</button></div>
 <div class="m" style="margin-top:24px;font-size:16px;max-width:640px">Click a team at the top to choose who answers. Correct answer = +10 points automatically. Wrong answer = the other team’s turn.</div>
 <img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:10px;bottom:-10px;height:560px">
</div>''', 'notes': 'Урок ≈ 60 хв: warming up 5 · лексика 20 · граматика 15 · практика 8 · текст 7 · говоріння й міні-тест 5–7.\nКоманди: група ділиться на A і B. Якщо учень один — Team A = учень, Team B = вчитель (або котик Lingo).\nПравильна відповідь сама додає 10 балів, неправильна передає хід. Бали можна правити кнопками − / +. Стрілки ← → гортають слайди.'})

# 2 ---------- WARM-UP 1: personality situations
SIT = [('She always tells everyone what to do.', 'bossy'), ('He never gets angry, even in a long queue.', 'patient'),
       ('She talks and talks and talks…', 'talkative'), ('He thinks he’s better than everyone else.', 'arrogant'),
       ('She always does what she promises.', 'reliable'), ('He loves parties and meeting new people.', 'outgoing'),
       ('She never gives up, even when it’s hard.', 'determined'), ('His room and his notes are always perfect.', 'tidy / well-organised')]
S.append({'tag': 'WARMING UP · PERSONALITY · 3 MIN', 'title': 'What are they like?', 'sub': 'Read the situation, say the adjective, then click to check. You know these words!',
          'html': '<div class="g c4">' + ''.join(f'<div class="card flip sm"><div class="v">{a}</div><div class="q">?</div><div class="a">{b}</div></div>' for a, b in SIT)
                  + '</div><div class="row" style="margin-top:16px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>',
          'notes': 'Повторення слів personality (учні їх уже знають). Команди по черзі називають прикметник, клік — перевірка, бал — кнопкою +.\nБонус: назвіть протилежне слово (patient ↔ impatient, outgoing ↔ shy, tidy ↔ untidy/messy).'})

# 3 ---------- WARM-UP 2: personality roulette
PERS = ['affectionate', 'arrogant', 'artistic', 'bossy', 'cheerful', 'clever', 'confident', 'determined', 'easy-going', 'energetic',
        'generous', 'hard-working', 'impatient', 'likeable', 'lively', 'loyal', 'optimistic', 'outgoing', 'patient', 'reliable',
        'sensible', 'sensitive', 'serious', 'shy', 'talkative', 'tidy', 'well-organised']
S.append({'tag': 'WARMING UP · SPEAKING · 2 MIN', 'title': 'Personality roulette', 'sub': 'Spin! Use the word in a sentence about you, a friend or a famous person.',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:22px">'
                  '<div class="card hi" style="display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;height:330px">'
                  '<div class="spinout">ready?</div>'
                  f'<button class="nb go" data-spin="{"|".join(PERS)}" style="height:56px;font-size:22px;padding:0 34px">Spin the word</button></div>'
                  '<div class="card" style="font-size:21px;line-height:1.7"><b class="k">Say it!</b><br>I think I’m quite … because …<br>My best friend is really … .<br>I’m not very … — I …<br>… is a very … person. He/She always …'
                  '<div class="ua" style="margin-top:10px">Склади речення з прикладом: чому ти так думаєш?</div></div></div>',
          'notes': 'Кнопка Spin обирає випадкове слово з усіх 27 (і вимовляє його). Учень складає речення з прикладом.\nДля сильних: використати Present Simple з always / usually / never (готуємо граматику уроку).'})

# 4 ---------- VOCAB: build & height
S.append({'tag': 'VOCABULARY · 1 PHYSICAL APPEARANCE', 'title': 'Build &amp; height', 'sub': 'Click 🔊 to listen. Repeat. Mind the stress ( ˈ ).', 'ua': 1,
          'html': vgrid([('stocky', '/ˈstɒki/', 'short, with a wide, strong body', 'кремезний, присадкуватий'),
                         ('strong', '/strɒŋ/', 'with a lot of physical power', 'сильний'),
                         ('thin', '/θɪn/', 'with very little fat on the body', 'худий'),
                         ('well-built', '/ˌwel ˈbɪlt/', 'big and strong, with a lot of muscle', 'статурний, міцної статури'),
                         ('tall', '/tɔːl/', 'taller than most people', 'високий'),
                         ('medium-height', '/ˌmiːdiəm ˈhaɪt/', 'not tall and not short', 'середнього зросту'),
                         ('short', '/ʃɔːt/', 'shorter than most people', 'низький, невисокий')])
                  + '<div class="card hi" style="margin-top:14px;font-size:19px"><b class="k">Build</b> = the shape and size of your body. ' + ex('He’s tall and well-built.', 'He is tall and well-built.') + ' · ' + ex('She’s medium-height and quite thin.', 'She is medium height and quite thin.') + '<div class="ua">Build — статура, будова тіла.</div></div>',
          'notes': 'Учні слухають (🔊), повторюють хором, потім читають дефініцію англійською. Переклад можна сховати кнопкою Hide UA і перевірити, чи пам’ятають.\nПитання: Who in your family is tall? Is anyone well-built?'})

# 5 ---------- VOCAB: hair colour & style
S.append({'tag': 'VOCABULARY · 1 PHYSICAL APPEARANCE', 'title': 'Hair: colour &amp; style', 'sub': 'Click 🔊 to listen. Repeat. Mind the stress ( ˈ ).', 'ua': 1,
          'html': vgrid([('dark', '/dɑːk/', 'black or dark brown', 'темне (волосся), темноволосий'),
                         ('fair', '/feə/', 'light-coloured (hair or skin)', 'світле, світловолосий'),
                         ('blonde', '/blɒnd/', 'pale yellow or golden', 'біляве, світле (блонд)'),
                         ('bald', '/bɔːld/', 'with little or no hair on the head', 'лисий'),
                         ('straight', '/streɪt/', 'with no curls or waves', 'пряме'),
                         ('wavy', '/ˈweɪvi/', 'with soft curves, like waves', 'хвилясте'),
                         ('curly', '/ˈkɜːli/', 'with lots of small curls (rings)', 'кучеряве'),
                         ('spiky', '/ˈspaɪki/', 'short and standing up in sharp points', 'стирчаче «їжачком»')]),
          'notes': 'bald — це про людину, не про волосся: He’s bald. (не «He has bald hair»).\nfair — і про волосся, і про шкіру (fair skin). blonde — частіше про жінок, але можна й про чоловіків.\nГра: учитель описує когось у класі / відомого персонажа, учні вгадують.'})

# 6 ---------- VOCAB: hair length, beard, moustache + order
S.append({'tag': 'VOCABULARY · 1 PHYSICAL APPEARANCE', 'title': 'Hair length, beard &amp; moustache', 'sub': 'Click 🔊 to listen. Then make a description in the right order.', 'ua': 1,
          'html': '<div class="g" style="grid-template-columns:minmax(0,1.9fr) minmax(0,1fr);gap:16px"><div class="g c2" style="gap:14px">'
                  + ''.join(vcard(*c) for c in [('long', '/lɒŋ/', 'reaching past the shoulders', 'довге'),
                                                ('medium-length', '/ˌmiːdiəm ˈleŋθ/', 'not long and not short (about the shoulders)', 'середньої довжини'),
                                                ('short', '/ʃɔːt/', 'not long; above the ears or the neck', 'коротке'),
                                                ('beard', '/bɪəd/', 'hair on a man’s chin and cheeks', 'борода'),
                                                ('moustache', '/məˈstɑːʃ/', 'hair above a man’s top lip', 'вуса')])
                  + '</div><div class="card hi" style="border-color:var(--gold);font-size:19px;line-height:1.55"><b class="k">ORDER</b><br>'
                  '<span class="pill gold" style="padding:2px 8px">length</span> → <span class="pill lil" style="padding:2px 8px">style</span> → <span class="pill oli" style="padding:2px 8px">colour</span> + hair<br><br>'
                  + ex('She’s got long straight dark hair.', 'She has got long straight dark hair.') + '<br>'
                  + ex('He’s got short spiky blonde hair.', 'He has got short spiky blonde hair.') + '<br>'
                  + ex('My dad’s got a short dark beard.', 'My dad has got a short dark beard.')
                  + '<div class="ua" style="margin-top:8px">Порядок: довжина → форма → колір. Ці слова підходять і для бороди та вусів.</div></div></div>',
          'notes': 'Кожен учень описує своє волосся в правильному порядку: I’ve got medium-length wavy dark hair.\nЗверніть увагу: beard / moustache теж описуємо так само: a long grey beard, a thin moustache.'})

# 7 ---------- VOCAB: general looks
S.append({'tag': 'VOCABULARY · 1 PHYSICAL APPEARANCE', 'title': 'General: how good-looking?', 'sub': 'Click 🔊 to listen. From “ordinary” to “wow!”', 'ua': 1,
          'html': vgrid([('plain', '/pleɪn/', 'not attractive, but not ugly; ordinary-looking', 'непоказний, звичайної зовнішності'),
                         ('cute', '/kjuːt/', 'pretty and sweet (babies, pets, young people)', 'милий, симпатичний'),
                         ('pretty', '/ˈprɪti/', 'nice to look at (usually girls and women)', 'гарненька, симпатична'),
                         ('attractive', '/əˈtræktɪv/', 'pleasant to look at', 'привабливий'),
                         ('good-looking', '/ˌɡʊd ˈlʊkɪŋ/', 'attractive (men and women)', 'вродливий, гарний'),
                         ('gorgeous', '/ˈɡɔːdʒəs/', 'extremely attractive', 'неймовірно гарний, розкішний')], cols=3)
                  + '<div class="row" style="margin-top:14px;gap:10px;font-weight:800;font-size:19px"><span class="m">scale:</span><span class="pill wht">plain</span>→<span class="pill oli">cute · pretty</span>→<span class="pill lil">attractive · good-looking</span>→<span class="pill gold">gorgeous</span></div>',
          'notes': 'Шкала від «звичайний» до «вау». Питання: Which word can you use about a puppy? (cute) About a film star? (gorgeous).\nplain — ввічливий спосіб сказати «не дуже гарний»; краще не казати так про співрозмовника 🙂'})

# 8 ---------- QUIZ: hair order
qslide('v1', 'VOCABULARY · ROUND 1', f'She’s got {B()} hair.', ['dark long straight', 'long straight dark', 'straight dark long'], 1, 'long straight dark',
       'length → style → colour + hair', 'Start with the length.', 'She has got long straight dark hair.', 'Правило: довжина → форма → колір. Попросіть учня описати так своє волосся.')

# 9 ---------- ODD ONE OUT
S.append({'tag': 'VOCABULARY · ODD ONE OUT · 3 MIN', 'title': 'Which word doesn’t belong?', 'sub': 'Say the odd one out and WHY. Then click to check.',
          'html': reveal([('curly · wavy · stocky · straight', '<b>stocky</b> — it’s about build, the others are hair'),
                          ('tall · bald · short · medium-height', '<b>bald</b> — the others are about height'),
                          ('calm · relaxed · easy-going · impatient', '<b>impatient</b> — the others mean “not worried”'),
                          ('bright · clever · intelligent · elderly', '<b>elderly</b> — the others mean “smart”')], btn='Show all', fs=22),
          'notes': 'Команда називає зайве слово й пояснює чому (англійською). За правильне пояснення — +10 кнопкою +.'})

# 10 ---------- SYNONYMS 1
S.append({'tag': 'VOCABULARY · 3 SYNONYMS', 'title': 'Synonyms: looks, age &amp; mind', 'sub': '≈ = similar meaning. Click 🔊 to listen.', 'ua': 1,
          'html': vgrid([('beautiful', '/ˈbjuːtɪfl/', 'very attractive', 'гарна, прекрасна', 'gorgeous'),
                         ('handsome', '/ˈhænsəm/', 'attractive (usually about men)', 'вродливий (про чоловіка)', 'good-looking'),
                         ('slim', '/slɪm/', 'thin in an attractive way', 'стрункий', 'thin'),
                         ('elderly', '/ˈeldəli/', 'a polite word for old (about people)', 'літній', 'old'),
                         ('old', '/əʊld/', 'has lived or existed for a long time', 'старий', 'elderly'),
                         ('bright', '/braɪt/', 'quick to learn and understand', 'кмітливий, тямущий', 'clever'),
                         ('intelligent', '/ɪnˈtelɪdʒənt/', 'good at thinking and understanding', 'розумний', 'clever'),
                         ('childish', '/ˈtʃaɪldɪʃ/', 'behaving like a little kid (negative)', 'ребячливий, «як мала дитина»', 'immature'),
                         ('immature', '/ˌɪməˈtʃʊə/', 'not behaving like an adult yet', 'незрілий', 'childish')], cols=3),
          'notes': 'Повна чи часткова синонімія: деякі слова схожі, але не однакові (наступний слайд — «Be careful!»).\nbright має ще значення «яскравий»: a bright colour. Тут — про розум: a bright student.'})

# 11 ---------- SYNONYMS 2
S.append({'tag': 'VOCABULARY · 3 SYNONYMS', 'title': 'Synonyms: mood &amp; people', 'sub': '≈ = similar meaning. Click 🔊 to listen.', 'ua': 1,
          'html': vgrid([('calm', '/kɑːm/', 'not worried, angry or excited', 'спокійний', 'relaxed'),
                         ('relaxed', '/rɪˈlækst/', 'not stressed or nervous', 'розслаблений, невимушений', 'easy-going'),
                         ('happy', '/ˈhæpi/', 'feeling good and pleased', 'щасливий', 'cheerful'),
                         ('glad', '/ɡlæd/', 'pleased about something', 'радий', 'happy'),
                         ('friendly', '/ˈfrendli/', 'nice and pleasant to people', 'дружній, привітний', 'kind'),
                         ('sociable', '/ˈsəʊʃəbl/', 'enjoys meeting and being with people', 'товариський', 'outgoing'),
                         ('kind', '/kaɪnd/', 'caring and helpful to others', 'добрий', 'generous'),
                         ('difficult', '/ˈdɪfɪkəlt/', 'not easy (to do or to deal with)', 'важкий, складний', 'hard'),
                         ('hard', '/hɑːd/', 'not easy', 'важкий', 'difficult')], cols=3),
          'notes': 'calm у слові вимовляємо без l: /kɑːm/. sociable — /ˈsəʊʃəbl/.\nПитання: Are you calm before tests? Who is the most sociable person you know?'})

# 12 ---------- PARTIAL SYNONYMS
CARE = [('handsome', 'pretty', ex('a handsome man', 'a handsome man') + ' · ' + ex('a pretty girl', 'a pretty girl'), 'good-looking / attractive → about both', 'handsome — зазвичай про чоловіків, pretty — про дівчат'),
        ('slim', 'thin', ex('You look slim! 👍', 'You look slim!') + ' <span class="m">compliment</span>', 'He’s too thin. 😐 <span class="m">can sound negative</span>', 'slim — компліментарне, thin — нейтральне або негативне'),
        ('elderly', 'old', ex('an elderly lady', 'an elderly lady') + ' <span class="m">polite</span>', 'an old phone ✓ · <span class="r">✗ an elderly phone</span>', 'elderly — тільки про людей і ввічливо'),
        ('glad', 'happy', ex('I’m glad you came.', 'I am glad you came.'), '<span class="r">✗ a glad girl</span> → a happy girl', 'glad не ставимо перед іменником'),
        ('childish', 'immature', ex('Stop being so childish!', 'Stop being so childish!'), ex('He’s 16 but still a bit immature.', 'He is sixteen but still a bit immature.'), 'обидва негативні: «як дитина» / «ще не дорослий»')]
S.append({'tag': 'PARTIAL SYNONYMS · BE CAREFUL!', 'title': 'Similar… but not the same', 'sub': 'Click an example to hear it.', 'ua': 1,
          'html': '<div class="g" style="gap:10px">' + ''.join(
              f'<div class="card row" style="padding:9px 14px;gap:16px"><div style="width:200px;flex:none"><span class="pill gold" style="padding:3px 9px">{a}</span> <span class="pill lil" style="padding:3px 9px">{b}</span></div>'
              f'<div style="flex:1;font-size:19px">{e1}<br>{e2}</div><div class="ua" style="width:300px;flex:none">{u}</div></div>' for a, b, e1, e2, u in CARE) + '</div>',
          'notes': 'Часткові синоніми — схоже значення, але різне вживання. Попросіть учнів придумати своє речення до кожної пари.'})

# 13 ---------- MATCH GAME
PAIRS = [('slim', 'thin'), ('bright', 'clever'), ('calm', 'relaxed'), ('childish', 'immature'), ('difficult', 'hard'), ('elderly', 'old'), ('sociable', 'outgoing'), ('glad', 'happy')]
tiles = [(w, k) for k, p in enumerate(PAIRS) for w in p]
random.Random(7).shuffle(tiles)
S.append({'tag': 'VOCABULARY GAME · SYNONYM PAIRS', 'title': 'Find the pairs', 'sub': 'Click two words with a similar meaning. A pair = +10. Wrong = the other team’s turn.',
          'html': '<div class="match" id="m1">' + ''.join(f'<button class="mt" data-m="{k}">{w}</button>' for w, k in tiles) + '</div>',
          'notes': 'Команди по черзі шукають пари синонімів: правильна пара сама додає +10, помилка передає хід.\nПари: slim–thin, bright–clever, calm–relaxed, childish–immature, difficult–hard, elderly–old, sociable–outgoing, glad–happy.'})

# 14 ---------- DEFINITIONS -> WORD
DEFS = [('with little or no hair on the head', 'bald'), ('short, with a wide, strong body', 'stocky'), ('hair above a man’s top lip', 'moustache'),
        ('extremely attractive', 'gorgeous'), ('hair with soft curves, like waves', 'wavy'), ('not tall and not short', 'medium-height'),
        ('not attractive, but not ugly', 'plain'), ('enjoys meeting and being with people', 'sociable')]
S.append({'tag': 'VOCABULARY GAME · WHAT’S THE WORD?', 'title': 'Definition → word', 'sub': 'Teams take turns: say the word, then click to check. Correct = +10 (use the + button).',
          'html': '<div class="g c4">' + ''.join(f'<div class="card flip sm"><div class="v">{a}</div><div class="q">?</div><div class="a">{b}</div></div>' for a, b in DEFS)
                  + '</div><div class="row" style="margin-top:16px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>',
          'notes': 'Учитель читає дефініцію, команда називає слово. Можна ускладнити: назвати слово + вжити його в реченні.'})

# 15 ---------- QUIZ glad/happy
qslide('v2', 'VOCABULARY · ROUND 2', f'It was her birthday, so she was a very {B()} girl.', ['glad', 'happy'], 1, 'happy',
       '“glad” is not used before a noun: a happy girl.', 'Look: there is a noun after the gap.', 'It was her birthday, so she was a very happy girl.',
       'Частковий синонім: glad не вживаємо перед іменником. I’m glad ✓, a glad girl ✗.', cls='c2')

# 16 ---------- GRAMMAR: Present Simple
PSF = [('+', 'grn', 'I / you / we / they <b class="k">watch</b><br>he / she / it <b class="k">watches</b>'),
       ('−', 'redb', 'I <b class="k">don’t</b> (do not) watch<br>she <b class="k">doesn’t</b> (does not) watch'),
       ('?', 'lil', '<b class="k">Do</b> you watch …?<br><b class="k">Does</b> he watch …?'),
       ('✓✗', 'oli', 'Yes, I <b class="k">do</b>. · No, I <b class="k">don’t</b>.<br>Yes, she <b class="k">does</b>. · No, she <b class="k">doesn’t</b>.')]
PSU = [('1', 'Regular habits &amp; routines', 'I go to the gym on Mondays and Fridays.', 'регулярні звички й розпорядок'),
       ('2', 'Things that are always or generally true', 'A lot of teenagers play video games.', 'те, що правда завжди або загалом'),
       ('3', 'General &amp; scientific facts', 'Cats sleep about 15 hours a day.', 'загальні й наукові факти')]
S.append({'tag': 'GRAMMAR · PRESENT SIMPLE', 'title': 'Present Simple: habits, truths, facts', 'sub': 'he / she / it → verb + <b class="k">-s</b> · click an example to hear it',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:18px"><div class="g" style="gap:10px">'
                  + ''.join(f'<div class="row"><div class="pill {c}" style="width:64px;height:76px;display:grid;place-items:center;font-size:26px;flex:none">{s}</div><div class="card" style="flex:1;font-size:19px;line-height:1.4;padding:10px 14px">{t}</div></div>' for s, c, t in PSF)
                  + '</div><div class="g" style="gap:10px">'
                  + ''.join(f'<div class="card hi" style="padding:10px 16px"><div class="lbl">USE {n}</div><div style="font-size:20px;font-weight:800">{h}</div><div style="font-size:19px">{ex(e, e)}</div><div class="ua">{u}</div></div>' for n, h, e, u in PSU)
                  + '</div></div>',
          'notes': 'Правило з підручника (Grammar reference): Present Simple — звички й розпорядок, те, що правда завжди/загалом, загальні та наукові факти.\nПеревірка: учень називає 1 свою звичку, 1 загальну істину, 1 факт.\nНагадайте -s/-es: watches, goes, does, studies.'})

# 17 ---------- GRAMMAR: Present Continuous
PCF = [('+', 'grn', 'I<b class="k">’m</b> · she<b class="k">’s</b> · we<b class="k">’re</b> read<b class="k">ing</b>'),
       ('−', 'redb', 'he <b class="k">isn’t</b> · they <b class="k">aren’t</b> listen<b class="k">ing</b>'),
       ('?', 'lil', '<b class="k">Are</b> you joking? <b class="k">Is</b> she sleeping?'),
       ('✓✗', 'oli', 'Yes, I <b class="k">am</b>. · No, they <b class="k">aren’t</b>.')]
PCU = [('Happening now / around now', 'Sorry, I can’t talk — I’m doing a test.', 'зараз або приблизно зараз'),
       ('Temporary actions &amp; situations', 'My dad’s working from home this month.', 'тимчасові дії й ситуації'),
       ('Changing situations', 'My English is getting better and better!', 'ситуації, що змінюються'),
       ('Very often + annoying (always)', 'My sister is always taking my hoodies!', 'часто повторюється й дратує')]
S.append({'tag': 'GRAMMAR · PRESENT CONTINUOUS', 'title': 'Present Continuous: now &amp; for now', 'sub': 'am / is / are + verb-<b class="k">ing</b> · now · at the moment · currently · today · this week',
          'html': '<div class="g" style="grid-template-columns:minmax(0,.9fr) minmax(0,1.2fr);gap:18px"><div class="g" style="gap:10px;align-content:start">'
                  + ''.join(f'<div class="row"><div class="pill {c}" style="width:64px;height:62px;display:grid;place-items:center;font-size:26px;flex:none">{s}</div><div class="card" style="flex:1;font-size:19px;padding:10px 14px">{t}</div></div>' for s, c, t in PCF)
                  + '</div><div class="g c2" style="gap:10px">'
                  + ''.join(f'<div class="card hi" style="padding:10px 14px"><div class="lbl">USE {i + 1}</div><div style="font-size:18px;font-weight:800;line-height:1.25">{h}</div><div style="font-size:18px;margin-top:4px">{ex(e, e)}</div><div class="ua">{u}</div></div>' for i, (h, e, u) in enumerate(PCU))
                  + '</div></div>',
          'notes': 'Правило з підручника: Present Continuous — дії зараз або приблизно зараз; тимчасові дії й ситуації; ситуації, що змінюються; дії, які повторюються дуже часто й дратують (always + -ing).\nМаркери: now, at the moment, currently.\nПеревірка: What are you doing at the moment? What are you working on this week?'})

# 18 ---------- GRAMMAR: frequency
SC = ['always', 'usually', 'often', 'sometimes', 'rarely', 'never']
S.append({'tag': 'GRAMMAR · FREQUENCY', 'title': 'How often? Where does it go?', 'sub': 'Adverbs &amp; expressions of frequency · click an example to hear it',
          'html': '<div class="row" style="gap:8px;margin-bottom:14px"><span class="m" style="font-weight:800">100%</span>'
                  + ''.join(f'<span class="pill gold" style="opacity:{1 - i * .13:.2f};font-size:19px">{w}</span>' for i, w in enumerate(SC)) + '<span class="m" style="font-weight:800">0%</span></div>'
                  '<div class="g c2" style="gap:12px">'
                  f'<div class="card hi"><div class="lbl">AFTER the verb BE</div><div style="font-size:20px">{ex("He’s <b class=k>always</b> cheerful.", "He is always cheerful.")}<br>{ex("She’s <b class=k>never</b> late.", "She is never late.")}</div><div class="ua">після дієслова be</div></div>'
                  f'<div class="card hi"><div class="lbl">BEFORE the main verb</div><div style="font-size:20px">{ex("They <b class=k>rarely</b> eat out.", "They rarely eat out.")}<br>{ex("We don’t <b class=k>usually</b> wear a uniform.", "We don’t usually wear a uniform.")}</div><div class="ua">перед основним дієсловом (і після don’t / doesn’t)</div></div>'
                  f'<div class="card hi" style="border-color:var(--gold)"><div class="lbl">EXPRESSIONS → at the END</div><div style="font-size:20px">{ex("I check my phone <b class=k>ten times a day</b>.", "I check my phone ten times a day.")}<br><span class="m">once / twice / three times a day / week / month / year</span></div><div class="ua">вирази частотності — у кінці речення</div></div>'
                  f'<div class="card"><div class="lbl">ALWAYS + PRESENT CONTINUOUS</div><div style="font-size:20px">{ex("He’s <b class=k>always interrupting</b> me! 😤", "He is always interrupting me!")}</div><div class="ua">дія повторюється дуже часто й дратує мовця</div></div></div>',
          'notes': 'Правило з підручника: прислівники частотності — після be, але перед основним дієсловом; вирази (once a week, twice a month) — у кінці речення.\nУчні кажуть про себе: How often do you…? — I … twice a week. I’m never … .'})

# 19 ---------- GRAMMAR: state vs action
CATS = [('FEELING &amp; LIKING', 'gold', 'like · love · hate · want · prefer · need'), ('THINKING', 'lil', 'know · understand · believe · remember · mean · think (= opinion) · see (= understand)'),
        ('SENSES', 'oli', 'look · seem · sound · hear · see · smell · feel · appear'), ('POSSESSION', 'wht', 'have · own · belong')]
BOTH = [('have', 'I <b class="k">have</b> two cats.', 'state', 'We<b class="k">’re having</b> lunch.', 'action'),
        ('think', 'I <b class="k">think</b> it’s cool.', 'opinion', 'I<b class="k">’m thinking</b> about my answer.', 'action'),
        ('look', 'You <b class="k">look</b> tired.', '= seem', 'Why <b class="k">are</b> you <b class="k">looking</b> at me?', 'action')]
S.append({'tag': 'GRAMMAR · STATE &amp; ACTION VERBS', 'title': 'State verbs: no -ing!', 'sub': '<span class="r">✗</span> I’m knowing the answer. → <span class="gr">✓</span> I know the answer.',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:16px"><div class="g c2" style="gap:10px">'
                  + ''.join(f'<div class="card" style="padding:10px 14px"><span class="pill {c}" style="padding:3px 10px;font-size:14px">{h}</span><div style="font-size:19px;margin-top:8px;line-height:1.4">{v}</div></div>' for h, c, v in CATS)
                  + '<div class="ua" style="grid-column:1/-1">Дієслова стану описують стан, а не дію, тому зазвичай не вживаються в Continuous.</div></div>'
                  '<div class="card hi" style="border-color:var(--gold);padding:12px 16px"><b class="k" style="font-size:20px">BE CAREFUL! State AND action</b>'
                  + ''.join(f'<div style="margin-top:10px;font-size:18px;line-height:1.45"><span class="pill lil" style="padding:1px 8px">{v}</span> {a} <span class="m">({at})</span><br>{b} <span class="m">({bt})</span></div>' for v, a, at, b, bt in BOTH)
                  + '<div class="ua" style="margin-top:8px">Деякі дієслова бувають і станом, і дією — зміст змінюється.</div></div></div>',
          'notes': 'Правило з підручника: дієслова почуттів, думки, відчуттів і володіння зазвичай не вживаються в Present Continuous.\nДеякі можуть бути і станом, і дією: have (володіти / їсти, проводити час), think (думка / процес думання).\nlook = seem (state) vs look at (action) — це додатковий приклад для B1+.'})

# 20-28 ---------- PRACTICE: grammar + vocab
QG = [('g1', 'GRAMMAR · ROUND 1', f'Shh! My dad {B()} a video call with his boss right now.', ['has', 'is having', 'have'], 1, 'is having',
       'have = an action here (have a call) + right now → Present Continuous.', 'Look at “right now”.', 'My dad is having a video call with his boss right now.',
       'have тут — дія (have a call), тому можна -ing.'),
      ('g2', 'GRAMMAR · ROUND 2', f'Tom {B()} short spiky hair and a small beard.', ['has got', 'is having', 'have got'], 0, 'has got',
       'have got = possession (state) → no -ing. Tom → has.', 'Is it a state or an action?', 'Tom has got short spiky hair and a small beard.',
       'Володіння (state) — без -ing. Tom → has got.'),
      ('g3', 'GRAMMAR · ROUND 3', f'My little brother {B()} taller and taller every month!', ['gets', 'is getting', 'get'], 1, 'is getting',
       'A changing situation → Present Continuous.', 'The situation is changing.', 'My little brother is getting taller and taller every month!',
       'Ситуація, що змінюється → Present Continuous.'),
      ('g4', 'GRAMMAR · ROUND 4', f'I {B()} what you mean, but I don’t agree.', ['’m understanding', 'understand', 'understands'], 1, 'understand',
       'understand = a thinking verb (state) → no -ing.', 'Thinking verbs are state verbs.', 'I understand what you mean, but I do not agree.',
       'understand — дієслово думки (state).'),
      ('g5', 'GRAMMAR · ROUND 5', 'Which sentence is correct?', ['My grandad always is calm.', 'My grandad is always calm.', 'Always my grandad is calm.'], 1, '',
       'Adverb of frequency goes AFTER the verb be.', 'Where do adverbs go with “be”?', 'My grandad is always calm.',
       'Прислівник частотності — після be.'),
      ('g6', 'GRAMMAR · ROUND 6', 'Which sentence is correct?', ['Max three times a week goes to the gym.', 'Max goes to three times a week the gym.', 'Max goes to the gym three times a week.'], 2, '',
       'Expressions of frequency go at the END.', 'Where do expressions like “twice a week” go?', 'Max goes to the gym three times a week.',
       'Вирази частотності — у кінці речення.'),
      ('g7', 'GRAMMAR · ROUND 7', f'My brother {B()} my charger without asking! So annoying!', ['is always taking', 'always is taking', 'is taking always'], 0, 'is always taking',
       'always + Present Continuous = an annoying habit.', 'always goes between is and -ing.', 'My brother is always taking my charger without asking!',
       'always + Present Continuous — дратівлива звичка.'),
      ('g8', 'GRAMMAR · ROUND 8', f'Our new classmate {B()} quite shy, but maybe she’s just nervous.', ['seems', 'is seeming', 'seem'], 0, 'seems',
       'seem = a state verb (senses) → Present Simple.', 'seem is a state verb.', 'Our new classmate seems quite shy, but maybe she is just nervous.',
       'seem — дієслово стану.'),
      ('g9', 'GRAMMAR · ROUND 9', f'{B("___")} your brother {B("___")} a beard?', ['Is … having', 'Does … have', 'Do … have'], 1, '',
       'Does your brother have a beard? — possession → Present Simple, he → does.', 'have = possession here; brother → he.', 'Does your brother have a beard?',
       'Питання в Present Simple: Does + he + have.')]
for qid, tag, sent, opts, ok, fill, why, hint, say, n in QG:
    qslide(qid, tag, sent, opts, ok, fill, why, hint, say, 'Команда радиться 10 секунд. Правильно — +10 автоматично, неправильно — хід іншої команди.\n' + n)

# 29-30 ---------- TEXT
TXT = ('<div class="ptext tx">'
       '<p>This is a photo from my brother’s 18th birthday. The <span class="h-p">tall, well-built</span> guy with <span class="h-p">short spiky hair</span> is my brother Max. '
       'He <span class="h-v">usually looks</span> very <span class="h-o">serious</span>, but in this photo <span class="h-a">he’s laughing</span> at one of Dad’s jokes. '
       'Max is really <span class="h-o">sociable</span> – he <span class="h-v">knows</span> everyone in our town!</p>'
       '<p>The <span class="h-p">elderly</span> woman next to him is my grandma Olena. She’s got <span class="h-p">short wavy grey hair</span> and she <span class="h-v">always wears</span> bright scarves. '
       'She’s <span class="h-o">calm</span> and <span class="h-o">patient</span>, and she <span class="h-v">never gets</span> angry. At the moment <span class="h-a">she’s living</span> with us because <span class="h-a">she’s recovering</span> after an operation.</p>'
       '<p>And the girl with <span class="h-p">long straight dark hair</span> is me! <span class="h-a">I’m holding</span> the cake and <span class="h-a">I’m trying</span> not to drop it. '
       'I <span class="h-v">don’t usually like</span> photos of myself, but I <span class="h-v">think</span> I <span class="h-v">look</span> quite good in this one. '
       'My friends <span class="h-v">say</span> I’m <span class="h-o">bright</span> and <span class="h-o">cheerful</span>, but Max <span class="h-v">says</span> I’m <span class="h-o">childish</span>. <span class="h-a">He’s always teasing</span> me!</p></div>')
TF = [('1. Max is quiet and doesn’t know many people.', '<b class="r">FALSE</b> — he’s sociable and knows everyone.'),
      ('2. Grandma is living with the family for a short time.', '<b class="gr">TRUE</b> — at the moment, after an operation.'),
      ('3. Sofia has got curly hair.', '<b class="r">FALSE</b> — long straight dark hair.'),
      ('4. Max teases Sofia a lot, and she finds it annoying.', '<b class="gr">TRUE</b> — “He’s always teasing me!”')]
tfhtml = ''.join(f'<div class="fix" style="grid-template-columns:1fr;gap:4px"><div class="card qq" style="font-size:17px;padding:7px 12px">{a}</div><div class="card good" style="font-size:16px;padding:4px 12px"><em>click to check</em><span>{b}</span></div></div>' for a, b in TF)
S.append({'tag': 'READING · 4 MIN', 'title': 'My family photo — by Sofia', 'sub': 'Read the text. Then decide: TRUE or FALSE?',
          'html': f'<div class="g" style="grid-template-columns:minmax(0,2.1fr) minmax(0,1fr);gap:14px"><div class="card" style="padding:10px 16px">{TXT}</div>'
                  f'<div class="g" style="gap:8px;align-content:start">{tfhtml}<div class="row" style="justify-content:flex-end"><button class="nb go" data-all>SHOW ANSWERS</button></div></div></div>',
          'notes': 'Власний текст на лексиці й граматиці юніту. Читаємо по абзацах: What does Max / Grandma / Sofia look like? What are they like?\nTRUE/FALSE — учні доводять відповідь цитатою з тексту.\nbright тут двічі: bright scarves (яскраві) і I’m bright (кмітлива).'})
TASKS = [('hv', 'gold', 'Present Simple: habits, states'), ('ha', 'lil', 'Present Continuous'), ('hp', 'grn', 'Appearance words'), ('ho', 'redb', 'Personality words')]
tasks = ''.join(f'<button class="card task" data-hl="{c}"><span class="n {col}">{i + 1}</span><span style="font-size:18px">{t}</span></button>' for i, (c, col, t) in enumerate(TASKS))
S.append({'tag': 'TEXT DETECTIVE · 3 MIN', 'title': 'Find it in the text', 'sub': 'Find the examples first. Then click a task to check.',
          'html': f'<div class="g" style="grid-template-columns:minmax(0,2.2fr) minmax(0,1fr);gap:16px"><div class="card" style="padding:12px 18px">{TXT}</div><div class="g" style="gap:10px;align-content:start">{tasks}'
                  '<div class="card" style="font-size:16px;line-height:1.4"><b class="k">WHY?</b> Ask: Why “he’s laughing”, but “he usually looks”?<div class="ua">Чому тут Simple, а тут Continuous?</div></div></div></div>',
          'notes': 'Команди шукають приклади, клік по завданню підсвічує відповіді в тексті. Перша команда — +10 кнопкою +.\nОбговоріть: usually looks / always wears / never gets — звички; ’s laughing, ’m holding — зараз на фото; ’s living, ’s recovering — тимчасово; ’s always teasing — дратує; think, look, know — дієслова стану.'})

# 31 ---------- SPEAKING
COLS = [('LOOKS', 'gold', ['He’s quite tall / medium-height.', 'She’s got long wavy dark hair.', 'He’s well-built and handsome.']),
        ('PERSONALITY', 'lil', ['She seems calm and bright.', 'He’s very sociable.', 'People think she’s …']),
        ('HABITS vs NOW', 'oli', ['He usually … / She never …', 'At the moment he’s …', 'These days she’s working on …'])]
S.append({'tag': 'SPEAKING · DESCRIBE &amp; GUESS · 4 MIN', 'title': 'Who am I thinking of?', 'sub': 'Think of a famous person or a character. Describe them for 1 minute — don’t say the name!',
          'html': '<div class="g c3" style="gap:14px">' + ''.join(f'<div><div class="pill {c}" style="display:block;text-align:center;padding:8px">{h}</div><div class="card" style="margin-top:8px;font-size:19px;line-height:1.6">' + '<br>'.join(it) + '</div></div>' for h, c, it in COLS)
                  + '</div><div class="row" style="margin-top:18px;gap:16px"><span class="clock" style="font-size:44px;font-weight:900;font-variant-numeric:tabular-nums">01:00</span><button class="nb go" data-timer="60">Start timer</button>'
                  '<span class="m" style="font-size:17px">The other team guesses. Correct guess = +10 for both teams!</span></div>',
          'notes': 'Учень описує відомого персонажа/людину 1 хвилину: зовнішність, характер, що зазвичай робить (Simple) і що робить зараз / цього тижня (Continuous). Інша команда вгадує.\nТаймер перезапускається кліком (Start / Pause). Для перезапуску з 1:00 — перейдіть на інший слайд і назад.'})

# 32 ---------- MINI-TEST
MT = [('1. My great-grandma is 92. A polite word: she’s ______ .', 'elderly'),
      ('2. Her hair isn’t curly or wavy. It’s ______ .', 'straight'),
      ('3. He loves meeting people. He’s very s______ .', 'sociable'),
      ('4. Shh! The baby ______ (sleep).', 'is sleeping'),
      ('5. I ______ (not / understand) this exercise.', 'don’t understand'),
      ('6. She ______ (always / be) late for school.', 'is always'),
      ('7. My friend ______ (live) in Kyiv, but this month she ______ (stay) in Lviv.', 'lives · is staying')]
S.append({'tag': 'MINI-TEST · 5 MIN', 'title': 'Check yourself', 'sub': 'Write the answers in your notebook. Then click to check.',
          'html': reveal(MT, fs=18, pad=7),
          'notes': 'Міні-тест 5–7 хв: учні пишуть відповіді в зошиті (онлайн — у чат), потім перевіряємо кліком по рядку або SHOW ANSWERS.\n6–7 правильних — Lingo Coin.'})

# 33 ---------- END
S.append(end_slide('Winners get Lingo Coins. Homework: describe a family member (80–100 words): looks, personality, what they usually do and what they’re doing these days.'))

if __name__ == '__main__':
    os.makedirs(OUT + 'img', exist_ok=True)
    open(OUT + 'index.html', 'w').write(page('Looks and Tenses Show', 'gw4-u1-looks-tenses', S, theme='dark'))
    print(OUT, len(S), 'slides')
