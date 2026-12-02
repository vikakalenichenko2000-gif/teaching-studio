#!/usr/bin/env python3
"""Lingo Star Academy · Prepare 6 Unit 6 · extra practice worksheet (A4 PDF)."""
import base64, html, json, os, random, subprocess, sys, tempfile

S = sys.argv[1]            # scratchpad
OUT = sys.argv[2]          # output pdf
IMG = os.path.join(S, 'artifact-files/9c913a8b-7376-41a3-8742-4e77104fa30c/img')
FS = os.path.join(S, 'deck/node_modules/@fontsource')
FS2 = os.path.join(S, 'pdfkit/node_modules/@fontsource')

def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(open(p, 'rb').read()).decode()

def face(name, path, w):
    return f"@font-face{{font-family:'{name}';font-weight:{w};src:url({b64(path,'font/woff2')}) format('woff2');}}"

fonts = ''.join(face('Fredoka', f'{FS}/fredoka/files/fredoka-latin-{w}-normal.woff2', w) for w in (500, 600, 700))
fonts += ''.join(face('Nunito', f'{FS2}/nunito/files/nunito-{sub}-{w}-normal.woff2', w) for w in (400, 700, 800, 900) for sub in ('latin', 'cyrillic'))
I = lambda n: b64(os.path.join(IMG, n + '.webp'), 'image/webp')
E = html.escape

FLAG = ('<svg class="flag" viewBox="0 0 60 60"><clipPath id="cf"><rect width="60" height="60" rx="10"/></clipPath><g clip-path="url(#cf)">'
        '<rect width="60" height="60" fill="#012169"/><path d="M0 0L60 60M60 0L0 60" stroke="#fff" stroke-width="12"/>'
        '<path d="M0 0L60 60M60 0L0 60" stroke="#C8102E" stroke-width="4.5"/><path d="M30 0V60M0 30H60" stroke="#fff" stroke-width="18"/>'
        '<path d="M30 0V60M0 30H60" stroke="#C8102E" stroke-width="10"/></g></svg>')
LOGO = f'<div class="logo">{FLAG}<div><b>lingo</b><small>english school</small></div></div>'
COLORS = ['#FF6F55', '#0FB993', '#7A4DFF', '#FF3D8B', '#2E9BF0', '#E8A800', '#FF6F55', '#0FB993', '#7A4DFF']
YES = '<svg class="mk" viewBox="0 0 20 20"><circle cx="10" cy="10" r="10" fill="#12A877"/><path d="M5.5 10.5l3 3 6-7" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NO = '<svg class="mk" viewBox="0 0 20 20"><circle cx="10" cy="10" r="10" fill="#F0445A"/><path d="M6.5 6.5l7 7M13.5 6.5l-7 7" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'

def ex(n, en, ua, body, extra=''):
    return (f'<section class="ex {extra}"><div class="eh"><span class="num" style="background:{COLORS[n-1]}">{n}</span>'
            f'<div><div class="en">{en}</div><div class="ua">{E(ua)}</div></div></div>{body}</section>')

# ---------- content ----------
random.seed(6)
def scramble(w):
    letters = list(w)
    while True:
        random.shuffle(letters)
        s = ''.join(letters)
        if s != w:
            return s
JOBS = [('pilot', 'pilot'), ('nurse', 'nurse'), ('mechanic', 'mechanic'), ('engineer', 'engineer'), ('farmer', 'farmer'), ('manager', 'manager'), ('camera', 'photographer'), ('tooth', 'dentist')]
ex1 = '<div class="jobs">' + ''.join(
    f'<div class="job"><img src="{I(im)}" alt=""><div class="tiles">{"".join(f"<span>{c}</span>" for c in scramble(w))}</div><div class="wl"><b>{k+1}</b><i></i></div></div>'
    for k, (im, w) in enumerate(JOBS)) + '</div>'

DIARY_BOX = ['busy', 'shop assistant', 'customers', 'earn', 'boss', 'office', 'staff']
G = lambda n: f'<span class="g"><b>{n}</b></span>'
ex2 = ('<div class="box">' + ''.join(f'<span>{w}</span>' for w in ['customers', 'boss', 'staff', 'busy', 'office', 'earn', 'shop assistant']) + '</div>'
       f'<div class="diary"><div class="dtop"><img src="{I("hana")}" alt=""><span>Hana’s diary · Saturday, 10 p.m.</span><img class="hrt" src="{I("heart")}" alt=""></div>'
       f'<p>Today was a very {G(1)} day! In the morning I worked as a {G(2)} in the academy gift shop. There were a lot of {G(3)} — fans of our group! '
       f'I didn’t {G(4)} much money, but it was fun. At 2 p.m. Ms Yoon, my {G(5)}, called me to her {G(6)} on the 10th floor. '
       f'She said, “All the {G(7)} love your voice, Hana!” I was SO happy!</p></div>')

ED = ['dance', 'stop', 'carry', 'watch', 'live', 'plan', 'try', 'chat', 'open', 'study', 'practise', 'travel']
ED_ANS = {'dance': 'danced', 'stop': 'stopped', 'carry': 'carried', 'watch': 'watched', 'live': 'lived', 'plan': 'planned', 'try': 'tried', 'chat': 'chatted', 'open': 'opened', 'study': 'studied', 'practise': 'practised', 'travel': 'travelled'}
COLS = [('+ ed', 'watched, opened'), ('e → + d', 'danced, lived, practised'), ('consonant + y → ied', 'carried, tried, studied'), ('double the letter + ed', 'stopped, planned, chatted, travelled')]
ex3 = ('<div class="verbs">' + ''.join(f'<div class="vb"><span>{v}</span><i></i></div>' for v in ED) + '</div>'
       '<table class="sort"><tr>' + ''.join(f'<th>{h}</th>' for h, _ in COLS) + '</tr>' + '<tr>' + '<td></td>' * 4 + '</tr></table>')

NEG = [('Hana practised her dance at 6 a.m.', 'Hana didn’t practise her dance at 6 a.m.'), ('The trainees had a day off on Sunday.', 'The trainees didn’t have a day off on Sunday.'),
       ('Ms Yoon liked the new song.', 'Ms Yoon didn’t like the new song.'), ('We went to the photo shoot by bus.', 'We didn’t go to the photo shoot by bus.'),
       ('I sang in the studio yesterday.', 'I didn’t sing in the studio yesterday.'), ('The fans waited outside for two hours.', 'The fans didn’t wait outside for two hours.')]
ex4 = '<div class="rows2">' + ''.join(f'<div class="rw"><b>{k+1}</b><div>{E(s)}<i class="ln"></i></div></div>' for k, (s, _) in enumerate(NEG)) + '</div>'

CHECK = [(True, 'practise her dance', '9:00'), (False, 'have breakfast', '—'), (True, 'have a vocal lesson', '11:00'), (False, 'go to the photo shoot', '14:00'), (True, 'chat with fans online', '18:00'), (False, 'go to bed before midnight', '—')]
QA = [('she / have breakfast', 'Did she have breakfast?', 'No, she didn’t.'), ('she / practise her dance', 'Did she practise her dance?', 'Yes, she did.'),
      ('she / have a vocal lesson', 'Did she have a vocal lesson?', 'Yes, she did.'), ('she / go to the photo shoot', 'Did she go to the photo shoot?', 'No, she didn’t.'),
      ('she / chat with fans online', 'Did she chat with fans online?', 'Yes, she did.'), ('she / go to bed before midnight', 'Did she go to bed before midnight?', 'No, she didn’t.')]
ex5 = ('<div class="ck"><div class="cl"><div class="clh">Hana’s Saturday ✦ checklist</div>' + ''.join(
        f'<div class="ci">{YES if ok else NO}<span>{E(t)}</span><em>{tm}</em></div>' for ok, t, tm in CHECK) + '</div>'
       '<div class="qa">' + ''.join(f'<div class="rw"><b>{k+1}</b><div><span class="pr">{E(p)}?</span><i class="ln"></i></div></div>' for k, (p, _, _) in enumerate(QA)) +
       f'<div class="eg">Example: <b>Did she have breakfast? — No, she didn’t.</b></div></div></div>')

WH = [('Where', 'Hana practised in studio 5.', 'Where did Hana practise?'), ('What time', 'The show started at 7 p.m.', 'What time did the show start?'),
      ('Who', 'Hana went to the concert with her mum.', 'Who did Hana go to the concert with?'), ('What', 'She bought a lightstick.', 'What did she buy?'),
      ('How', 'They travelled to Busan by train.', 'How did they travel to Busan?'), ('When', 'Hana recorded her first song in May.', 'When did Hana record her first song?')]
ex6 = '<div class="rows2">' + ''.join(
    f'<div class="rw"><b>{k+1}</b><div><span class="qw">{w}</span> <i class="ln sh"></i>?<div class="aw">— {E(a)}</div></div></div>' for k, (w, a, _) in enumerate(WH)) + '</div>'

STORY = ('Last summer Sora, a trainee from Hana’s academy, didn’t go on holiday. She wanted to earn some money for dance lessons, so she found two jobs. '
         'In the mornings she worked as a dog walker. She walked five dogs in the park every day! One morning a big dog ran after a cat, and Sora fell into a fountain. '
         'She didn’t like that day at all! In the afternoons she helped in her aunt’s photo studio. She carried the cameras, cleaned the studio and chatted with the customers. '
         'Her aunt was a kind boss, and Sora learned a lot about photography. At the end of the summer, she had enough money for ten dance lessons. '
         '“It was a busy summer,” she said, “but I loved it!”')
TF = [('Sora went on holiday last summer.', 'F'), ('She wanted money for dance lessons.', 'T'), ('She walked three dogs every day.', 'F'), ('She fell into a fountain.', 'T'), ('Her aunt was a strict boss.', 'F'), ('Sora enjoyed her summer.', 'T')]
RQ = [('What did Sora do in the mornings?', 'She worked as a dog walker. / She walked five dogs in the park.'), ('Where did she work in the afternoons?', 'In her aunt’s photo studio.'), ('What did she pay for with her money?', 'Ten dance lessons.')]
ex7 = (f'<div class="read"><div class="story"><div class="st">Sora’s summer jobs <img src="{I("dog")}" alt=""><img src="{I("camera")}" alt=""></div><p>{E(STORY)}</p></div>'
       '<div class="tq"><div class="sub">A · True or false?</div>' + ''.join(f'<div class="tf"><b>{k+1}</b><span>{E(t)}</span><span class="tfb">T</span><span class="tfb">F</span></div>' for k, (t, _) in enumerate(TF)) +
       '<div class="sub" style="margin-top:2.5mm">B · Answer the questions.</div>' + ''.join(f'<div class="rq"><b>{"abc"[k]}</b><div>{E(q)}<i class="ln"></i></div></div>' for k, (q, _) in enumerate(RQ)) + '</div></div>')

BUGS = [('Hana didn’t went to bed early.', 'Hana didn’t go to bed early.'), ('Did you watched the show?', 'Did you watch the show?'), ('The trainees studyed English every day.', 'The trainees studied English every day.'),
        ('We stoped at a café after practice.', 'We stopped at a café after practice.'), ('What you did buy at the concert?', 'What did you buy at the concert?'),
        ('Ms Yoon don’t like the new dance yesterday.', 'Ms Yoon didn’t like the new dance yesterday.'), ('Did she sing? — Yes, she sang.', 'Did she sing? — Yes, she did.')]
ex8 = '<div class="rows2 two">' + ''.join(f'<div class="rw"><b>{k+1}</b><div>{E(s)}<i class="ln"></i></div></div>' for k, (s, _) in enumerate(BUGS)) + '</div>'

ex9 = ('<div class="wr"><div class="tips"><img src="{0}" alt=""><div><b>Use:</b> two sentences with <b>didn’t</b> · one question for Hana with <b>Did …?</b><br>'
       '<span class="hint">I went to … · I practised … · I didn’t … · Did you …?</span></div></div>'.format(I('mic')) + '<i class="ln"></i>' * 6 + '</div>')

def head(title_small):
    return (f'<header><div class="htop">{LOGO}<span class="pill">PREPARE 6 · UNIT 6 · EXTRA PRACTICE</span></div>'
            f'<div class="hmain"><div><h1>Lingo <span>Star Academy</span></h1><div class="sub2">{title_small}</div>'
            '<div class="who"><span>Name <i></i></span><span>Date <i></i></span></div></div>'
            f'<img class="hana" src="{I("hana")}" alt=""><img class="spk" src="{I("sparkles")}" alt=""><img class="lst" src="{I("lightstick")}" alt=""></div></header>')

def foot(n):
    return f'<footer><span>Lingo Star Academy · Prepare 6 · Unit 6 · Extra practice</span><span>{n}</span></footer>'

pages = []
pages.append('<div class="page">' + head('Past simple: negatives &amp; questions · jobs · work words · spelling') +
             ex(1, 'Hana’s friends and their dream jobs. Unscramble the words.', 'Подруги Хани та їхні професії мрії. Склади слова з літер.', ex1) +
             ex(2, 'Complete Hana’s diary with the words in the box.', 'Доповни щоденник Хани словами з рамки.', ex2) + foot(1) + '</div>')
pages.append('<div class="page">' +
             ex(3, 'Write the past simple. Then write the verbs in the correct column.', 'Напиши дієслова в минулому часі. Потім розподіли їх за правилами написання.', ex3) +
             ex(4, 'Rewind it! ⏪ Make the sentences negative.', 'Зроби речення заперечними (didn’t + дієслово в 1-й формі).', ex4) + foot(2) + '</div>')
pages.append('<div class="page">' +
             ex(5, 'Look at Hana’s checklist. Write questions and short answers.', 'Подивись на список Хани. Напиши питання й короткі відповіді.', ex5) +
             ex(6, 'Ms Yoon’s interview. Write the questions for the answers.', 'Інтерв’ю пані Юн. Напиши питання до відповідей.', ex6) + foot(3) + '</div>')
pages.append('<div class="page">' +
             ex(7, 'Read the text. Circle T (true) or F (false). Then answer the questions.', 'Прочитай текст. Обведи T (правда) або F (неправда). Потім дай відповіді на питання.', ex7) +
             ex(8, 'Bug hunt 🐞 Find the mistake and write the sentence correctly.', 'Знайди помилку й напиши речення правильно.', ex8) +
             ex(9, 'You are a trainee at Lingo Star Academy. Write about your last weekend (5–6 sentences).', 'Ти стажер(ка) академії. Напиши про свої минулі вихідні (5–6 речень).', ex9) + foot(4) + '</div>')

def key(n, t):
    return f'<div class="kr"><span class="kn" style="background:{COLORS[n-1]}">{n}</span><div>{t}</div></div>'
K = []
K.append(key(1, ' · '.join(f'{k+1} {w}' for k, (_, w) in enumerate(JOBS))))
K.append(key(2, ' · '.join(f'{k+1} {w}' for k, w in enumerate(DIARY_BOX))))
K.append(key(3, ' · '.join(f'{v} → {ED_ANS[v]}' for v in ED) + '<br>' + ' &nbsp;|&nbsp; '.join(f'<b>{h}:</b> {c}' for h, c in COLS) + '<br><span class="kh">open → opened (не подвоюємо: наголос на першому складі) · travel → travelled (британське написання)</span>'))
K.append(key(4, '<br>'.join(f'{k+1} {E(a)}' for k, (_, a) in enumerate(NEG))))
K.append(key(5, '<br>'.join(f'{k+1} {E(q)} — {E(a)}' for k, (_, q, a) in enumerate(QA))))
K.append(key(6, '<br>'.join(f'{k+1} {E(q)}' for k, (_, _, q) in enumerate(WH))))
K.append(key(7, 'A: ' + ' · '.join(f'{k+1} {a}' for k, (_, a) in enumerate(TF)) + ' (2 → three = five; 5 → strict = kind)<br>B: ' + ' · '.join(f'{"abc"[k]} {E(a)}' for k, (_, a) in enumerate(RQ))))
K.append(key(8, '<br>'.join(f'{k+1} {E(a)}' for k, (_, a) in enumerate(BUGS))))
K.append(key(9, 'Відповіді учнів. Перевірте: 2 речення з didn’t + дієслово в 1-й формі, 1 питання Did …? (Did you …? / Did you enjoy …?).'))
pages.append('<div class="page key">' + f'<div class="khead">{LOGO}<span class="pill">ANSWER KEY · FOR THE TEACHER</span></div><h2>Lingo Star Academy · Answers</h2>' + ''.join(K) + foot(5) + '</div>')

CSS = fonts + """
@page{size:A4;margin:0}
*{box-sizing:border-box}
:root{--ink:#2B2150;--muted:#6E678F;--line:#E8DDFB;--soft:#F7F2FF;--pink:#FF3D8B;--violet:#7A4DFF;--mint:#0FB993;--sky:#2E9BF0;--sun:#FFC23D;--coral:#FF6F55;--cream:#FFF8F2}
body{margin:0;font-family:Nunito,sans-serif;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:12mm 12mm 9mm;background:var(--cream);position:relative;display:flex;flex-direction:column;gap:4.2mm;page-break-after:always;overflow:hidden}
.page::before{content:"";position:absolute;left:0;right:0;top:0;height:3.2mm;background:linear-gradient(90deg,#FF3D8B,#7A4DFF 35%,#0FB993 70%,#FFC23D)}
.page:last-child{page-break-after:auto}
.logo{display:flex;align-items:center;gap:2mm}.logo .flag{width:8.5mm;height:8.5mm}
.logo b{display:block;font:700 17pt/1 Fredoka,sans-serif}.logo small{display:block;font:800 6pt Nunito;letter-spacing:.22em;text-transform:uppercase;color:var(--muted)}
.pill{font:700 8pt Fredoka;letter-spacing:.12em;color:#fff;background:linear-gradient(90deg,var(--pink),var(--violet));padding:1.2mm 3.5mm;border-radius:10mm}
header{display:flex;flex-direction:column;gap:2mm}
.htop{display:flex;justify-content:space-between;align-items:center}
.hmain{position:relative;display:flex;justify-content:space-between;align-items:flex-end;min-height:30mm}
h1{margin:0;font:700 26pt/1 Fredoka}h1 span{color:var(--pink)}
.sub2{font:800 10pt Nunito;color:var(--muted);margin-top:1mm}
.who{display:flex;gap:8mm;margin-top:3mm;font:800 10pt Nunito}.who span{display:flex;align-items:flex-end;gap:2mm}.who i{display:inline-block;width:48mm;border-bottom:.35mm solid var(--ink);height:4mm}
.hana{width:30mm;height:30mm;margin-right:10mm}.spk{position:absolute;right:42mm;top:-2mm;width:11mm}.lst{position:absolute;right:0;bottom:0;width:12mm}
.ex{background:#fff;border:.45mm solid var(--line);border-radius:5mm;padding:3.5mm 4.5mm 4mm;display:flex;flex-direction:column;gap:2.8mm;box-shadow:0 1mm 0 rgba(122,77,255,.08)}
.eh{display:flex;gap:2.6mm;align-items:flex-start}
.num{flex:none;width:7mm;height:7mm;border-radius:50%;color:#fff;font:700 11pt/7mm Fredoka;text-align:center}
.en{font:800 11pt/1.25 Nunito}.ua{font:700 8pt/1.25 Nunito;color:var(--muted)}
.jobs{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.job{display:flex;flex-direction:column;align-items:center;gap:1.4mm;background:var(--soft);border-radius:3.5mm;padding:2mm}
.job img{width:15mm;height:15mm}
.tiles{display:flex;gap:.7mm;flex-wrap:wrap;justify-content:center}.tiles span{font:700 8.5pt Fredoka;width:3.9mm;height:4.8mm;line-height:4.8mm;text-align:center;border-radius:1.2mm;background:var(--pink);color:#fff}
.wl{display:flex;align-items:flex-end;gap:1.5mm;width:100%;font:800 9pt Nunito;color:var(--violet)}.wl i{flex:1;border-bottom:.35mm solid var(--ink);height:5mm}
.box{display:flex;flex-wrap:wrap;gap:2mm;justify-content:center;border:.45mm dashed var(--violet);border-radius:3mm;padding:2mm}
.box span{font:700 10pt Fredoka;color:var(--violet);background:var(--soft);border-radius:10mm;padding:.6mm 3mm}
.diary{border-radius:4mm;background:#FFF0F7;padding:3mm 4mm}
.dtop{display:flex;align-items:center;gap:2mm;font:700 11pt Fredoka;color:var(--pink)}.dtop img{width:9mm;height:9mm}.dtop .hrt{margin-left:auto;width:7mm;height:7mm}
.diary p{margin:1.5mm 0 0;font:700 10.5pt/2.15 Nunito}
.g{display:inline-block;min-width:27mm;border-bottom:.35mm solid var(--ink);position:relative;height:4.5mm;vertical-align:-1mm}.g b{position:absolute;left:0;top:-3.2mm;font:800 6.5pt Nunito;color:var(--violet)}
.verbs{display:grid;grid-template-columns:repeat(4,1fr);gap:2.2mm 4mm}
.vb{display:flex;align-items:flex-end;gap:2mm;font:800 10.5pt Nunito}.vb span{min-width:17mm}.vb i{flex:1;border-bottom:.35mm solid var(--ink);height:5mm}
.sort{width:100%;border-collapse:separate;border-spacing:1.5mm 0;table-layout:fixed}
.sort th{font:700 9pt Fredoka;color:#fff;padding:1.5mm;border-radius:2.5mm 2.5mm 0 0}
.sort th:nth-child(1){background:var(--sky)}.sort th:nth-child(2){background:var(--mint)}.sort th:nth-child(3){background:var(--coral)}.sort th:nth-child(4){background:var(--pink)}
.sort td{height:30mm;background:var(--soft);border-radius:0 0 2.5mm 2.5mm}
.rows2{display:grid;grid-template-columns:1fr;gap:2.6mm}
.rows2.two{grid-template-columns:1fr 1fr;column-gap:6mm}
.rw{display:grid;grid-template-columns:5mm 1fr;gap:2mm;font:700 10.5pt/1.35 Nunito}.rw>b{color:var(--violet);font-weight:900}
.ln{display:block;border-bottom:.35mm solid #B9AEDC;height:6.5mm}
.ln.sh{display:inline-block;width:110mm;height:5mm;vertical-align:-1mm}
.qw{font:700 10.5pt Fredoka;color:#fff;background:var(--coral);padding:.4mm 2.5mm;border-radius:2mm}
.aw{color:var(--muted);font-weight:800;margin-top:1mm}
.ck{display:grid;grid-template-columns:58mm 1fr;gap:4mm}
.cl{background:#FFF0F7;border-radius:4mm;padding:3mm;display:flex;flex-direction:column;gap:2mm}
.clh{font:700 10.5pt Fredoka;color:var(--pink)}
.ci{display:grid;grid-template-columns:5mm 1fr auto;gap:1.5mm;align-items:center;font:800 9.5pt/1.2 Nunito}.ci em{font-style:normal;color:var(--muted);font-size:8pt}
.mk{width:4.6mm;height:4.6mm}
.qa{display:flex;flex-direction:column;gap:2mm}.pr{color:var(--violet);font-weight:800}
.eg{font:700 9pt Nunito;color:var(--muted)}
.read{display:grid;grid-template-columns:1fr 78mm;gap:4mm}
.story{background:var(--soft);border-radius:4mm;padding:3mm 3.5mm}
.st{display:flex;align-items:center;gap:1.5mm;font:700 11.5pt Fredoka;color:var(--violet)}.st img{width:7mm;height:7mm}
.story p{margin:1.5mm 0 0;font:700 9.6pt/1.5 Nunito}
.tq{display:flex;flex-direction:column;gap:1.6mm}.sub{font:700 9.5pt Fredoka;color:var(--pink)}
.tf{display:grid;grid-template-columns:4mm 1fr 6mm 6mm;gap:1.5mm;align-items:center;font:700 9.4pt/1.25 Nunito}.tf b{color:var(--violet)}
.tfb{width:6mm;height:6mm;border-radius:50%;border:.4mm solid var(--violet);font:700 8.5pt/5.2mm Fredoka;text-align:center;color:var(--violet)}
.rq{display:grid;grid-template-columns:4mm 1fr;gap:1.5mm;font:700 9.4pt/1.3 Nunito}.rq b{color:var(--violet)}
.wr .tips{display:flex;gap:3mm;align-items:center;background:#FFF7E0;border-radius:3mm;padding:2mm 3mm;font:700 9.5pt/1.4 Nunito}.wr .tips img{width:10mm;height:10mm}
.hint{color:var(--muted)}
.wr .ln{height:7.5mm}
footer{margin-top:auto;display:flex;justify-content:space-between;font:700 7.5pt Nunito;color:var(--muted)}
.key{gap:2.6mm}.khead{display:flex;justify-content:space-between;align-items:center}
.key h2{margin:1mm 0 1mm;font:700 18pt Fredoka;color:var(--violet)}
.kr{display:grid;grid-template-columns:8mm 1fr;gap:2.5mm;background:#fff;border:.4mm solid var(--line);border-radius:3mm;padding:2.2mm 3mm;font:700 9.2pt/1.45 Nunito}
.kn{width:6.5mm;height:6.5mm;border-radius:50%;color:#fff;font:700 10pt/6.5mm Fredoka;text-align:center}
.kh{color:var(--muted);font-size:8pt}
"""

doc = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(pages)}</body></html>"
tmp = tempfile.mkdtemp(dir=os.path.dirname(OUT))
hp = os.path.join(tmp, 'ws.html')
open(hp, 'w', encoding='utf-8').write(doc)
js = f"""const {{chromium}}=require('/opt/node-tools/node_modules/playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{hp}');await p.waitForTimeout(600);
await p.pdf({{path:{json.dumps(os.path.abspath(OUT))},format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close();}})();"""
jp = os.path.join(tmp, 'render.js')
open(jp, 'w').write(js)
subprocess.check_call(['node', jp])
print('PDF:', OUT)
