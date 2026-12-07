"""Build the 'Букви Д і З' lesson for Anfisa from the proven 'Букви Т і Ш' page: new letters, words, pictures and a new sticker set."""
import os
import re
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = sys.argv[1]
OUT = '/home/user/teaching-studio/teaching/presentations/2026-12-08_anfisa-ua-bukvy-d-z/'
IMGD = OUT + 'img/'
os.makedirs(IMGD, exist_ok=True)

# ---------- pictures: Noto emoji -> webp ----------
EMO = {'house': '🏠', 'tree': '🌳', 'dragon': '🐉', 'sofa': '🛋', 'zebra': '🦓', 'star': '⭐', 'snowman': '⛄', 'goat': '🐐', 'water': '💧',
       'honey': '🍯', 'ice': '🧊', 'grandpa': '👴', 'door': '🚪', 'vase': '🏺', 'icecream': '🍦', 'notebook': '📓', 'puzzle': '🧩', 'castle': '🏰',
       'bucket': '🪣', 'drum': '🥁', 'bee': '🐝', 'three': '3️⃣', 'girl': '👧', 'woman': '👩', 'snail': '🐌', 'moon': '🌙', 'rocket': '🚀',
       'gift': '🎁', 'trophy': '🏆', 'sunflower': '🌻', 'island': '🏝', 'hammer': '🔨', 'hamster': '🐹', 'book': '📖'}
font = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
for name, ch in EMO.items():
    im = Image.new('RGBA', (180, 180), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=font, embedded_color=True)
    im = im.crop(im.getbbox())
    side = max(im.size) + 8
    sq = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    sq.paste(im, ((side - im.size[0]) // 2, (side - im.size[1]) // 2))
    sq.resize((220, 220), Image.LANCZOS).save(IMGD + name + '.webp', 'WEBP', quality=90)
# stickers (drawn SVG -> png -> webp)
for f in os.listdir(HERE + '/png'):
    Image.open(HERE + '/png/' + f).convert('RGBA').save(IMGD + f.replace('.png', '.webp'), 'WEBP', quality=92)

# ---------- page ----------
s = open(OLD, encoding='utf-8').read()


def rep(a, b, count=1):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b, count) if count else s.replace(a, b)


rep('<title>Букви Т і Ш</title>', '<title>Букви Д і З</title>')
rep('src="img/unicorn.webp"', 'src="img/pony_pink.webp"', 0)
rep("const VOW='АОУИІЕ',CON='МНСЛКВРПТШ'", "const VOW='АОУИІЕ',CON='МНСЛКВРПТШДЗ'")
STICK = ['pony_blue', 'doll_braids', 'mermaid', 'teddy', 'fairy', 'castle', 'pony_lilac', 'ballerina', 'bunny', 'doll_curls', 'wand', 'panda',
         'princess', 'dress', 'doll_buns', 'handbag', 'pram', 'swan']
s = re.sub(r"const STICK=\[[^\]]*\];", "const STICK=" + str(STICK).replace(' ', '') + ";", s)

DATA = r"""/* ---------- reading content: learned letters + Д, З ---------- */
const OLDCON='МНСЛКВРПТШ';
const SYL=[['д','а'],['д','о'],['д','у'],['д','и'],['д','е'],['з','а'],['з','о'],['з','у'],['з','и'],['з','е'],['а','д'],['у','з']];
const SOUND=[['house','дім','д'],['tree','дерево','д'],['dragon','дракон','д'],['sofa','диван','д'],['water','вода','д'],['honey','мед','д'],['grandpa','дід','д'],['door','двері','д'],
 ['zebra','зебра','з'],['star','зірка','з'],['snowman','зима','з'],['goat','коза','з'],['vase','ваза','з'],['icecream','морозиво','з'],['notebook','зошит','з'],['puzzle','пазли','з']];
const PW=[['house','дім',['дим','дід']],['water','вода',['вата','нота']],['tree','дерево',['диво','море']],['grandpa','дід',['дім','мед']],['honey','мед',['лід','дім']],['ice','лід',['ліс','мед']],
 ['sofa','диван',['дракон','ванна']],['dragon','дракон',['диван','ракета']],['goat','коза',['ваза','коса']],['vase','ваза',['коза','вата']],['star','зірка',['зима','рамка']],['snowman','зима',['зірка','мама']],
 ['icecream','морозиво',['молоко','мило']],['notebook','зошит',['шорти','зірка']],['puzzle','пазли',['лампи','пилка']],['castle','замок',['марка','зошит']],['bucket','відро',['вікно','весло']]];
const BW=[['water',['во','да']],['goat',['ко','за']],['vase',['ва','за']],['snowman',['зи','ма']],['sofa',['ди','ван']],['tree',['де','ре','во']],['notebook',['зо','шит']],['dragon',['дра','кон']],
 ['icecream',['мо','ро','зи','во']],['star',['зір','ка']],['puzzle',['паз','ли']],['bucket',['від','ро']]];
const MS=[['water','во_а','д',['д','з','т']],['goat','ко_а','з',['з','д','с']],['vase','ва_а','з',['з','д','ш']],['snowman','_има','з',['з','д','с']],['sofa','_иван','д',['д','з','т']],['house','_ім','д',['д','з','т']],
 ['notebook','_ошит','з',['з','д','с']],['icecream','моро_иво','з',['з','д','с']],['honey','ме_','д',['д','з','т']],['bucket','ві_ро','д',['д','з','т']],['star','_ірка','з',['з','д','с']],['ice','лі_','д',['д','з','т']]];
const SN=[[['goat'],'Он ко-за.',1],[['vase'],'Он ко-за.',0],[['grandpa','honey'],'У ді-да мед.',1],[['snowman'],'На-дво-рі зи-ма.',1],[['woman','vase'],'У ма-ми ва-за.',1],[['dragon'],'Он ди-ван.',0],
 [['girl','icecream'],'У Да-ни мо-ро-зи-во.',1],[['tree'],'Он де-ре-во.',1],[['star'],'Он зо-шит.',0]];
const HUNT=[['Д',['Д','Л','Д','А','Д','П','Л','Д','Н','Д','А','Л','Д','П','Д','Н']],['З',['З','В','З','Е','З','В','Е','З','С','З','В','Е','З','С','З','В']]];
"""
s = re.sub(r"/\* ---------- reading content: learned letters \+ Т, Ш ---------- \*/.*?const HUNT=\[.*?\]\]\];\n", lambda m: DATA, s, flags=re.S)
rep("const WHACK=[['Т',['П','Н','И','Л','М','К']],['Ш',['И','П','Н','Т','М','Л']]];", "const WHACK=[['Д',['Л','А','П','Н','М','Т']],['З',['В','Е','С','Ш','Р','Н']]];")
s = re.sub(r"const RACE=\[.*?\];\n", "const RACE=[['да','зо','ду','зи','де','ад','уз','ді','за','до'],['вода','коза','дім','ваза','зима','мед','дід','лід','диван','зошит']];\n", s)
s = re.sub(r"const DANCE=\[.*?\];\n", "const DANCE=['да','зу','ди','зе','ад','дім','коза','вода','ваза','зима','мед','дід'];\n", s)
s = re.sub(r"const FEED=\[.*?\];\n", "const FEED=[['вода','д','water'],['дім','д','house'],['мед','д','honey'],['дід','д','grandpa'],['диван','д','sofa'],['лід','д','ice'],['дерево','д','tree'],"
           "['коза','з','goat'],['ваза','з','vase'],['зима','з','snowman'],['зірка','з','star'],['зошит','з','notebook'],['пазли','з','puzzle']];\n", s)
s = re.sub(r"const MEMO=\[.*?\];\n", "const MEMO=['да','за','ду','зо','ди','зи'];\n", s)
rep("['Острів слів','daisy',", "['Острів слів','book',")
rep("['warm','meetT','meetSh','sound','whack']", "['warm','meetD','meetZ','sound','whack']")
rep("const GAMES=['warm','meetT','meetSh',", "const GAMES=['warm','meetD','meetZ',")
rep("const PLAN={cover:1,warm:2,meetT:2,meetSh:2,", "const PLAN={cover:1,warm:2,meetD:2,meetZ:2,")

# cover
rep("""<div class="cover-s">Тигрик <span class="c" style="font-size:52px">Т</span> і змійка <span class="c" style="font-size:52px">Ш</span> кличуть тебе в подорож!</div>""",
    """<div class="cover-s">Дракончик <span class="c" style="font-size:52px">Д</span> і зебра <span class="c" style="font-size:52px">З</span> кличуть тебе в подорож!</div>""")
rep("${IMG('tiger','width:150px;height:150px')}", "${IMG('dragon','width:150px;height:150px')}")
rep("${IMG('unicorn','width:180px;height:180px')}", "${IMG('pony_pink','width:190px;height:190px')}")
rep("${IMG('snake','width:150px;height:150px')}", "${IMG('zebra','width:150px;height:150px')}")
rep("3 острови · 18 наліпок · скарб!", "3 острови · 18 НОВИХ наліпок · скарб!")
# meet screens
rep("""scr('meetT','🔨 Знайомся: Т',meet('Т','hammer','Т — як молоточок: тук-тук!','Т-т-т — як годинник: тік-так','clock',[['cake','торт'],['tiger','тигр'],['phone','телефон'],['tractor','трактор']]),meetInit('meetT','т'));""",
    """scr('meetD','🏠 Знайомся: Д',meet('Д','house','Д — як будиночок на ніжках','Д-д-д — барабан: дум-дум!','drum',[['house','дім'],['tree','дерево'],['dragon','дракон'],['sofa','диван']]),meetInit('meetD','д'));""")
rep("""scr('meetSh','🐍 Знайомся: Ш',meet('Ш','trident','Ш — як вила з трьома зубчиками','Ш-ш-ш — шипить змійка','snake',[['scarf','шарф'],['chocolate','шоколад'],['shorts','шорти'],['mouse','миша']]),meetInit('meetSh','ш'));""",
    """scr('meetZ','🐝 Знайомся: З',meet('З','three','З — схожа на цифру 3','З-з-з — дзижчить бджілка','bee',[['zebra','зебра'],['star','зірка'],['snowman','зима'],['goat','коза']]),meetInit('meetZ','з'));""")
# sound
rep("scr('sound','👂 Т чи Ш?',`<div class=\"tip\">Назви картинку. Який звук чуєш: Т чи Ш?</div>", "scr('sound','👂 Д чи З?',`<div class=\"tip\">Назви картинку. Який звук чуєш: Д чи З?</div>")
rep("""<button class="lopt" data-a="т" style="width:170px;height:170px;font-size:120px"><span class="c">Т</span></button><button class="lopt" data-a="ш" style="width:170px;height:170px;font-size:120px"><span class="c">Ш</span></button>""",
    """<button class="lopt" data-a="д" style="width:170px;height:170px;font-size:120px"><span class="c">Д</span></button><button class="lopt" data-a="з" style="width:170px;height:170px;font-size:120px"><span class="c">З</span></button>""")
# move
rep("""<div class="rule">${IMG('hammer')}<span><span class="c">Т</span> — тупотимо: т-т-т!</span></div><div class="rule">${IMG('snake')}<span><span class="c">Ш</span> — повземо, як змійка: ш-ш-ш!</span></div>""",
    """<div class="rule">${IMG('drum')}<span><span class="c">Д</span> — барабанимо по колінах: д-д-д!</span></div><div class="rule">${IMG('bee')}<span><span class="c">З</span> — літаємо, як бджілка: з-з-з!</span></div>""")
rep("const q=shuffle(['Т','Ш','Т','Ш','Т','Ш','М','О','Т','Ш'])", "const q=shuffle(['Д','З','Д','З','Д','З','Л','В','Д','З'])")
# trace
rep("""<button class="lopt tsel" data-l="Т"><span class="c">Т</span></button><button class="lopt tsel" data-l="Ш"><span class="c">Ш</span></button>""",
    """<button class="lopt tsel" data-l="Д"><span class="c">Д</span></button><button class="lopt tsel" data-l="З"><span class="c">З</span></button>""")
rep("let L='Т',down=false", "let L='Д',down=false")
rep("if(done.has('Т')&&done.has('Ш'))", "if(done.has('Д')&&done.has('З'))")
# slot
rep("""<div class="reel c" id="r1">Т</div>""", """<div class="reel c" id="r1">Д</div>""")
rep("r1.textContent='ТШ'[t%2];if(t===15)r1.textContent='ТШ'[Math.random()*2|0]", "r1.textContent='ДЗ'[t%2];if(t===15)r1.textContent='ДЗ'[Math.random()*2|0]")
# feed
rep("""<div class="tip">Тигрик їсть слова з <span class="c">Т</span>, змійка — слова з <span class="c">Ш</span>. Прочитай і нагодуй!</div>""",
    """<div class="tip">Дракончик їсть слова з <span class="c">Д</span>, зебра — слова з <span class="c">З</span>. Прочитай і нагодуй!</div>""")
rep("""<button class="eater" data-a="т"><img src="img/tiger.webp" alt="Тигрик"><b><span class="c">Т</span></b></button>""",
    """<button class="eater" data-a="д"><img src="img/dragon.webp" alt="Дракончик"><b><span class="c">Д</span></b></button>""")
rep("""<button class="eater" data-a="ш"><img src="img/snake.webp" alt="Змійка"><b><span class="c">Ш</span></b></button>""",
    """<button class="eater" data-a="з"><img src="img/zebra.webp" alt="Зебра"><b><span class="c">З</span></b></button>""")
rep("W.classList.add(a==='т'?'flyL':'flyR')", "W.classList.add(a==='д'?'flyL':'flyR')")
# missing + finale
rep("scr('missing','🔍 Т чи Ш сховалася?'", "scr('missing','🔍 Д чи З сховалася?'")
rep("Тепер ти знаєш букви Т і Ш! Натисни на подарунок!", "Тепер ти знаєш букви Д і З! Натисни на подарунок!")
rep("T.textContent=`Ти зібрала ${got.length} наліпок! 🌟`", "T.textContent=`Ти зібрала ${got.length} нових наліпок! 🌟`")

# ---------- checks ----------
left = [w for w in ['tiger', 'snake', 'unicorn', 'meetT', 'meetSh', ' Т ', ' Ш '] if w in s]
assert not left, left
refs = set(re.findall(r"img/([a-z_]+)\.webp", s)) | set(re.findall(r"IMG\('([a-z_]+)'", s))
for arr in ['SOUND', 'PW', 'BW', 'MS', 'FEED']:
    m = re.search(r'const ' + arr + r'=(\[.*?\]);\n', s, re.S)
    refs |= set(re.findall(r"\['([a-z_]+)',", m.group(1)))
refs |= set(re.findall(r"'([a-z_]+)'", re.search(r'const SN=(\[.*?\]);\n', s, re.S).group(1)))
refs |= set(STICK) | {'house', 'drum', 'three', 'bee', 'star', 'moon', 'rocket', 'hamster', 'hammer', 'gift', 'trophy', 'snail', 'sunflower', 'island', 'book', 'pony_pink'}
missing = sorted(r for r in refs if not os.path.exists(IMGD + r + '.webp'))
assert not missing, missing
# reading words use only learned letters
OK = set('аоуиіемнслквртшпдз')
words = []
for arr in ['RACE', 'DANCE', 'MEMO']:
    words += re.findall(r"'([а-яіїєґ]+)'", re.search(r'const ' + arr + r'=(\[.*?\]);\n', s, re.S).group(1))
for name in ['PW', 'FEED', 'BW', 'SN', 'MS', 'SYL']:
    body = re.search(r'const ' + name + r'=(\[.*?\]);\n', s, re.S).group(1)
    words += re.findall(r"'([А-Яа-яІіЇїЄєҐґ_ \-\.]+)'", body)
bad = [w for w in words if not set(w.lower().replace('_', '').replace('-', '').replace(' ', '').replace('.', '')) <= OK]
assert not bad, bad
open(OUT + 'index.html', 'w', encoding='utf-8').write(s)
print('ok', OUT, len(os.listdir(IMGD)), 'images;', len(words), 'reading items checked')
