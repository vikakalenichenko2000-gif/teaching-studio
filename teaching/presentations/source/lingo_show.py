"""Lingo game-show engine for interactive artifact decks (CSS, JS, page(), helpers)."""
import json

R = '/home/user/teaching-studio/teaching/presentations/'

CSS = r"""
/* VOICE occasion: a teen TV quiz show run by the teacher
   IDEA a studio game show: dark set, two team podiums, answer buttons that light up
   PICTURE each slide's game board (cards, answer buttons, text) drawn large on a 1280x720 stage
   COLOUR night navy ground, lilac and gold team lights, olive third accent, green/red feedback
   TYPE Playfair Display (Lingo brand) + Nunito
   LAYOUT fixed 16:9 stage scaled to the window: HUD top, board middle, controls bottom */
:root{color-scheme:dark;--bg:#0b1226;--set:#0F1830;--pan:#1A2747;--pan2:#24345C;--line:#3A4B78;--ink:#F4F1FA;--mut:#B7BCD6;--lil:#C9B6F0;--gold:#EDC35F;--oli:#C4CBA7;--grn:#8BD17C;--red:#FF7A7A;--navy:#152547}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html,body{height:100%;margin:0;background:var(--bg);overflow:hidden}
body{font:18px/1.35 'Nunito',system-ui,sans-serif;color:var(--ink)}
#app{position:fixed;inset:0}
#stage{position:absolute;left:50%;top:50%;width:1280px;height:720px;transform-origin:center;background:var(--set);background-image:linear-gradient(#14203D 1px,transparent 1px),linear-gradient(90deg,#14203D 1px,transparent 1px);background-size:40px 40px;border-bottom:8px solid var(--lil);overflow:hidden}
button{font:inherit;color:inherit;cursor:pointer}
.hud{position:absolute;top:16px;left:40px;right:40px;height:52px;display:flex;align-items:center;gap:14px;z-index:4}
.logo{line-height:1}.logo b{display:block;font:800 30px 'Playfair Display',Georgia,serif}.logo small{font-size:10px;letter-spacing:.14em;color:var(--lil)}
.score{margin-left:auto;display:flex;gap:10px;align-items:center}
.team{display:flex;align-items:center;gap:10px;background:var(--pan);border:2px solid var(--line);border-radius:14px;padding:6px 8px 6px 14px;font-weight:800}
.team.act{border-color:var(--c);box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 35%,transparent)}
.team .nm{color:var(--c);font-size:15px}.team .pt{font-size:24px;min-width:44px;text-align:right;font-variant-numeric:tabular-nums}
.team .mini{border:0;background:var(--pan2);border-radius:8px;width:30px;height:30px;font-weight:800}
.turn{font-size:13px;color:var(--mut);margin-right:4px}
.slide{position:absolute;top:82px;left:40px;right:40px;bottom:78px;display:flex;flex-direction:column}
.tag{align-self:flex-start;background:var(--lil);color:var(--navy);font-weight:800;font-size:13px;letter-spacing:.06em;border-radius:999px;padding:4px 14px}
.slide h2{font:700 42px/1.05 'Playfair Display',Georgia,serif;margin:10px 0 0;letter-spacing:-.01em}
.sub{color:var(--mut);font-size:19px;margin-top:6px}
.body{flex:1;margin-top:18px;min-height:0;position:relative}
.foot{position:absolute;left:40px;right:40px;bottom:16px;height:46px;display:flex;align-items:center;gap:12px;z-index:4}
.nb{background:var(--pan);border:2px solid var(--line);border-radius:12px;height:44px;padding:0 18px;font-weight:800}
.nb.go{background:var(--gold);border-color:var(--gold);color:var(--navy)}
.bar{flex:1;height:8px;background:var(--pan);border-radius:8px;overflow:hidden}.bar i{display:block;height:100%;background:var(--lil);width:0;transition:width .3s}
.cnt{color:var(--mut);font-variant-numeric:tabular-nums;font-size:15px;white-space:nowrap}
.note{position:absolute;left:0;right:0;bottom:0;background:#24345Cf2;border:2px solid var(--lil);border-radius:16px;padding:14px 20px;font-size:17px;line-height:1.45;z-index:6;white-space:pre-line}
.toast{position:absolute;left:50%;top:76px;transform:translateX(-50%);background:var(--gold);color:var(--navy);font-weight:800;border-radius:12px;padding:8px 18px;z-index:9;font-size:18px}
.g{display:grid;gap:16px}.c2{grid-template-columns:repeat(2,minmax(0,1fr))}.c3{grid-template-columns:repeat(3,minmax(0,1fr))}.c4{grid-template-columns:repeat(4,minmax(0,1fr))}
.card{background:var(--pan);border:1px solid var(--line);border-radius:16px;padding:14px 16px}
.hi{background:var(--pan2);border:2px solid var(--lil)}
.ic{width:64px;height:64px;object-fit:contain;flex:none}
.row{display:flex;align-items:center;gap:14px}
.pick{cursor:pointer;transition:transform .15s}.pick.on{border-color:var(--gold);background:#2b3a62;transform:translateY(-3px)}
.pick b{font-size:24px}
.flip{cursor:pointer;text-align:center;padding:12px}.flip .v{font-size:24px;font-weight:800}.flip .a{display:none;color:var(--gold);font-size:24px;font-weight:800}.flip .q{color:var(--mut);font-size:24px}
.flip.open .a{display:block}.flip.open .q{display:none}.flip.open{border-color:var(--gold)}
.sent{font-size:34px;font-weight:800;text-align:center;padding:30px 24px;border-radius:18px}
.blank{display:inline-block;min-width:150px;border-bottom:4px dashed var(--gold);color:var(--gold)}
.opts{margin-top:22px}
.opt{background:var(--pan);border:2px solid var(--gold);border-radius:16px;padding:22px 14px;font-weight:800;font-size:25px}
.opt:hover{background:#22325a}
.opt.ok{background:var(--grn);border-color:var(--grn);color:var(--navy)}
.opt.bad{border-color:var(--red);color:var(--red);animation:shake .35s}
.fb{margin-top:20px;font-size:23px;font-weight:700;text-align:center}.fb.y{color:var(--grn)}.fb.n{color:var(--red)}
@keyframes shake{25%{transform:translateX(-8px)}75%{transform:translateX(8px)}}
.pill{display:inline-block;border-radius:10px;padding:6px 12px;font-weight:800;color:var(--navy)}
.gold{background:var(--gold)}.lil{background:var(--lil)}.oli{background:var(--oli)}.wht{background:#fff}.grn{background:var(--grn)}.redb{background:var(--red)}
.k{color:var(--gold)}.m{color:var(--mut)}.l{color:var(--lil)}.r{color:var(--red)}.gr{color:var(--grn)}
.fix{cursor:pointer;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.fix .bad{border:2px solid var(--red)}.fix .good{border:2px dashed var(--line);color:var(--mut);text-align:center}
.fix.open .good{border:2px solid var(--grn);color:var(--grn);text-align:left}
.fix .good span{display:none}.fix.open .good span{display:inline}.fix.open .good em{display:none}
.ptext p{margin:0 0 12px;font-size:19px;line-height:1.5}
.ptext .ph{display:inline-block;font-size:12px;font-weight:800;border-radius:8px;padding:2px 8px;color:var(--navy);margin-right:8px;vertical-align:2px}
.hv .h-v{background:#EDC35F55;box-shadow:0 0 0 2px #EDC35F55;border-radius:4px}
.ha .h-a{background:#C9B6F066;border-radius:4px}
.hp .h-p{background:#8BD17C44;border-radius:4px}
.ho .h-o{background:#FF7A7A40;border-radius:4px}
.task{display:flex;gap:10px;align-items:center;cursor:pointer;width:100%;text-align:left}
.task .n{width:36px;height:36px;border-radius:10px;display:grid;place-items:center;font-weight:800;color:var(--navy);flex:none}
.task.on{border-color:var(--gold)}
.chk{cursor:pointer;display:flex;gap:10px;align-items:center;font-size:18px;padding:6px 0}
.chk i{width:24px;height:24px;border:2px solid var(--lil);border-radius:6px;flex:none;display:grid;place-items:center;font-style:normal}
.chk.on i{background:var(--grn);border-color:var(--grn)}.chk.on i::after{content:'✓';color:var(--navy);font-weight:900}
textarea{width:100%;height:100%;resize:none;background:#0f1830;color:var(--ink);border:2px solid var(--line);border-radius:14px;padding:14px;font:18px/1.5 'Nunito',sans-serif}
.stamp{cursor:pointer;position:relative}.stamp.on{border-color:var(--grn);background:#1f3a35}
.stamp.on::after{content:'YES';position:absolute;right:10px;top:8px;background:var(--grn);color:var(--navy);font-weight:900;font-size:12px;border-radius:6px;padding:2px 6px}
.cat{position:absolute;object-fit:contain}
.tl{position:relative;height:150px}
.tl .ln{position:absolute;left:20px;right:60px;top:84px;height:6px;background:var(--mut);border-radius:3px}
.tl .ar{position:absolute;right:40px;top:74px;border-left:26px solid var(--mut);border-top:13px solid transparent;border-bottom:13px solid transparent}
.tl .dot{position:absolute;top:73px;width:28px;height:28px;border-radius:50%;background:var(--gold);cursor:pointer}
.tl .dot span{position:absolute;bottom:36px;left:50%;transform:translateX(-50%);white-space:nowrap;color:var(--gold);font-weight:800;font-size:18px}
.tl .now{position:absolute;right:40px;top:16px}
.conf{position:absolute;width:12px;height:12px;border-radius:2px;z-index:8;pointer-events:none;animation:fall 1.1s ease-out forwards}
@keyframes fall{to{transform:translate(var(--dx),var(--dy)) rotate(540deg);opacity:0}}
.ua{color:var(--lil);font-size:15px;font-style:italic;line-height:1.3}
.noua .ua{visibility:hidden}
.uab{position:absolute;right:0;top:0;height:36px;font-size:15px;padding:0 14px}
.vc{padding:12px 14px;display:flex;flex-direction:column;gap:5px}
.vc .w{font-size:24px;font-weight:900;line-height:1.1}
.spk{border:0;background:var(--pan2);border-radius:8px;width:34px;height:30px;font-size:15px;flex:none}
.spk:hover{background:var(--line)}
.ipa{color:var(--mut);font-size:15px;white-space:nowrap}
.syn{margin-left:auto;background:var(--oli);color:var(--navy);border-radius:8px;padding:2px 8px;font-weight:800;font-size:14px;white-space:nowrap}
.df{font-size:16px;line-height:1.3}
.match{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.mt{background:var(--pan);border:2px solid var(--line);border-radius:14px;font-weight:800;font-size:24px;height:88px}
.mt:hover{background:#22325a}
.mt.sel{border-color:var(--gold);background:#2b3a62}
.mt.ok{background:var(--grn);border-color:var(--grn);color:var(--navy);cursor:default}
.mt.bad{border-color:var(--red);animation:shake .35s}
.spinout{font:800 64px/1.1 'Playfair Display',Georgia,serif;color:var(--gold);min-height:72px}
.fix .qq{border:1px solid var(--line)}
.flip.sm .v{font-size:18px;font-weight:700;line-height:1.3}
.flip.sm{min-height:118px;display:flex;flex-direction:column;justify-content:center}
.ex{cursor:pointer;border-radius:6px}.ex:hover{background:#2b3a62}
.tx p{font-size:17px;line-height:1.42;margin:0 0 8px}
.lbl{font-size:13px;font-weight:800;letter-spacing:.06em;color:var(--mut)}
@media (prefers-reduced-motion:reduce){.conf{display:none}.opt.bad,.mt.bad{animation:none}}
"""

# Default theme (confirmed by the teacher 2026-12-09): light Lingo brand colours from shared/brand-guide.md —
# lilac "notebook" ground, navy text, purple accent, gold buttons/coins, olive ground for grammar slides
# (slides whose tag starts with GRAMMAR get cls "sec-gram" automatically). theme="dark" keeps the old night look.
BRAND_CSS = r"""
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
.spinout{color:#7C5AA1}
.tl .dot span{color:var(--amb)}
textarea{background:#fff;color:#152547;border-color:#D6C8F0}
.stamp.on{background:#F0FBF4}.stamp.on::after{color:#fff}
.chk.on i::after{color:#fff}
"""

JS = r"""
{
const D = window.DECK, KEY = 'lingo-deck-' + D.id;
const $ = (q, el = document) => el.querySelector(q), $$ = (q, el = document) => [...el.querySelectorAll(q)];
let st = { a: 0, b: 0, act: 'a', i: 0, done: {} };
const SOLO = !!D.solo;
const stage = $('#stage');
function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
function boot(saved) {
  try { const s = saved && saved.i != null ? saved : JSON.parse(localStorage.getItem(KEY) || 'null'); if (s) st = Object.assign(st, s); } catch (e) {}
  $('#slides').innerHTML = D.slides.map((s, i) =>
    `<section class="slide ${s.cls || ''}" data-i="${i}" hidden>${s.tag ? `<div class="tag">${s.tag}</div>` : ''}${s.title ? `<h2>${s.title}</h2>` : ''}${s.sub ? `<div class="sub">${s.sub}</div>` : ''}${s.ua ? '<button class="nb uab" data-ua>Hide UA</button>' : ''}<div class="body">${s.html}</div>${s.notes ? `<div class="note" hidden>${s.notes}</div>` : ''}</section>`).join('');
  $$('.draft').forEach(t => { try { t.value = localStorage.getItem(KEY + '-draft') || ''; } catch (e) {} wc(t); });
  paint(); go(Math.min(st.i || 0, D.slides.length - 1));
}
function paint() {
  $('#pa').textContent = st.a;
  if (SOLO) { $$('.fa').forEach(w => w.textContent = st.a); save(); return; }
  $('#pb').textContent = st.b;
  $('#ta').classList.toggle('act', st.act === 'a'); $('#tb').classList.toggle('act', st.act === 'b');
  $('#turn').textContent = 'Turn: Team ' + st.act.toUpperCase();
  $$('.winner').forEach(w => w.textContent = st.a === st.b ? 'It’s a draw!' : (st.a > st.b ? 'Team A wins!' : 'Team B wins!'));
  $$('.fa').forEach(w => w.textContent = st.a); $$('.fb2').forEach(w => w.textContent = st.b);
  save();
}
function go(n) {
  n = Math.max(0, Math.min(D.slides.length - 1, n)); st.i = n;
  $$('.slide').forEach(s => s.hidden = +s.dataset.i !== n);
  $('#cnt').textContent = (n + 1) + ' / ' + D.slides.length;
  $('#bar').style.width = (100 * (n + 1) / D.slides.length) + '%';
  $('#prev').disabled = n === 0; $('#next').disabled = n === D.slides.length - 1;
  if (D.slides[n].end) setTimeout(() => burst(640, 300, 40), 200);
  save();
}
function toast(t) { $$('.toast').forEach(x => x.remove()); const el = document.createElement('div'); el.className = 'toast'; el.textContent = t; stage.appendChild(el); setTimeout(() => el.remove(), 1600); }
function add(team, p) { st[team] = Math.max(0, st[team] + p); paint(); }
function burst(x, y, n = 26) {
  const cols = ['#EDC35F', '#C9B6F0', '#8BD17C', '#FF7A7A', '#7FB6FF'];
  for (let k = 0; k < n; k++) { const c = document.createElement('i'); c.className = 'conf';
    c.style.left = x + 'px'; c.style.top = y + 'px'; c.style.background = cols[k % 5];
    c.style.setProperty('--dx', (Math.random() * 560 - 280) + 'px'); c.style.setProperty('--dy', (Math.random() * 380 - 120) + 'px');
    stage.appendChild(c); setTimeout(() => c.remove(), 1200); }
}
function say(t) { if (D.quiet) return; try { const s = speechSynthesis; s.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; u.rate = .95;
  const vs = s.getVoices().filter(v => /^en/i.test(v.lang)); const pref = ['Sonia', 'Libby', 'Google UK English Female', 'Serena', 'Samantha', 'Karen'];
  u.voice = pref.map(p => vs.find(v => v.name.includes(p))).find(Boolean) || vs[0] || null; s.speak(u); } catch (e) {} }
function pos(el) { const r = el.getBoundingClientRect(), sr = stage.getBoundingClientRect(), k = sr.width / 1280;
  return [(r.left + r.width / 2 - sr.left) / k, (r.top + r.height / 2 - sr.top) / k]; }
function wc(t) { const n = (t.value.trim().match(/\S+/g) || []).length; const o = t.closest('.slide') && $('.wc', t.closest('.slide')); if (o) o.textContent = n + ' words'; }
function fsOn() { return document.fullscreenElement || document.webkitFullscreenElement; }
function fsToggle() {
  const d = document, el = d.documentElement, msg = 'Повний екран тут заблоковано. Відкрийте посилання в браузері й натисніть F11.';
  const fn = fsOn() ? (d.exitFullscreen || d.webkitExitFullscreen) : (el.requestFullscreen || el.webkitRequestFullscreen);
  if (!fn || d.fullscreenEnabled === false) { toast(msg); return; }
  try { const p = fn.call(fsOn() ? d : el); if (p && p.catch) p.catch(() => toast(msg)); } catch (e) { toast(msg); }
}
function fsLabel() { const b = $('#fs'); if (b) b.textContent = fsOn() ? '⛶ Exit full screen' : '⛶ Full screen'; setTimeout(fit, 50); }
document.addEventListener('fullscreenchange', fsLabel); document.addEventListener('webkitfullscreenchange', fsLabel);
let timer = null;
stage.addEventListener('input', e => { if (e.target.matches('.draft')) { wc(e.target); try { localStorage.setItem(KEY + '-draft', e.target.value); } catch (er) {} } });
stage.addEventListener('click', e => {
  const t = e.target;
  const tm = t.closest('[data-team]'); if (tm && !t.closest('.mini')) { st.act = tm.dataset.team; paint(); return; }
  const mn = t.closest('.mini'); if (mn) { add(mn.dataset.t, +mn.dataset.p); return; }
  if (t.closest('#prev')) return go(st.i - 1);
  if (t.closest('#next')) return go(st.i + 1);
  if (t.closest('#fs')) { fsToggle(); return; }
  if (t.closest('#tip')) { const n = $('.slide:not([hidden]) .note'); if (n) n.hidden = !n.hidden; return; }
  const g = t.closest('[data-go]'); if (g) return go(+g.dataset.go);
  if (t.closest('[data-reset]')) { st.a = 0; st.b = 0; st.act = 'a'; st.done = {}; paint(); toast(SOLO ? 'Start again: 0 ★' : 'New game: 0 : 0'); return; }
  const op = t.closest('.opt');
  if (op) { const q = op.closest('.quiz'); if (q.dataset.solved) return;
    const fb = $('.fb', q);
    if (op.dataset.ok) { q.dataset.solved = 1; op.classList.add('ok'); const b = $('.blank', q); if (b && q.dataset.fill) b.textContent = q.dataset.fill;
      fb.className = 'fb y'; fb.innerHTML = q.dataset.why; const [x, y] = pos(op); burst(x, y);
      if (!st.done[q.id]) { st.done[q.id] = 1;
        if (!SOLO) { add(st.act, 10); toast('+10 Team ' + st.act.toUpperCase() + '!'); }
        else if (!q.dataset.miss) { add('a', 1); toast('+1 ★  Great!'); } else toast('Correct!'); }
      if (q.dataset.say) say(q.dataset.say);
    } else { op.classList.remove('bad'); void op.offsetWidth; op.classList.add('bad');
      fb.className = 'fb n'; fb.innerHTML = 'Not quite. ' + q.dataset.hint;
      if (SOLO) { q.dataset.miss = 1; return; }
      st.act = st.act === 'a' ? 'b' : 'a'; paint(); toast('Team ' + st.act.toUpperCase() + ' — your turn!'); }
    return; }
  const mt = t.closest('.mt');
  if (mt) { const box = mt.closest('.match'); if (mt.classList.contains('ok')) return;
    const sel = $('.mt.sel', box);
    if (!sel) { mt.classList.add('sel'); return; }
    if (sel === mt) { mt.classList.remove('sel'); return; }
    if (sel.dataset.m === mt.dataset.m) { sel.classList.remove('sel'); sel.classList.add('ok'); mt.classList.add('ok');
      const [x, y] = pos(mt); burst(x, y, 14); const id = box.id + ':' + mt.dataset.m;
      if (!st.done[id]) { st.done[id] = 1; if (SOLO) { add('a', 1); toast('+1 ★'); } else { add(st.act, 10); toast('+10 Team ' + st.act.toUpperCase() + '!'); } }
      if (!$('.mt:not(.ok)', box)) setTimeout(() => { burst(640, 300, 40); toast('All pairs found!'); }, 500);
    } else { sel.classList.remove('sel'); mt.classList.remove('bad'); void mt.offsetWidth; mt.classList.add('bad');
      if (SOLO) { toast('Not a pair. Try again!'); return; }
      st.act = st.act === 'a' ? 'b' : 'a'; paint(); toast('Not a pair. Team ' + st.act.toUpperCase() + ' — your turn!'); }
    return; }
  const sp = t.closest('[data-spin]');
  if (sp) { const ws = sp.dataset.spin.split('|'), out = $('.spinout', sp.closest('.slide')); let k = 0;
    const iv = setInterval(() => { out.textContent = ws[Math.floor(Math.random() * ws.length)]; if (++k > 14) { clearInterval(iv); say(out.textContent); } }, 70); return; }
  const ua = t.closest('[data-ua]');
  if (ua) { const s = ua.closest('.slide'); s.classList.toggle('noua'); ua.textContent = s.classList.contains('noua') ? 'Show UA' : 'Hide UA'; return; }
  const fl = t.closest('.flip, .fix'); if (fl) { fl.classList.toggle('open'); return; }
  const all = t.closest('[data-all]'); if (all) { $$('.flip, .fix', all.closest('.slide')).forEach(f => f.classList.add('open')); return; }
  const pk = t.closest('.pick, .stamp'); if (pk) { pk.classList.toggle('on'); return; }
  const ck = t.closest('.chk'); if (ck) { ck.classList.toggle('on'); return; }
  const hl = t.closest('[data-hl]'); if (hl) { const box = $('.ptext', hl.closest('.slide')); const on = !hl.classList.contains('on');
    $$('[data-hl]', hl.closest('.slide')).forEach(x => x.classList.remove('on')); box.className = 'ptext'; if (on) { hl.classList.add('on'); box.classList.add(hl.dataset.hl); } return; }
  const sy = t.closest('[data-say]'); if (sy && !sy.classList.contains('quiz')) { say(sy.dataset.say); return; }
  const tr = t.closest('[data-timer]'); if (tr) { const out = $('.clock', tr.closest('.slide'));
    if (timer) { clearInterval(timer); timer = null; tr.textContent = 'Start timer'; return; }
    let left = +tr.dataset.timer; tr.textContent = 'Pause';
    timer = setInterval(() => { left--; out.textContent = String(Math.floor(left / 60)).padStart(2, '0') + ':' + String(left % 60).padStart(2, '0');
      if (left <= 0) { clearInterval(timer); timer = null; tr.textContent = 'Start timer'; toast('Time’s up!'); } }, 1000); return; }
});
document.addEventListener('keydown', e => { if (e.target.matches('textarea')) return;
  if (['ArrowRight', 'PageDown'].includes(e.key)) go(st.i + 1); if (['ArrowLeft', 'PageUp'].includes(e.key)) go(st.i - 1); if (e.key === 'f' || e.key === 'F') fsToggle(); });
function fit() { const k = Math.min(innerWidth / 1280, innerHeight / 720); stage.style.transform = `translate(-50%,-50%) scale(${k})`; }
addEventListener('resize', fit); fit();
window.claude?.hot?.snapshot?.(() => st);
window.claude?.hot?.ready ? window.claude.hot.ready(boot) : boot(window.claude?.hot?.data ?? null);
}
"""


def page(title, deck_id, slides, extra_css='', solo=False, quiet=False, tips=True, extra_js='', theme='brand', hud_left=None, head=''):
    """solo: one student with a star counter instead of two teams; quiet: no speech at all; tips: teacher-notes button;
    theme: 'brand' (default, light Lingo colours) or 'dark' (the original night studio); any other value = no Lingo layer
    (pass your own palette in extra_css). hud_left: HTML that replaces the Lingo logo in the top-left corner (no logo);
    head: extra <head> markup such as another Google Fonts <link>."""
    if theme == 'brand':
        slides = [dict(s, cls='sec-gram') if not s.get('cls') and str(s.get('tag', '')).upper().startswith('GRAMMAR') else s
                  for s in slides]
    data = json.dumps({'id': deck_id, 'slides': slides, 'solo': solo, 'quiet': quiet}, ensure_ascii=False)
    score = SOLO_HUD if solo else TEAM_HUD
    tip = '<button class="nb" id="tip">Підказка вчителю</button>' if tips else ''
    xjs = f'\n<script>{extra_js}</script>' if extra_js else ''
    return f"""<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800;900&family=Playfair+Display:wght@700;800&display=swap" rel="stylesheet">{head}
<style>{CSS}{BRAND_CSS if theme == 'brand' else ''}{extra_css}</style>
<div id="app"><div id="stage">
 <div class="hud">{LOGO if hud_left is None else hud_left}
  <div class="score">{score}</div></div>
 <div id="slides"></div>
 <div class="foot"><button class="nb" id="prev">‹ Back</button><button class="nb" id="fs" title="Full screen (F)">⛶ Full screen</button>{tip}<div class="bar"><i id="bar"></i></div><span class="cnt" id="cnt"></span><button class="nb go" id="next">Next ›</button></div>
</div></div>
<script>window.DECK={data};</script>
<script>{JS}</script>{xjs}
"""


LOGO = '<div class="logo"><b>lingo</b><small>ENGLISH SCHOOL</small></div>'
TEAM_HUD = """<span class="turn" id="turn"></span>
   <div class="team" id="ta" data-team="a" style="--c:var(--gold)"><span class="nm">TEAM A</span><span class="pt" id="pa">0</span><button class="mini" data-t="a" data-p="-10" aria-label="Team A minus 10">−</button><button class="mini" data-t="a" data-p="10" aria-label="Team A plus 10">+</button></div>
   <div class="team" id="tb" data-team="b" style="--c:var(--lil)"><span class="nm">TEAM B</span><span class="pt" id="pb">0</span><button class="mini" data-t="b" data-p="-10" aria-label="Team B minus 10">−</button><button class="mini" data-t="b" data-p="10" aria-label="Team B plus 10">+</button></div>"""
SOLO_HUD = """<div class="team act" id="ta" style="--c:var(--gold)"><span class="nm">MY STARS ★</span><span class="pt" id="pa">0</span><button class="mini" data-t="a" data-p="-1" aria-label="Minus 1 star">−</button><button class="mini" data-t="a" data-p="1" aria-label="Plus 1 star">+</button></div>"""


# ---------- helpers for content ----------
def quiz(qid, sent, opts, ok, fill, why, hint, say=None, cls='c3', extra=''):
    o = ''.join(f'<button class="opt"{" data-ok=1" if i == ok else ""}>{x}</button>' for i, x in enumerate(opts))
    return (f'<div class="quiz" id="{qid}" data-fill="{fill}" data-why="{why}" data-hint="{hint}"' + (f' data-say="{say}"' if say else '') + '>'
            f'<div class="sent hi">{sent}</div><div class="g {cls} opts">{o}</div><div class="fb">&nbsp;</div>{extra}</div>')


def B(t='____'):
    return f'<span class="blank">{t}</span>'


def flipgrid(pairs):
    cells = ''.join(f'<div class="card flip"><div class="v">{a}</div><div class="q">?</div><div class="a">{b}</div></div>' for a, b in pairs)
    return f'<div class="g c4">{cells}</div><div class="row" style="margin-top:16px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>'


def fixlist(items):
    rows = ''.join(f'<div class="fix"><div class="card bad">{a}</div><div class="card good"><em>click to check</em><span>{b}</span></div></div>' for a, b in items)
    return f'<div class="g" style="gap:12px">{rows}</div><div class="row" style="margin-top:14px;justify-content:flex-end"><button class="nb go" data-all>Show all</button></div>'


def title_slide(kicker, big, sub):
    return {'html': f'''<div style="position:absolute;inset:0">
 <div class="tag" style="display:inline-block">{kicker}</div>
 <div style="font:800 76px/1.02 'Playfair Display',Georgia,serif;margin-top:22px;letter-spacing:-.02em">{big}</div>
 <div class="m" style="font-size:24px;margin-top:14px">{sub}</div>
 <div class="row" style="margin-top:44px;gap:16px"><button class="nb go" data-go="1" style="height:58px;font-size:22px;padding:0 30px">Start the show ›</button><button class="nb" data-reset>New game: 0 : 0</button></div>
 <div class="m" style="margin-top:26px;font-size:16px;max-width:640px">Click a team at the top to choose who answers. Correct answer = +10 points automatically. Wrong answer = the other team’s turn.</div>
 <img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:10px;bottom:-10px;height:560px">
</div>''', 'notes': '15 хв. Поділіть групу на 2 команди. Натисніть на команду вгорі — вона відповідає. Правильна відповідь сама додає 10 балів, неправильна передає хід іншій команді.\nБали можна правити кнопками − / +. Стрілки ← → на клавіатурі гортають слайди.'}


def end_slide(line, solo=False):
    if solo:
        return {'end': 1, 'html': f'''<div style="position:absolute;inset:0">
 <div style="font:800 64px/1.05 'Playfair Display',Georgia,serif;margin-top:10px">Well done!</div>
 <div class="row" style="gap:16px;margin-top:26px"><div class="card" style="border:2px solid var(--gold);font-size:30px;font-weight:800;padding:14px 26px">My stars: <span class="k">★ <span class="fa"></span></span></div></div>
 <div class="m" style="font-size:22px;margin-top:28px;max-width:660px">{line}</div>
 <div class="row" style="gap:14px;margin-top:30px"><button class="nb" data-go="0">‹ Back to start</button></div>
 <img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:10px;bottom:-10px;height:560px">
 <img src="img/trophy.webp" alt="" style="position:absolute;right:430px;top:20px;width:120px">
</div>'''}
    return {'end': 1, 'html': f'''<div style="position:absolute;inset:0">
 <div style="font:800 64px/1.05 'Playfair Display',Georgia,serif;margin-top:10px" class="winner"></div>
 <div class="row" style="gap:16px;margin-top:26px"><div class="card" style="border:2px solid var(--gold);font-size:28px;font-weight:800;padding:14px 26px"><span class="k">TEAM A</span>&nbsp;&nbsp;<span class="fa"></span></div>
 <div class="card" style="border:2px solid var(--lil);font-size:28px;font-weight:800;padding:14px 26px"><span class="l">TEAM B</span>&nbsp;&nbsp;<span class="fb2"></span></div></div>
 <div class="m" style="font-size:22px;margin-top:28px;max-width:660px">{line}</div>
 <div class="row" style="gap:14px;margin-top:30px"><button class="nb" data-go="0">‹ Back to start</button><button class="nb" data-reset>New game</button></div>
 <img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:10px;bottom:-10px;height:560px">
 <img src="img/trophy.webp" alt="" style="position:absolute;right:430px;top:20px;width:120px">
</div>''', 'notes': 'Переможцям — Lingo Coins. «New game» обнуляє рахунок для наступної групи.'}


