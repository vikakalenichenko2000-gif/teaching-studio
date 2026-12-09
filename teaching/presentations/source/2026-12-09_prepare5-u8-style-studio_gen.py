"""Prepare 5 (Prepare Level 1, NUS) Unit 8 — «Zoe’s Style Studio»: individual review lesson (~30 min) for a strong 11-year-old.
School subjects · words with two meanings · Present Simple questions & short answers · wh-questions · reading.
Dress-up mechanic: after each part the student chooses clothes for Zoe (my own SVG drawing). Solo star counter,
no speech, no on-slide teacher notes (the teacher plan is a separate doc)."""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lingo_show import B, R, page, quiz  # noqa: E402

OUT = R + '2026-12-09_prepare5-u8-style-studio_A1plus/'
S = []

STYLE = r"""
:root{color-scheme:light;--bg:#3A1F45;--set:#FFF8FB;--pan:#FFFFFF;--pan2:#FCEFF6;--line:#F0D9E6;--ink:#2A1B3D;--mut:#6F6283;--lil:#9B6BD6;--gold:#FFB703;--oli:#B9CB6E;--grn:#22B07D;--red:#E5484D;--navy:#1E1530;--acc:#FF5C93}
#stage{background-color:#FFF8FB;background-image:linear-gradient(90deg,#FF5C93 0 25%,#9B6BD6 25% 50%,#18B29A 50% 75%,#FFB703 75%),radial-gradient(#F6DCEA 1.6px,transparent 1.8px);background-size:100% 8px,26px 26px;background-repeat:no-repeat,repeat;border-bottom:8px solid var(--acc)}
.sec-warm{--acc:#FF5C93}.sec-voc{--acc:#18B29A}.sec-gram{--acc:#8E5CF7}.sec-wh{--acc:#F28C28}.sec-read{--acc:#2F80ED}.sec-ward{--acc:#E0457B}
.tag{background:var(--acc);color:#fff}
.slide h2{color:var(--ink)}
.card{box-shadow:0 3px 0 #F3E1EC}
.hi{background:#fff;border:2px solid var(--acc)}
.team{background:#fff}.team .mini{background:#FCEFF6}
.nb{background:#fff;color:var(--ink)}
.bar{background:#F6E6EF}.bar i{background:linear-gradient(90deg,#FF5C93,#9B6BD6,#18B29A,#FFB703)}
.k{color:#D9366F}.gr{color:#15803D}.r{color:#DC2626}.l{color:var(--lil)}
.blank{border-bottom-color:var(--acc);color:var(--acc)}
.flip .a{color:var(--acc)}.flip.open{border-color:var(--acc);background:#fff}
.opt{background:#fff;border-color:var(--acc)}.opt:hover{background:#FFF1F7}
.opt.ok,.opt.ok:hover{background:var(--grn);border-color:var(--grn);color:#fff}.fb.y{color:#15803D}.fb.n{color:#DC2626}
.fix .good{color:var(--mut)}.fix.open .good{color:#15803D;border-color:var(--grn);background:#F0FBF4}
.ua{color:#9B6BD6}
.box{border-radius:16px;padding:14px 18px;color:var(--navy)}
.box h4{margin:0 0 6px;font-size:15px;letter-spacing:.06em}
.c1{background:#FFE1EC}.c2b{background:#FFEBC9}.c3b{background:#D5F5EC}.c4b{background:#DFEBFF}.c5{background:#EEE3FF}
.avslot svg{height:100%;width:auto;display:block;margin:0 auto;overflow:visible}
.wgrid{display:grid;grid-template-columns:250px repeat(3,minmax(0,1fr));gap:16px;height:420px}
.wbig{height:420px;border-radius:22px;background:radial-gradient(circle at 50% 40%,#fff 0 55%,#FCE3EF);border:2px solid #F6D3E3;padding:8px}
.wcard{display:flex;flex-direction:column;align-items:center;gap:6px;background:#fff;border:2px solid var(--line);border-radius:20px;padding:10px 8px;height:420px;cursor:pointer;transition:transform .15s}
.wcard:hover{transform:translateY(-3px);border-color:var(--acc)}
.wcard.on{border-color:var(--acc);box-shadow:0 0 0 4px #FF5C9333;background:#FFF5FA}
.wcard .avslot{height:350px;width:100%}
.wcard b{font-size:21px;color:var(--ink)}
.wcard.on b::after{content:' ✓';color:var(--acc)}
.sw{width:46px;height:46px;border-radius:50%;border:3px solid #fff;box-shadow:0 0 0 2px var(--line);cursor:pointer}
.sw.on{box-shadow:0 0 0 4px var(--acc)}
.pop{animation:pop .45s cubic-bezier(.2,1.5,.4,1)}
@keyframes pop{0%{transform:scale(.92)}100%{transform:scale(1)}}
.tt{border-collapse:separate;border-spacing:6px;width:100%}
.tt th{font-size:18px;color:var(--mut);font-weight:800;text-align:center}
.tt td{border-radius:10px;text-align:center;font-weight:800;font-size:21px;padding:14px 4px;color:var(--navy)}
.s-maths{background:#FFE1EC}.s-english{background:#DFEBFF}.s-pe{background:#D5F5EC}.s-history{background:#FFEBC9}.s-french{background:#EEE3FF}
.s-science{background:#E3F6D2}.s-art{background:#FFE0D2}.s-geo{background:#D7F0FA}.s-it{background:#E6E6F2}.s-music{background:#FBE3FF}
.blog{background:#fff;border:2px solid #DCE8FB;border-radius:18px;padding:16px 20px;font-size:19px;line-height:1.55}
.blog h3{margin:0 0 6px;font:800 22px 'Playfair Display',Georgia,serif;color:#2F80ED}
.tf{cursor:pointer;background:#fff;border:2px solid var(--line);border-radius:14px;padding:11px 14px;font-size:19px;font-weight:700}
.tf .a{display:none;color:#15803D;font-weight:800}.tf.open{border-color:var(--acc)}.tf.open .a{display:block}
"""

AVJS = r"""
{
const AVK = 'zoe-outfit-v1';
let OF = {};
try { OF = JSON.parse(localStorage.getItem(AVK) || '{}') || {}; } catch (e) {}
const HAIR = { brown: '#6B3E26', blonde: '#D9A94E', black: '#2B2233', ginger: '#B8562A' };
const SK = '#F6CFB5', SK2 = '#E9B597';
function AV(o) {
  o = Object.assign({}, OF, o || {});
  const h = HAIR[o.hair || 'brown'];
  const P = [];
  P.push('<ellipse cx="150" cy="582" rx="86" ry="11" fill="#E9B8D0" opacity=".45"/>');
  P.push(`<path d="M86,118 C66,200 70,300 92,342 Q150,360 208,342 C230,300 234,200 214,118 Z" fill="${h}"/>`);
  if (o.bag === 'backpack') P.push('<image href="img/backpack.webp" x="150" y="196" width="128" height="128"/>');
  P.push(`<rect x="125" y="320" width="22" height="240" rx="11" fill="${SK}"/><rect x="153" y="320" width="22" height="240" rx="11" fill="${SK}"/>`);
  // bottoms
  if (o.bottom === 'jeans') P.push('<path d="M110,318 H190 L194,550 H157 L151,380 H149 L143,550 H106 Z" fill="#4A78C2"/><path d="M110,330 H190" stroke="#3A62A6" stroke-width="5"/><path d="M128,333 Q123,350 112,353 M172,333 Q177,350 188,353" stroke="#8DB0E6" stroke-width="2.5" fill="none"/><path d="M150,333 V378 M125,390 L123,540 M175,390 L177,540" stroke="#3A62A6" stroke-width="2" fill="none"/>');
  else if (o.bottom === 'skirt') P.push('<rect x="125" y="470" width="22" height="86" rx="9" fill="#fff"/><rect x="153" y="470" width="22" height="86" rx="9" fill="#fff"/><path d="M112,316 H188 L212,410 H88 Z" fill="#33407A"/><path d="M100,358 H200 M95,386 H205" stroke="#C2455B" stroke-width="4"/><path d="M98,372 H202" stroke="#F2C14E" stroke-width="2"/><path d="M126,318 L112,410 M138,318 L132,410 M150,318 V410 M162,318 L168,410 M174,318 L188,410" stroke="#202A5A" stroke-width="2.5"/><rect x="112" y="314" width="76" height="11" rx="4" fill="#202A5A"/>');
  else if (o.bottom === 'cargo') P.push('<path d="M108,316 H192 L203,552 H156 L151,384 H149 L144,552 H97 Z" fill="#B9A97B"/><rect x="108" y="314" width="84" height="12" rx="4" fill="#A3925F"/><rect x="99" y="420" width="24" height="34" rx="5" fill="#A3925F"/><rect x="177" y="420" width="24" height="34" rx="5" fill="#A3925F"/><path d="M99,428 H123 M177,428 H201" stroke="#8C7C4E" stroke-width="2"/>');
  else P.push('<path d="M110,318 H190 L193,546 H157 L151,384 H149 L143,546 H107 Z" fill="#B3B8C6"/><path d="M107,534 H143 V548 H107Z M157,534 H193 V548 H157Z" fill="#979EAE"/>');
  // shoes
  const foot = (fill, sole, extra) => `<path d="M120,548 H146 Q150,548 150,556 V566 H106 Q106,551 120,548 Z" fill="${fill}"/><path d="M180,548 H154 Q150,548 150,556 V566 H194 Q194,551 180,548 Z" fill="${fill}"/><rect x="106" y="561" width="44" height="6" rx="3" fill="${sole}"/><rect x="150" y="561" width="44" height="6" rx="3" fill="${sole}"/>${extra || ''}`;
  if (o.shoes === 'sneakers') P.push(foot('#FFFFFF', '#FF7EB0', '<path d="M126,552 l6,5 M134,551 l6,5 M174,552 l-6,5 M166,551 l-6,5" stroke="#FF7EB0" stroke-width="2.4" stroke-linecap="round"/><path d="M106,566 H150 M150,566 H194" stroke="#EAD7E2" stroke-width="1.5"/>'));
  else if (o.shoes === 'boots') P.push('<path d="M124,498 H148 V556 Q148,566 140,566 H104 Q104,550 124,548 Z" fill="#2B2533"/><path d="M176,498 H152 V556 Q152,566 160,566 H196 Q196,550 176,548 Z" fill="#2B2533"/><path d="M130,506 Q137,522 144,506 M170,506 Q163,522 156,506" fill="#4B4458"/><rect x="104" y="562" width="44" height="5" rx="2.5" fill="#15121B"/><rect x="152" y="562" width="44" height="5" rx="2.5" fill="#15121B"/>');
  else if (o.shoes === 'trainers') P.push(foot('#7ED9C3', '#FFFFFF', '<path d="M118,556 Q130,551 146,556 M182,556 Q170,551 154,556" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>'));
  else P.push('<ellipse cx="134" cy="559" rx="18" ry="8" fill="#fff" stroke="#E6DCEA" stroke-width="2"/><ellipse cx="166" cy="559" rx="18" ry="8" fill="#fff" stroke="#E6DCEA" stroke-width="2"/>');
  // neck + tee
  P.push(`<rect x="139" y="166" width="22" height="48" rx="10" fill="${SK2}"/>`);
  P.push('<path d="M106,204 Q150,224 194,204 L198,334 H102 Z" fill="#fff" stroke="#EADCE6" stroke-width="2"/><path d="M150,258 l6,12 13,2 -9,9 2,13 -12,-6 -12,6 2,-13 -9,-9 13,-2Z" fill="#FFB703"/>');
  // arms
  P.push(`<path d="M114,214 C104,270 98,320 96,384" stroke="${SK}" stroke-width="18" stroke-linecap="round" fill="none"/><path d="M186,214 C196,270 202,320 204,384" stroke="${SK}" stroke-width="18" stroke-linecap="round" fill="none"/>`);
  const sleeves = (c, cuff) => `<path d="M114,214 C104,270 98,320 96,370" stroke="${c}" stroke-width="27" stroke-linecap="round" fill="none"/><path d="M186,214 C196,270 202,320 204,370" stroke="${c}" stroke-width="27" stroke-linecap="round" fill="none"/><path d="M96.5,362 L96,376 M203.5,362 L204,376" stroke="${cuff}" stroke-width="27" fill="none"/>`;
  if (o.top === 'hoodie') P.push('<path d="M100,204 Q150,230 200,204 L205,338 Q150,350 95,338 Z" fill="#B49BEF"/>' + sleeves('#B49BEF', '#9C80E0') + '<path d="M120,198 Q150,236 180,198 Q174,186 150,188 Q126,186 120,198Z" fill="#9C80E0"/><path d="M118,292 H182 L190,326 H110 Z" fill="#A68BEA"/><path d="M143,218 V254 M157,218 V254" stroke="#fff" stroke-width="3" stroke-linecap="round"/><path d="M95,330 Q150,344 205,330 L205,340 Q150,352 95,340Z" fill="#9C80E0"/><path d="M150,272 c-6,-8 -17,-2 -11,7 l11,10 11,-10 c6,-9 -5,-15 -11,-7Z" fill="#fff" opacity=".9"/>');
  else if (o.top === 'denim') P.push('<path d="M100,204 Q120,214 138,216 L140,338 H96 Z" fill="#5C8FD8"/><path d="M200,204 Q180,214 162,216 L160,338 H204 Z" fill="#5C8FD8"/>' + sleeves('#5C8FD8', '#4677C2') + '<path d="M120,198 L141,244 L134,208Z M180,198 L159,244 L166,208Z" fill="#4677C2"/><rect x="108" y="248" width="24" height="18" rx="3" fill="#4677C2"/><rect x="168" y="248" width="24" height="18" rx="3" fill="#4677C2"/><circle cx="136" cy="280" r="3" fill="#D9B44A"/><circle cx="136" cy="306" r="3" fill="#D9B44A"/><path d="M96,326 H140 M160,326 H204" stroke="#4677C2" stroke-width="6"/><path d="M104,236 L106,320 M196,236 L194,320" stroke="#86ADE6" stroke-width="2" stroke-dasharray="5 4"/>');
  else if (o.top === 'cardigan') P.push('<path d="M100,204 Q116,212 130,216 L146,300 L146,338 H96 Z" fill="#FF9CC4"/><path d="M200,204 Q184,212 170,216 L154,300 L154,338 H204 Z" fill="#FF9CC4"/>' + sleeves('#FF9CC4', '#F07FAE') + '<circle cx="140" cy="292" r="3.5" fill="#fff"/><circle cx="142" cy="312" r="3.5" fill="#fff"/><path d="M96,328 H146 M154,328 H204" stroke="#F07FAE" stroke-width="8"/><path d="M110,236 V320 M122,240 V320 M178,240 V320 M190,236 V320" stroke="#FFB6D3" stroke-width="2"/>');
  else P.push('<ellipse cx="113" cy="224" rx="17" ry="21" fill="#fff" stroke="#EADCE6" stroke-width="2"/><ellipse cx="187" cy="224" rx="17" ry="21" fill="#fff" stroke="#EADCE6" stroke-width="2"/>');
  if (o.bag === 'backpack') P.push('<path d="M120,206 C116,240 116,280 122,312 M180,206 C184,240 184,280 178,312" stroke="#E8336E" stroke-width="9" stroke-linecap="round" fill="none"/>');
  if (o.bag === 'tote') P.push('<path d="M118,206 C150,250 176,300 196,350" stroke="#B5651D" stroke-width="7" stroke-linecap="round" fill="none"/><image href="img/bag.webp" x="168" y="326" width="90" height="90"/>');
  P.push(`<circle cx="96" cy="388" r="11" fill="${SK}"/><circle cx="204" cy="388" r="11" fill="${SK}"/>`);
  if (o.bag === 'handbag') P.push('<image href="img/handbag.webp" x="164" y="372" width="80" height="80"/>');
  // head
  P.push(`<ellipse cx="90" cy="130" rx="9" ry="13" fill="${SK2}"/><ellipse cx="210" cy="130" rx="9" ry="13" fill="${SK2}"/><ellipse cx="150" cy="118" rx="60" ry="66" fill="${SK}"/>`);
  P.push('<ellipse cx="111" cy="152" rx="11" ry="7" fill="#FF9FB0" opacity=".45"/><ellipse cx="189" cy="152" rx="11" ry="7" fill="#FF9FB0" opacity=".45"/>');
  P.push('<ellipse cx="127" cy="132" rx="9" ry="11" fill="#3A2418"/><ellipse cx="173" cy="132" rx="9" ry="11" fill="#3A2418"/><circle cx="130" cy="127" r="3.2" fill="#fff"/><circle cx="176" cy="127" r="3.2" fill="#fff"/><circle cx="124" cy="137" r="1.6" fill="#fff" opacity=".8"/><circle cx="170" cy="137" r="1.6" fill="#fff" opacity=".8"/>');
  P.push('<path d="M114,126 Q127,114 140,123 M160,123 Q173,114 186,126" stroke="#2A1A12" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M115,124 L110,120 M185,124 L190,120" stroke="#2A1A12" stroke-width="2.2" stroke-linecap="round"/>');
  P.push(`<path d="M112,110 Q126,102 140,107 M160,107 Q174,102 188,110" stroke="${h}" stroke-width="4" fill="none" stroke-linecap="round" opacity=".9"/>`);
  P.push('<path d="M147,147 Q150,151 153,147" stroke="#D99B7E" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M136,160 Q150,174 164,160 Q150,166 136,160 Z" fill="#D9536F"/>');
  // front hair
  P.push(`<path d="M88,126 C80,64 118,44 152,44 C192,44 222,70 212,128 C204,106 192,94 178,88 C160,102 128,110 104,106 C96,112 90,118 88,126 Z" fill="${h}"/><path d="M90,112 C78,172 84,232 100,266 C104,236 102,192 104,142 Z M210,112 C222,172 216,232 200,266 C196,236 198,192 196,142 Z" fill="${h}"/><path d="M118,62 Q150,50 184,60" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".22"/>`);
  // accessories
  if (o.acc === 'headphones') P.push('<path d="M86,116 C84,36 216,36 214,116" stroke="#2B2533" stroke-width="9" fill="none" stroke-linecap="round"/><rect x="74" y="102" width="24" height="40" rx="11" fill="#FF7EB0"/><rect x="202" y="102" width="24" height="40" rx="11" fill="#FF7EB0"/><rect x="80" y="110" width="12" height="24" rx="6" fill="#FFC2DA"/><rect x="208" y="110" width="12" height="24" rx="6" fill="#FFC2DA"/>');
  if (o.acc === 'glasses') P.push('<g stroke="#3A2A4A" stroke-width="3.5" fill="#ffffff30"><rect x="108" y="116" width="38" height="30" rx="13"/><rect x="154" y="116" width="38" height="30" rx="13"/><path d="M146,128 Q150,124 154,128" fill="none"/></g>');
  if (o.acc === 'cap') P.push('<path d="M88,98 C88,40 212,40 212,98 Q150,86 88,98 Z" fill="#3FC1A0"/><path d="M196,94 Q244,90 256,106 Q222,112 188,102 Z" fill="#2E9F83"/><circle cx="150" cy="44" r="5" fill="#2E9F83"/><path d="M150,46 V92 M118,54 Q112,76 112,96 M182,54 Q188,76 188,96" stroke="#2E9F83" stroke-width="2.5" fill="none"/>');
  return `<svg viewBox="0 0 300 600" role="img" aria-label="Zoe">${P.join('')}</svg>`;
}
function fill(root) {
  (root || document).querySelectorAll('.avslot').forEach(el => {
    const over = {}; (el.dataset.over || '').split(',').filter(Boolean).forEach(kv => { const [k, v] = kv.split(':'); over[k] = v; });
    el.innerHTML = AV(over);
  });
  document.querySelectorAll('[data-wear]').forEach(b => { const [k, v] = b.dataset.wear.split(':'); b.classList.toggle('on', OF[k] === v); });
  document.querySelectorAll('.ostars').forEach(e => { const p = document.getElementById('pa'); e.textContent = p ? p.textContent : ''; });
}
document.addEventListener('click', e => {
  const w = e.target.closest('[data-wear]');
  if (w) { const [k, v] = w.dataset.wear.split(':'); OF[k] = v; try { localStorage.setItem(AVK, JSON.stringify(OF)); } catch (er) {}
    fill(); const big = w.closest('.slide') && w.closest('.slide').querySelector('.wbig, .cbig'); if (big) { big.classList.remove('pop'); void big.offsetWidth; big.classList.add('pop'); } return; }
  const tf = e.target.closest('.tf'); if (tf) { tf.classList.toggle('open'); return; }
  const al = e.target.closest('[data-all]'); if (al) { const sl = al.closest('.slide'); if (sl) sl.querySelectorAll('.tf').forEach(x => x.classList.add('open')); }
  if (e.target.closest('[data-reset]')) { OF = {}; try { localStorage.removeItem(AVK); } catch (er) {} setTimeout(fill, 0); }
  if (e.target.closest('#prev, #next, [data-go]')) setTimeout(fill, 0);
}, true);
document.addEventListener('keydown', () => setTimeout(fill, 0));
const mo = new MutationObserver(() => { if (document.querySelector('.avslot:empty')) fill(); });
const sl = document.getElementById('slides'); if (sl) mo.observe(sl, { childList: true });
fill();
}
"""


def flips(pairs, cols=4, cls='sm', fs=None, minh=None):
    st = f' style="font-size:{fs}px"' if fs else ''
    mh = f' style="min-height:{minh}px"' if minh else ''
    cells = ''.join(f'<div class="card flip {cls}"{mh}><div class="v"{st}>{a}</div><div class="q">?</div><div class="a">{b}</div></div>' for a, b in pairs)
    return (f'<div class="g" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cells}</div>'
            '<div class="row" style="margin-top:14px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>')


def wardrobe(n, cat, what, done, opts):
    cards = ''.join(f'<button class="wcard" data-wear="{cat}:{k}"><div class="avslot" data-over="{cat}:{k}"></div><b>{label}</b></button>' for k, label in opts)
    S.append({'cls': 'sec-ward', 'tag': f'STYLE BREAK {n}/5', 'title': f'Choose {what}', 'sub': f'{done} Click to dress Zoe.',
              'html': f'<div class="wgrid"><div class="wbig avslot"></div>{cards}</div>'})


def qslide(qid, n, sent, opts, ok, fill, why, hint):
    S.append({'cls': 'sec-gram', 'tag': f'GRAMMAR · ROUND {n}/4', 'title': 'Choose the correct answer', 'sub': 'Right the first time = +1 ★',
              'html': quiz(qid, sent, opts, ok, fill, why, hint, None, 'c3')})


# 1 ---------- COVER
SW = ''.join(f'<button class="sw" data-wear="hair:{k}" style="background:{c}" aria-label="{k} hair"></button>'
             for k, c in [('brown', '#6B3E26'), ('blonde', '#D9A94E'), ('black', '#2B2233'), ('ginger', '#B8562A')])
S.append({'cls': 'sec-ward', 'html': f'''<div style="position:absolute;inset:0">
 <div class="tag" style="display:inline-block">PREPARE 5 · UNIT 8 · SCHOOL LIFE</div>
 <div style="font:800 80px/1.02 'Playfair Display',Georgia,serif;margin-top:18px;letter-spacing:-.02em">Zoe’s<br>Style Studio</div>
 <div class="m" style="font-size:21px;margin-top:12px;max-width:640px">School subjects · Words with two meanings · Present Simple questions · Wh- questions</div>
 <div style="font-size:20px;margin-top:18px;max-width:620px">Zoe starts at a new school on Monday. Help her get ready: answer, win stars ★ and choose her clothes after each part!</div>
 <div class="row" style="margin-top:18px;gap:12px"><b style="font-size:18px">Choose Zoe’s hair:</b>{SW}</div>
 <div class="row" style="margin-top:24px;gap:16px"><button class="nb go" data-go="1" style="height:58px;font-size:22px;padding:0 30px">Start ›</button><button class="nb" data-reset>Start again: 0 ★</button></div>
 <div class="avslot cbig" style="position:absolute;right:40px;top:-14px;height:560px;width:300px"></div>
</div>'''})

# 2 ---------- WARM-UP
WU = ['What’s your favourite subject? Why?', 'Which subject is the most useful, in your opinion?', 'How often do you have PE?',
      'What do you usually do after school?', 'Who do you sit next to in class?', 'Imagine a new subject for your timetable. What is it?']
S.append({'cls': 'sec-warm', 'tag': 'WARM-UP · 3 MIN', 'title': 'Let’s talk about school', 'sub': 'Open a card and answer in full sentences. Then ask your teacher the same question!',
          'html': flips([(f'Question {i + 1}', q) for i, q in enumerate(WU)], cols=3, cls='')})

# 3 ---------- VOCAB: which subject
SUB = [('You find countries, rivers and mountains on maps.', 'geography'), ('You learn about kings, queens and life 500 years ago.', 'history'),
       ('You write code and make presentations on a computer.', 'IT'), ('You do experiments and learn how plants grow.', 'science'),
       ('You paint, draw and make collages.', 'art'), ('You say “Bonjour!” and “Merci!”.', 'French'),
       ('You run, jump and play basketball in the gym.', 'PE'), ('You sing songs and play instruments.', 'music'),
       ('You learn about fractions and solve problems.', 'maths'), ('You learn the language of the UK, the USA and Australia.', 'English')]
S.append({'cls': 'sec-voc', 'tag': 'VOCABULARY · SCHOOL SUBJECTS', 'title': 'Which subject is it?', 'sub': 'Read the clue and say the subject. Then click to check.',
          'html': flips(SUB, cols=5, minh=160)})

# 4 ---------- VOCAB: spelling
SP = [('Monday: <b>geografy</b>', 'geogra<b>ph</b>y'), ('Tuesday: <b>sience</b>', 's<b>c</b>ience'), ('Wednesday: <b>histery</b>', 'hist<b>o</b>ry'),
      ('Thursday: <b>Frensh</b>', 'Fren<b>ch</b>'), ('Friday: <b>musik</b>', 'musi<b>c</b>'), ('Every day: <b>Inglish</b>', '<b>E</b>nglish')]
S.append({'cls': 'sec-voc', 'tag': 'VOCABULARY · SPELLING', 'title': 'Spelling check', 'sub': 'Zoe’s little brother wrote her timetable. Spell each word correctly, then click. Correct = +1 ★ (the + button).',
          'html': '<div class="g c2" style="gap:12px 18px">' + ''.join(f'<div class="fix"><div class="card bad" style="font-size:21px;padding:12px 16px">{a}</div><div class="card good" style="font-size:21px;padding:12px 16px"><em>click to check</em><span>{b}</span></div></div>' for a, b in SP)
                  + '</div><div class="row" style="margin-top:14px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>'})

# 5 ---------- WARDROBE 1
wardrobe(1, 'top', 'a top', 'Warm-up and subjects done!', [('hoodie', 'a lilac hoodie'), ('denim', 'a denim jacket'), ('cardigan', 'a pink cardigan')])

# 6 ---------- VOCAB: two meanings gaps
TWO = [('Can you ___ the ball?<br>We ___ the bus at 7:45.', 'catch'), ('Where does Marco ___ from?<br>Can you ___ to my party?', 'come'),
       ('What time do you ___ to school?<br>I ___ a lot of messages.', 'get'), ('Nice to ___ you!<br>Let’s ___ in the park after school.', 'meet'),
       ('I can’t ___ the board.<br>___ you tomorrow!', 'see'), ('I ___ maths is easy.<br>Close your eyes and ___ of a number.', 'think')]
S.append({'cls': 'sec-voc', 'tag': 'VOCABULARY · WORDS WITH TWO MEANINGS', 'title': 'One word — two sentences', 'sub': 'Which verb goes in both gaps? catch · come · get · meet · see · think',
          'html': flips(TWO, cols=3, fs=21, minh=165)})

# 7 ---------- VOCAB: which meaning
MEAN = [('Marco <b>comes</b> from Italy.', 'бути родом'), ('Please <b>come</b> to my house at five.', 'приходити'),
        ('I <b>get</b> a lot of emails.', 'отримувати'), ('How do you <b>get</b> to school?', 'добиратися'),
        ('Nice to <b>meet</b> you!', 'знайомитися'), ('We <b>see</b> our grandma every Sunday.', 'бачитися'),
        ('I <b>think</b> history is boring.', 'вважати'), ('The goalkeeper <b>catches</b> the ball.', 'ловити')]
S.append({'cls': 'sec-voc', 'tag': 'VOCABULARY · WORDS WITH TWO MEANINGS', 'title': 'What does it mean here?', 'sub': 'Say the meaning in Ukrainian, then click to check.',
          'html': flips(MEAN, cols=4, fs=21, minh=160)})

# 8 ---------- WARDROBE 2
wardrobe(2, 'bottom', 'trousers or a skirt', 'Vocabulary done!', [('jeans', 'blue jeans'), ('skirt', 'a tartan skirt'), ('cargo', 'cargo trousers')])

# 9 ---------- GRAMMAR recap
S.append({'cls': 'sec-gram', 'tag': 'GRAMMAR · PRESENT SIMPLE QUESTIONS', 'title': 'Do or Does?', 'sub': 'Questions and short answers in Present Simple.',
          'html': '<div class="g c2" style="gap:14px">'
                  '<div class="box c4b" style="font-size:21px;line-height:1.7"><h4>I · YOU · WE · THEY</h4><b class="k">Do</b> you <b>walk</b> to school?<br>Yes, I <b class="k">do</b>. / No, I <b class="k">don’t</b>.<br><b class="k">Do</b> your friends <b>like</b> PE?<br>Yes, they <b class="k">do</b>. / No, they <b class="k">don’t</b>.</div>'
                  '<div class="box c1" style="font-size:21px;line-height:1.7"><h4>HE · SHE · IT</h4><b class="k">Does</b> Zoe <b>like</b> maths? <span class="m">(no -s!)</span><br>Yes, she <b class="k">does</b>. / No, she <b class="k">doesn’t</b>.<br><b class="k">Does</b> the school <b>have</b> a pool?<br>Yes, it <b class="k">does</b>. / No, it <b class="k">doesn’t</b>.</div></div>'
                  '<div class="box c5" style="margin-top:14px;font-size:20px;line-height:1.6"><h4>WATCH OUT!</h4>'
                  '<span class="r">✗</span> Does she lik<b>es</b> art? → <span class="gr">✓</span> Does she <b>like</b> art? &nbsp;·&nbsp; '
                  '<span class="r">✗</span> Yes, I like. → <span class="gr">✓</span> Yes, I <b>do</b>. &nbsp;·&nbsp; '
                  '<span class="r">✗</span> <b>Do</b> he play…? → <span class="gr">✓</span> <b>Does</b> he play…?</div>'})

# 10-13 ---------- GRAMMAR quiz
qslide('g1', 1, B() + ' your best friend like science?', ['Do', 'Does', 'Is'], 1, 'Does', 'your best friend = he / she → Does.', 'Is “your best friend” one person?')
qslide('g2', 2, 'Do you and your sister go to the same school? — Yes, ' + B() + '.', ['we do', 'they do', 'we are'], 0, 'we do', 'you and your sister → we → Yes, we do.', 'Answer for you AND your sister.')
qslide('g3', 3, 'Does Mr Brown teach IT? — No, ' + B() + '.', ['he don’t', 'he doesn’t', 'he isn’t'], 1, 'he doesn’t', 'Does … ? → No, he doesn’t.', 'Look at the first word of the question.')
qslide('g4', 4, 'What time ' + B() + ' your lessons start?', ['do', 'does', 'are'], 0, 'do', 'your lessons = they → do.', 'Lessons — one or many?')

# 14 ---------- GRAMMAR fix
FIX = [('Does your sister likes music?', 'Does your sister <b>like</b> music?'), ('Do Tom play football after school?', '<b>Does</b> Tom play football after school?'),
       ('Do you have art today? — Yes, I have.', 'Yes, I <b>do</b>.'), ('Does they walk to school?', '<b>Do</b> they walk to school?'),
       ('What time does the lesson starts?', 'What time does the lesson <b>start</b>?')]
S.append({'cls': 'sec-gram', 'tag': 'GRAMMAR · FIX IT', 'title': 'Find and fix the mistake', 'sub': 'Say the correct sentence, then click to check. Correct = +1 ★ (the + button).',
          'html': '<div class="g" style="gap:10px">' + ''.join(f'<div class="fix"><div class="card bad" style="font-size:20px;padding:10px 16px">{a}</div><div class="card good" style="font-size:20px;padding:10px 16px"><em>click to check</em><span>{b}</span></div></div>' for a, b in FIX)
                  + '</div><div class="row" style="margin-top:12px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>'})

# 15 ---------- GRAMMAR word order
ORD = [('your teacher / give / a lot of homework / does', 'Does your teacher give a lot of homework?'), ('at weekends / you / your friends / meet / do', 'Do you meet your friends at weekends?'),
       ('the bus / your brother / catch / does / at 8:00', 'Does your brother catch the bus at 8:00?'), ('Spain / come / do / from / they', 'Do they come from Spain?')]
S.append({'cls': 'sec-gram', 'tag': 'GRAMMAR · WORD ORDER', 'title': 'Make the question — then answer it!', 'sub': 'Say the question, click to check, then give a short answer about you or your family.',
          'html': flips(ORD, cols=2, fs=22, minh=140)})

# 16 ---------- WARDROBE 3
wardrobe(3, 'shoes', 'shoes', 'Grammar done!', [('sneakers', 'white sneakers'), ('boots', 'black boots'), ('trainers', 'mint trainers')])

# 17 ---------- WH recap
WH = [('Who?', 'a person', 'Ruby, my sister'), ('What?', 'a thing', 'a computer, lessons'), ('Where?', 'a place', 'London, the park, school'),
      ('When?', 'a time / day', 'on Sunday, at 5 o’clock'), ('How often?', 'every day / week', 'every Tuesday, sometimes'), ('Why?', 'a reason', 'because it’s fun')]
S.append({'cls': 'sec-wh', 'tag': 'WH- QUESTIONS', 'title': 'Question words', 'sub': 'Question word + do / does + person + verb?',
          'html': '<div class="g c3" style="gap:12px">' + ''.join(f'<div class="box c2b" style="font-size:19px"><b class="k" style="font-size:26px">{w}</b> <span class="m">{t}</span><br>{e}</div>' for w, t, e in WH) + '</div>'
                  '<div class="box c5" style="margin-top:14px;font-size:22px;line-height:1.6"><b class="k">Where</b> <b>does</b> Zoe <b>live</b>? — In Lisbon. &nbsp;·&nbsp; <b class="k">How often</b> <b>do</b> you <b>have</b> art? — Twice a week.</div>'})

# 18 ---------- WH: which word
WQ = [('A: ___ do you have lunch?<br>B: At 12:30.', 'When'), ('A: ___ do you go swimming?<br>B: Twice a week.', 'How often'),
      ('A: ___ does your dad work?<br>B: In a bank.', 'Where'), ('A: ___ do you like art?<br>B: Because I love drawing.', 'Why'),
      ('A: ___ is your best friend?<br>B: Sofia.', 'Who'), ('A: ___ do you do after school?<br>B: I play tennis.', 'What')]
S.append({'cls': 'sec-wh', 'tag': 'WH- QUESTIONS', 'title': 'Which question word?', 'sub': 'Read the answer and say the question word. Then click.',
          'html': flips(WQ, cols=3, fs=22, minh=160)})

# 19 ---------- WH: timetable speaking
TT = {'Mon': ['maths', 'English', 'PE', 'history'], 'Tue': ['French', 'science', 'maths', 'art'], 'Wed': ['English', 'geography', 'IT', 'music'],
      'Thu': ['maths', 'PE', 'French', 'science'], 'Fri': ['history', 'English', 'art', 'maths']}
CL = {'maths': 's-maths', 'English': 's-english', 'PE': 's-pe', 'history': 's-history', 'French': 's-french', 'science': 's-science', 'art': 's-art', 'geography': 's-geo', 'IT': 's-it', 'music': 's-music'}
rows = ''.join('<tr>' + ''.join(f'<td class="{CL[TT[d][r]]}">{TT[d][r]}</td>' for d in TT) + '</tr>' for r in range(4))
TQ = [('When does Zoe have PE?', 'On Monday and Thursday.'), ('How often does she have maths?', 'Four times a week.'),
      ('Does she have IT on Tuesday?', 'No, she doesn’t. She has IT on Wednesday.'), ('What does she have after science on Tuesday?', 'Maths.')]
S.append({'cls': 'sec-wh', 'tag': 'SPEAKING · ZOE’S TIMETABLE', 'title': 'Ask and answer', 'sub': 'Answer the questions. Then ask your teacher 3 questions about Zoe’s week!',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:18px">'
                  f'<div class="card"><table class="tt"><tr>{"".join(f"<th>{d}</th>" for d in TT)}</tr>{rows}</table></div>'
                  '<div class="g" style="gap:10px;align-content:start">' + ''.join(f'<div class="card flip sm" style="min-height:0;padding:10px"><div class="v">{q}</div><div class="q">?</div><div class="a" style="font-size:19px">{a}</div></div>' for q, a in TQ) + '</div></div>'})

# 20 ---------- WARDROBE 4
wardrobe(4, 'bag', 'a bag', 'Question words done!', [('backpack', 'a pink backpack'), ('tote', 'an orange bag'), ('handbag', 'a cute handbag')])

# 21 ---------- READING
BLOG = ('Hi! I’m Zoe and I’m twelve. I come from Manchester, but this year my family lives in Lisbon, so I’ve got a new school! '
        'I catch the bus at 7:50 and I get to school at 8:20. My favourite day is Wednesday because we have IT and music. '
        'I think maths is difficult – and we have it four times a week! But our maths teacher, Mr Costa, is really funny. '
        'After school I usually meet my new friend Inês, and we sometimes see a film on Fridays. '
        'Do I miss my old school? Yes, I do – but I get messages from my old friends every day!')
TF = [('1. Zoe comes from Lisbon.', 'False — she comes from Manchester.'), ('2. She gets to school at 7:50.', 'False — she catches the bus at 7:50.'),
      ('3. She has music on Wednesday.', 'True'), ('4. Zoe thinks maths is easy.', 'False — she thinks it’s difficult.'),
      ('5. Mr Costa teaches maths.', 'True'), ('6. Zoe never sees her new friend after school.', 'False — she usually meets Inês.')]
S.append({'cls': 'sec-read', 'tag': 'READING', 'title': 'Zoe’s blog: my new school', 'sub': 'Read the blog. True or false? Correct the false sentences.',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:16px">'
                  f'<div class="blog"><h3>My first week ✏️</h3>{BLOG}</div>'
                  '<div class="g" style="gap:7px;align-content:start">' + ''.join(f'<div class="tf"><div>{a}</div><div class="a">{b}</div></div>' for a, b in TF) + '</div></div>'})

# 22 ---------- READING questions
RQ = [('Does Zoe live in Manchester now?', 'No, she doesn’t. She lives in Lisbon.'), ('Does she catch the bus to school?', 'Yes, she does.'),
      ('Why does she like Wednesday?', 'Because she has IT and music.'), ('Who is Mr Costa?', 'Her maths teacher.'),
      ('How often does she see a film with Inês?', 'Sometimes — on Fridays.'), ('Does Zoe miss her old school?', 'Yes, she does.')]
S.append({'cls': 'sec-read', 'tag': 'READING · QUESTIONS', 'title': 'Answer about Zoe', 'sub': 'Use short answers: Yes, she does. / No, she doesn’t.',
          'html': flips(RQ, cols=3, fs=22, minh=160)})

# 23 ---------- WARDROBE 5
wardrobe(5, 'acc', 'an accessory', 'Reading done — last one!', [('headphones', 'headphones'), ('glasses', 'glasses'), ('cap', 'a cap')])

# 24 ---------- END
S.append({'end': 1, 'html': '''<div style="position:absolute;inset:0">
 <div class="tag" style="display:inline-block;background:#E0457B">READY FOR SCHOOL!</div>
 <div style="font:800 64px/1.05 'Playfair Display',Georgia,serif;margin-top:16px">Zoe’s new look<br>is ready!</div>
 <div class="row" style="gap:16px;margin-top:24px"><div class="card" style="border:2px solid var(--gold);font-size:30px;font-weight:800;padding:14px 26px">My stars: <span class="k">★ <span class="fa"></span></span></div></div>
 <div style="font-size:22px;margin-top:24px;max-width:600px">Great job! Describe Zoe’s outfit: <i>“She’s wearing … and …”</i><br>Now let’s practise on <b>ReadyTo</b>.</div>
 <div class="row" style="gap:14px;margin-top:26px"><button class="nb" data-go="0">‹ Back to start</button></div>
 <div class="avslot cbig" style="position:absolute;right:60px;top:-14px;height:560px;width:300px"></div>
</div>'''})

if __name__ == '__main__':
    os.makedirs(OUT + 'img', exist_ok=True)
    P = R
    for src in (P + '2026-12-03_katya-dream-house-review_A1/img/backpack.webp', P + '2026-12-08_anfisa-ua-bukvy-d-z/img/handbag.webp',
                P + '2026-12-03_katya-dream-house-review_A1/img/bag.webp'):
        shutil.copy(src, OUT + 'img/' + os.path.basename(src))
    open(OUT + 'index.html', 'w').write(page('Zoe’s Style Studio', 'p5-u8-style', S, STYLE, solo=True, quiet=True, tips=False, extra_js=AVJS, theme='dark'))
    print(OUT, len(S), 'slides')
