"""Generate two interactive game-show decks (Go Getter 4) as artifact pages."""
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
#p7 .sent{font-size:26px;padding:16px}
#p7 .opts{gap:10px;margin-top:14px}
#p7 .opt{padding:12px;font-size:22px}
#p7 .fb{font-size:20px;margin-top:12px}
@media (prefers-reduced-motion:reduce){.conf{display:none}.opt.bad{animation:none}}
"""

JS = r"""
{
const D = window.DECK, KEY = 'lingo-deck-' + D.id;
const $ = (q, el = document) => el.querySelector(q), $$ = (q, el = document) => [...el.querySelectorAll(q)];
let st = { a: 0, b: 0, act: 'a', i: 0, done: {} };
const stage = $('#stage');
function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
function boot(saved) {
  try { const s = saved && saved.i != null ? saved : JSON.parse(localStorage.getItem(KEY) || 'null'); if (s) st = Object.assign(st, s); } catch (e) {}
  $('#slides').innerHTML = D.slides.map((s, i) =>
    `<section class="slide" data-i="${i}" hidden>${s.tag ? `<div class="tag">${s.tag}</div>` : ''}${s.title ? `<h2>${s.title}</h2>` : ''}${s.sub ? `<div class="sub">${s.sub}</div>` : ''}<div class="body">${s.html}</div>${s.notes ? `<div class="note" hidden>${s.notes}</div>` : ''}</section>`).join('');
  $$('.draft').forEach(t => { try { t.value = localStorage.getItem(KEY + '-draft') || ''; } catch (e) {} wc(t); });
  paint(); go(Math.min(st.i || 0, D.slides.length - 1));
}
function paint() {
  $('#pa').textContent = st.a; $('#pb').textContent = st.b;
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
function toast(t) { const el = document.createElement('div'); el.className = 'toast'; el.textContent = t; stage.appendChild(el); setTimeout(() => el.remove(), 1600); }
function add(team, p) { st[team] = Math.max(0, st[team] + p); paint(); }
function burst(x, y, n = 26) {
  const cols = ['#EDC35F', '#C9B6F0', '#8BD17C', '#FF7A7A', '#7FB6FF'];
  for (let k = 0; k < n; k++) { const c = document.createElement('i'); c.className = 'conf';
    c.style.left = x + 'px'; c.style.top = y + 'px'; c.style.background = cols[k % 5];
    c.style.setProperty('--dx', (Math.random() * 560 - 280) + 'px'); c.style.setProperty('--dy', (Math.random() * 380 - 120) + 'px');
    stage.appendChild(c); setTimeout(() => c.remove(), 1200); }
}
function say(t) { try { const s = speechSynthesis; s.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; u.rate = .95;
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
  if (t.closest('[data-reset]')) { st.a = 0; st.b = 0; st.act = 'a'; st.done = {}; paint(); toast('New game: 0 : 0'); return; }
  const op = t.closest('.opt');
  if (op) { const q = op.closest('.quiz'); if (q.dataset.solved) return;
    const fb = $('.fb', q);
    if (op.dataset.ok) { q.dataset.solved = 1; op.classList.add('ok'); const b = $('.blank', q); if (b && q.dataset.fill) b.textContent = q.dataset.fill;
      fb.className = 'fb y'; fb.innerHTML = q.dataset.why; const [x, y] = pos(op); burst(x, y);
      if (!st.done[q.id]) { st.done[q.id] = 1; add(st.act, 10); toast('+10 Team ' + st.act.toUpperCase() + '!'); }
      if (q.dataset.say) say(q.dataset.say);
    } else { op.classList.remove('bad'); void op.offsetWidth; op.classList.add('bad');
      fb.className = 'fb n'; fb.innerHTML = 'Not quite. ' + q.dataset.hint;
      st.act = st.act === 'a' ? 'b' : 'a'; paint(); toast('Team ' + st.act.toUpperCase() + ' — your turn!'); }
    return; }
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


def page(title, deck_id, slides):
    data = json.dumps({'id': deck_id, 'slides': slides}, ensure_ascii=False)
    return f"""<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800;900&family=Playfair+Display:wght@700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
<div id="app"><div id="stage">
 <div class="hud"><div class="logo"><b>lingo</b><small>ENGLISH SCHOOL</small></div>
  <div class="score"><span class="turn" id="turn"></span>
   <div class="team" id="ta" data-team="a" style="--c:var(--gold)"><span class="nm">TEAM A</span><span class="pt" id="pa">0</span><button class="mini" data-t="a" data-p="-10" aria-label="Team A minus 10">−</button><button class="mini" data-t="a" data-p="10" aria-label="Team A plus 10">+</button></div>
   <div class="team" id="tb" data-team="b" style="--c:var(--lil)"><span class="nm">TEAM B</span><span class="pt" id="pb">0</span><button class="mini" data-t="b" data-p="-10" aria-label="Team B minus 10">−</button><button class="mini" data-t="b" data-p="10" aria-label="Team B plus 10">+</button></div>
  </div></div>
 <div id="slides"></div>
 <div class="foot"><button class="nb" id="prev">‹ Back</button><button class="nb" id="fs" title="Full screen (F)">⛶ Full screen</button><button class="nb" id="tip">Підказка вчителю</button><div class="bar"><i id="bar"></i></div><span class="cnt" id="cnt"></span><button class="nb go" id="next">Next ›</button></div>
</div></div>
<script>window.DECK={data};</script>
<script>{JS}</script>
"""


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


def end_slide(line):
    return {'end': 1, 'html': f'''<div style="position:absolute;inset:0">
 <div style="font:800 64px/1.05 'Playfair Display',Georgia,serif;margin-top:10px" class="winner"></div>
 <div class="row" style="gap:16px;margin-top:26px"><div class="card" style="border:2px solid var(--gold);font-size:28px;font-weight:800;padding:14px 26px"><span class="k">TEAM A</span>&nbsp;&nbsp;<span class="fa"></span></div>
 <div class="card" style="border:2px solid var(--lil);font-size:28px;font-weight:800;padding:14px 26px"><span class="l">TEAM B</span>&nbsp;&nbsp;<span class="fb2"></span></div></div>
 <div class="m" style="font-size:22px;margin-top:28px;max-width:660px">{line}</div>
 <div class="row" style="gap:14px;margin-top:30px"><button class="nb" data-go="0">‹ Back to start</button><button class="nb" data-reset>New game</button></div>
 <img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:10px;bottom:-10px;height:560px">
 <img src="img/trophy.webp" alt="" style="position:absolute;right:430px;top:20px;width:120px">
</div>''', 'notes': 'Переможцям — Lingo Coins. «New game» обнуляє рахунок для наступної групи.'}


# ================= DECK 1: Writing =================
W = []
t = title_slide('GO GETTER 4 · 1.7 WRITING', 'My best friend', 'Writing show: verbs · adjectives · your text')
W.append(t)
ADJ = [('kind', 'hug'), ('funny', 'laugh'), ('loyal', 'hands'), ('generous', 'gift'), ('talkative', 'chat'), ('honest', 'halo'), ('sporty', 'ball'), ('creative', 'art')]
W.append({'tag': 'WARM-UP · 2 MIN', 'title': 'What makes a great friend?', 'sub': 'Click your TOP 3. Then say why: “A great friend is … because …”',
          'html': '<div class="g c4" style="gap:18px">' + ''.join(f'<div class="card pick row" style="height:150px"><img class="ic" src="img/{i}.webp" alt=""><b>{w}</b></div>' for w, i in ADJ) + '</div>',
          'notes': 'Кожен учень обирає 3 риси (клік підсвічує) і пояснює одним реченням. Опозиції: shy ↔ talkative, mean ↔ generous, serious ↔ funny.\nЦі слова знадобляться в абзаці Personality.'})
W.append({'tag': 'IRREGULAR VERBS · 3 MIN', 'title': 'Past forms: fast round', 'sub': 'Teams take turns. Say the past form, then click to check. Correct = +10 (use the + button).',
          'html': flipgrid([('meet', 'met'), ('come', 'came'), ('give', 'gave'), ('find', 'found'), ('think', 'thought'), ('understand', 'understood'),
                            ('wear', 'wore'), ('tell', 'told'), ('become', 'became'), ('get', 'got'), ('make', 'made'), ('buy', 'bought')]),
          'notes': 'Учитель називає дієслово, команда відповідає формою минулого часу, клік — перевірка. Бали — кнопкою + біля команди.\nБонус: речення про першу зустріч з другом: We met… / She gave me… / I thought…'})
QW = [('w1', 'VERBS · ROUND 1', f'We {B()} at a summer camp two years ago.', ['meeted', 'met', 'were meet'], 1, 'met', 'meet → met (irregular verb).', 'meet is irregular.', 'We met at a summer camp two years ago.'),
      ('w2', 'VERBS · ROUND 2', f'At first I {B()} she was shy, but then …', ['thought', 'thinked', 'think'], 0, 'thought', 'think → thought.', 'think is irregular.', 'At first I thought she was shy.'),
      ('w3', 'VERBS · ROUND 3', f'I {B()} alone by the lake when she came and said hi.', ['sat was', 'was sitting', 'were sitting'], 1, 'was sitting', 'Long action (was + -ing) + short action (Past Simple).', 'I → was, not were.', 'I was sitting alone by the lake when she came and said hi.')]
for qid, tag, sent, opts, ok, fill, why, hint, say in QW:
    W.append({'tag': tag + ' · 10 POINTS', 'title': 'Choose the correct answer', 'sub': 'Choose the team at the top, then click the answer.',
              'html': quiz(qid, sent, opts, ok, fill, why, hint, say), 'notes': 'Команда радиться 10 секунд. Правильно — +10 автоматично, неправильно — хід іншої команди.'})
TABLE = [('small', 'new', 'black', 'backpack'), ('long', '—', 'dark', 'hair'), ('big', 'old', 'blue', 'hoodie'), ('—', 'new', 'white', 'trainers')]
heads = [('SIZE', 'gold'), ('AGE', 'lil'), ('COLOUR', 'oli'), ('NOUN', 'wht')]
tbl = '<div class="g c4" style="gap:12px">' + ''.join(f'<div class="pill {c}" style="text-align:center;padding:10px">{h}</div>' for h, c in heads)
for r in TABLE:
    tbl += ''.join(f'<div class="card" style="text-align:center;padding:12px;font-size:22px;font-weight:800;{"color:var(--line)" if x == "—" else ""}">{x}</div>' for x in r)
tbl += '</div>'
W.append({'tag': 'ADJECTIVE ORDER · 3 MIN', 'title': 'Two adjectives? Keep the order!', 'sub': 'size → age → colour → noun',
          'html': f'<div class="g" style="grid-template-columns:minmax(0,3fr) minmax(0,1.15fr);gap:22px">{tbl}<div class="card hi" style="font-size:20px;line-height:1.6"><b class="k">Say it!</b><br>a small new black backpack<br>long dark hair<br>a big old blue hoodie<br>new white trainers<br><br><span class="m" style="font-size:17px">Your turn: “Today I’m wearing a …”</span></div></div>',
          'notes': 'Власні приклади (не з підручника). Учні складають 2 приклади про свій одяг: Today I’m wearing a … .\nПорядок: розмір → вік → колір → іменник.'})
QA = [('w4', 'ADJECTIVES · ROUND 4', f'She’s got {B()} .', ['brown long hair', 'hair long brown', 'long brown hair'], 2, 'long brown hair', 'size → colour → noun', 'Size comes before colour.', 'She has got long brown hair.'),
      ('w5', 'ADJECTIVES · ROUND 5', f'He usually wears {B()} .', ['a black new jacket', 'a new black jacket', 'a jacket new black'], 1, 'a new black jacket', 'age → colour → noun', 'Age comes before colour.', 'He usually wears a new black jacket.'),
      ('w6', 'ADJECTIVES · ROUND 6', f'They’ve got {B()} .', ['a small old white dog', 'an old white small dog', 'a white small old dog'], 0, 'a small old white dog', 'size → age → colour → noun', 'Size first, then age, then colour.', 'They have got a small old white dog.')]
for qid, tag, sent, opts, ok, fill, why, hint, say in QA:
    W.append({'tag': tag + ' · 10 POINTS', 'title': 'Choose the correct answer', 'sub': 'Choose the team at the top, then click the answer.',
              'html': quiz(qid, sent, opts, ok, fill, why, hint, say), 'notes': 'Попросіть пояснити правило: size → age → colour → noun.'})
TEXT = ('<div class="ptext">'
        '<p><span class="ph gold">1 APPEARANCE</span>My best friend is called Lily. She’s quite short and slim, with <span class="h-a">long red hair</span> and green eyes. '
        'She loves bright colours and usually wears <span class="h-a">a big yellow raincoat</span> and <span class="h-a">old white trainers</span>.</p>'
        '<p><span class="ph lil">2 HOW WE MET</span>We <span class="h-v">met</span> two years ago at a summer camp. <span class="h-p">I <span class="h-v">was</span> sitting alone by the lake when Lily <span class="h-v">came</span></span> '
        'and <span class="h-v">gave</span> me half of her sandwich. We started talking and <span class="h-v">found out</span> we both love animals. '
        '<span class="h-o">At first I <span class="h-v">thought</span> she was too loud, but then I <span class="h-v">understood</span> she was just really friendly.</span></p>'
        '<p><span class="ph oli">3 PERSONALITY</span>Lily is kind and very funny. She always makes me laugh, even on bad days. She’s a bit messy, but she’s the most loyal friend in the world!</p></div>')
TASKS = [('hv', 'gold', 'Irregular verbs in the past'), ('ha', 'lil', 'Nouns with two adjectives'), ('hp', 'grn', 'A long action + a short action'), ('ho', 'redb', 'A change of opinion')]
tasks = ''.join(f'<button class="card task" data-hl="{c}"><span class="n {col}">{i + 1}</span><span>{t}</span></button>' for i, (c, col, t) in enumerate(TASKS))
W.append({'tag': 'MODEL TEXT + DETECTIVE · 4 MIN', 'title': 'My best friend — by Mia', 'sub': 'Read. Then find things in the text. Click a task to check.',
          'html': f'<div class="g" style="grid-template-columns:minmax(0,2.35fr) minmax(0,1fr);gap:20px"><div class="card">{TEXT}</div><div class="g" style="gap:12px;align-content:start">{tasks}<div class="m" style="font-size:15px">First team to find it: +10 with the + button.</div></div></div>',
          'notes': 'Спершу читаємо по абзацах: What does Lily look like? How did they meet? What is she like?\nПотім «детектив»: команди шукають, клік по завданню підсвічує відповідь у тексті.\nВідповіді: 1) met, was, came, gave, found out, thought, understood; 2) long red hair, a big yellow raincoat, old white trainers; 3) I was sitting… when Lily came; 4) At first I thought…, but then…'})
W.append({'tag': 'EDITOR MODE · 2 MIN', 'title': 'Fix the mistakes', 'sub': 'One mistake in each sentence. Say the correct version, then click to check.',
          'html': fixlist([('She has got blonde long hair.', 'She has got long blonde hair.'), ('We meeted at a football club.', 'We met at a football club.'),
                           ('I was play tennis when he asked to join.', 'I was playing tennis when he asked to join.'), ('He always wears old big sweaters.', 'He always wears big old sweaters.')]),
          'notes': 'Типові помилки з письма: порядок прикметників, неправильні дієслова, Past Continuous. Бали — кнопкою +.'})
COLS = [('APPEARANCE', 'gold', ['She’s quite tall / of medium height.', 'He’s got short curly hair.', 'She usually wears …', 'He always looks …']),
        ('HOW WE MET', 'lil', ['We met … years ago at / in …', 'I was … when he/she …', 'We became friends because …', 'At first I thought …, but then …']),
        ('PERSONALITY', 'oli', ['She’s really … and a bit …', 'He always makes me laugh.', 'She’s the kind of person who …', 'He’s … but he’s also …'])]
W.append({'tag': 'PHRASE BANK', 'title': 'Useful language for your text', 'sub': 'Choose one phrase from each column and say it about your friend.',
          'html': '<div class="g c3">' + ''.join(f'<div><div class="pill {c}" style="display:block;text-align:center;padding:10px">{h}</div><div class="card" style="margin-top:10px;font-size:20px;line-height:1.5;min-height:300px">' + ''.join(f'<div class="pick" style="padding:8px 6px;border-radius:10px;border:1px solid transparent">{x}</div>' for x in it) + '</div></div>' for h, c, it in COLS) + '</div>',
          'notes': 'Учні обирають по 1 фразі з кожної колонки (клік підсвічує) і кажуть речення про свого друга усно — розминка перед письмом.'})
CHK = ['3 paragraphs', '2 nouns with 2 adjectives', '3+ irregular past verbs', 'was / were + -ing … when …', '3 personality adjectives']
W.append({'tag': 'WRITING TIME', 'title': 'Write about your best friend', 'sub': '80–100 words · 3 paragraphs: looks · how you met · personality',
          'html': '<div class="g" style="grid-template-columns:minmax(0,1fr) minmax(0,1.55fr);gap:20px;height:100%"><div class="card">'
                  + ''.join(f'<div class="chk"><i></i>{c}</div>' for c in CHK)
                  + '<div class="row" style="margin-top:16px"><span class="clock" style="font-size:40px;font-weight:900;font-variant-numeric:tabular-nums">10:00</span><button class="nb go" data-timer="600">Start timer</button></div></div>'
                  + '<div style="display:flex;flex-direction:column;gap:8px;min-height:0"><textarea class="draft" id="draft-w" placeholder="My best friend is called …"></textarea><div class="m wc" style="text-align:right">0 words</div></div></div>',
          'notes': 'Онлайн: учень може писати прямо тут (текст зберігається в цьому браузері), лічильник показує кількість слів. Таймер — 10 хв.\nПеревірка за чеклістом: учні ставлять галочки собі або другові.'})
W.append(end_slide('Winners get Lingo Coins. Homework: write about YOUR best friend (80–100 words).'))

# ================= DECK 2: Present Perfect =================
P = []
P.append(title_slide('GO GETTER 4 · 3.2 GRAMMAR', 'Have you ever…?', 'Present Perfect · ever & never'))
HOOK = [('game', 'I’ve played Minecraft for 5 hours non-stop.'), ('sushi', 'I’ve eaten sushi.'), ('mic', 'I’ve been to a real concert.'),
        ('fire', 'I’ve never posted a TikTok.'), ('sleep', 'I’ve fallen asleep during a film.'), ('phone', 'I’ve never broken my phone screen.')]
P.append({'tag': 'WARM-UP · 2 MIN', 'title': 'Hands up if it’s TRUE for you!', 'sub': 'Click the sentences that are true for most of the class.',
          'html': '<div class="g c2" style="gap:16px">' + ''.join(f'<div class="card pick row" style="height:112px"><img class="ic" src="img/{i}.webp" alt=""><span style="font-size:22px;font-weight:700">{t}</span></div>' for i, t in HOOK) + '</div>',
          'notes': 'Читаєте речення — учні піднімають руку, якщо це правда про них. Запитайте 1–2 учнів: Really? When did you…?\nУсі речення — про досвід у житті без «коли». Це і є Present Perfect.'})
P.append({'tag': 'STEP 1 · WHEN?', 'title': 'Present Perfect = your life experience', 'sub': 'It happened in your life. WHEN? — not important!',
          'html': '<div class="tl"><div class="ln"></div><div class="ar"></div><span class="m" style="position:absolute;left:10px;top:106px">you were born</span>'
                  + ''.join(f'<div class="dot" style="left:{x}px" data-say="{s}"><span>{lb}</span></div>' for x, lb, s in [(230, 'concert', 'I have been to a concert.'), (470, 'sushi', 'I have eaten sushi.'), (720, 'Lviv', 'I have been to Lviv.')])
                  + '<span class="pill lil now">NOW</span></div>'
                  + '<div class="g c2" style="margin-top:20px"><div class="card hi" style="border-color:var(--gold);font-size:26px;text-align:center;padding:22px"><div class="k" style="font-weight:800">Present Perfect</div>I’ve been to Lviv.<div class="m" style="font-size:18px">sometime in my life — no date</div></div>'
                  + '<div class="card" style="font-size:26px;text-align:center;padding:22px"><div class="l" style="font-weight:800">Past Simple</div>I went to Lviv last summer.<div class="m" style="font-size:18px">we say WHEN → Past Simple</div></div></div>',
          'notes': 'Головна ідея: досвід «за все життя», час не називаємо. Клік на крапку на лінії озвучує речення.\nЯк тільки з’являється «коли» (yesterday, last summer, in 2024) — Past Simple.\nДіалог: Have you ever been to Lviv? — Yes, I have. — When did you go? — Last summer.'})
FORM = [('+', 'grn', 'I<b class="k">’ve watched</b> all seasons of <span class="l">Stranger Things</span>.<br>She<b class="k">’s won</b> a Brawl Stars tournament.'),
        ('−', 'redb', 'We <b class="k">haven’t seen</b> the new Marvel film.<br>He <b class="k">hasn’t finished</b> the game yet.'),
        ('?', 'lil', '<b class="k">Have</b> you ever <b class="k">tried</b> bubble tea?<br>Yes, I <b class="k">have</b>. / No, I <b class="k">haven’t</b>.')]
P.append({'tag': 'STEP 2 · HOW?', 'title': 'have / has + V3', 'sub': 'V3 = past participle: played, watched … been, eaten, seen',
          'html': '<div class="g" style="grid-template-columns:minmax(0,2.6fr) minmax(0,1fr);gap:20px"><div class="g" style="gap:14px">'
                  + ''.join(f'<div class="row"><div class="pill {c}" style="width:74px;height:96px;display:grid;place-items:center;font-size:40px">{s}</div><div class="card" style="flex:1;font-size:22px;line-height:1.5">{t}</div></div>' for s, c, t in FORM)
                  + '</div><div class="card hi" style="border-color:var(--gold);font-size:22px;line-height:1.6;text-align:center"><span class="l">I / you / we / they</span><br><b>have → ’ve</b><br>haven’t<br><br><span class="l">he / she / it</span><br><b>has → ’s</b><br>hasn’t</div></div>',
          'notes': 'Формула: have/has + V3. he/she/it → has. Короткі відповіді: Yes, I have / No, I haven’t (без V3!).\nКожен учень: 1 речення «+» і 1 «−» про себе.'})
P.append({'tag': 'STEP 3 · EVER & NEVER', 'title': 'ever = in your life · never = not ever', 'sub': 'Place: have / has + ever / never + V3',
          'html': '<div class="g c2" style="gap:18px">'
                  '<div class="card hi" style="font-size:22px;line-height:1.55"><b class="l">EVER</b> <span class="m">· questions</span><br>Have you <b class="k">ever</b> met a famous person?<br>Has he <b class="k">ever</b> ridden a roller coaster?</div>'
                  '<div class="card hi" style="border-color:var(--gold);font-size:22px;line-height:1.55"><b class="k">NEVER</b> <span class="m">· the verb stays positive!</span><br>I’ve <b class="k">never</b> been to Japan.<br>She’s <b class="k">never</b> eaten sushi.</div>'
                  '<div class="card" style="border:2px solid var(--red);font-size:22px;line-height:1.6"><span class="r">✗</span> I haven’t never been to Japan.<br><span class="gr">✓</span> I’ve never been to Japan.</div>'
                  '<div class="card" style="font-size:22px;line-height:1.6">go → <b class="k">been</b> <span class="m">(went and came back)</span><br>I’ve never <b class="k">been</b> scuba diving.</div></div>',
          'notes': 'never вже містить «ні» → дієслово стверджувальне: I’ve never…, не «I haven’t never».\never — переважно в питаннях. Про досвід з go — been: I’ve been to Paris.'})
P.append({'tag': 'BOSS LEVEL · 2 MIN', 'title': 'V3 fast round', 'sub': 'Teams take turns. Say the V3, then click to check. Correct = +10 (use the + button).',
          'html': flipgrid([('be', 'been'), ('do', 'done'), ('see', 'seen'), ('eat', 'eaten'), ('win', 'won'), ('ride', 'ridden'),
                            ('break', 'broken'), ('fly', 'flown'), ('swim', 'swum'), ('take', 'taken'), ('write', 'written'), ('fall', 'fallen')]),
          'notes': 'Учитель називає інфінітив, команда — V3, клік — перевірка. Бонус: питання Have you ever + V3?'})
QP = [('p1', 'ROUND 1', f'I {B()} a horror film alone at night.', ['haven’t never watched', 'have never watched', 'has never watched'], 1, 'have never watched', 'never + positive verb: have never + V3.', 'never already means “not”.', 'I have never watched a horror film alone at night.'),
      ('p2', 'ROUND 2', f'{B("___")} you ever {B("___")} sushi?', ['Did … eaten', 'Have … ate', 'Have … eaten'], 2, None, 'Have you ever eaten sushi? — Have + you + ever + V3.', 'eat → ate → eaten.', 'Have you ever eaten sushi?'),
      ('p3', 'ROUND 3', f'My sister {B()} to a K-pop concert.', ['has been', 'have been', 'has went'], 0, 'has been', 'she → has + V3 (go → been).', 'she → has; go → been.', 'My sister has been to a K-pop concert.'),
      ('p4', 'ROUND 4', f'“Have you ever beaten your dad at EA FC?” “Yes, I {B()} !”', ['did', 'have', 'beaten'], 1, 'have', 'Short answer: Yes, I have. / No, I haven’t.', 'Answer with the same helper verb as the question.', 'Yes, I have!'),
      ('p5', 'ROUND 5', f'I {B()} Wednesday on Netflix last weekend.', ['watched', 'have watched', 'have watch'], 0, 'watched', 'last weekend = WHEN → Past Simple!', 'Look for a time word.', 'I watched Wednesday on Netflix last weekend.'),
      ('p6', 'ROUND 6', f'My brother {B()} his phone screen three times!', ['has broke', 'have broken', 'has broken'], 2, 'has broken', 'he → has + V3 (break → broken).', 'break → broke → broken.', 'My brother has broken his phone screen three times!')]
for qid, tag, sent, opts, ok, fill, why, hint, say in QP:
    q = quiz(qid, sent, opts, ok, fill or '', why, hint, say)
    P.append({'tag': tag + ' · 10 POINTS', 'title': 'Choose the correct answer', 'sub': 'Choose the team at the top, then click the answer.',
              'html': q, 'notes': 'Команда радиться 10 секунд. Правильно — +10 автоматично, неправильно — хід іншої команди.'})
P.append({'tag': 'EDITOR MODE · 2 MIN', 'title': 'Fix the mistakes', 'sub': 'One mistake in each sentence. Say the correct version, then click to check.',
          'html': fixlist([('I have never ate sushi.', 'I have never eaten sushi.'), ('She haven’t seen the new Spider-Man film.', 'She hasn’t seen the new Spider-Man film.'),
                           ('I haven’t never played Roblox.', 'I’ve never played Roblox.'), ('I have seen that video yesterday.', 'I saw that video yesterday.')]),
          'notes': 'Типові помилки: V2 замість V3, have/has, подвійне заперечення, Present Perfect з «yesterday».'})
BINGO = [('coaster', 'ridden a really scary roller coaster'), ('star', 'met a famous person'), ('fire', 'gone viral online'), ('sleep', 'stayed up all night'),
         ('plane', 'flown on a plane'), ('boba', 'tried bubble tea'), ('ghost', 'watched an anime series'), ('headph', 'sung karaoke'), ('broken', 'forgotten a friend’s birthday')]
P.append({'tag': 'SPEAKING · 3 MIN', 'title': 'Find someone who has…', 'sub': 'Ask “Have you ever…?” Yes? Click the box and ask: “When did you…?”',
          'html': '<div class="g" style="grid-template-columns:minmax(0,2.6fr) minmax(0,1fr);gap:20px"><div class="g c3" style="gap:12px">'
                  + ''.join(f'<div class="card stamp row" style="height:112px"><img class="ic" src="img/{i}.webp" alt="" style="width:52px;height:52px"><span style="font-size:18px;font-weight:700">{t}</span></div>' for i, t in BINGO)
                  + '</div><div class="card hi" style="border-color:var(--gold);font-size:19px;line-height:1.55"><b class="k">A:</b> Have you ever flown on a plane?<br><b class="l">B:</b> Yes, I have.<br><b class="k">A:</b> When did you fly?<br><b class="l">B:</b> Last summer. I flew to …<br><br><span class="m">Present Perfect → Past Simple</span></div></div>',
          'notes': 'Онлайн: учні по черзі питають одне одного; клік ставить YES на клітинку. Офлайн: ходять по класу.\nМета — 3 «Yes» + одне уточнення в Past Simple. Звіт: Anna has flown on a plane. She flew to Spain last summer.'})
lie = quiz('p7', 'Lingo the cat says… Which one is the LIE?', ['I’ve been to space.', 'I’ve never eaten fish.', 'I’ve won a gaming tournament.'], 1, '',
           'LIE: “I’ve never eaten fish.” Lingo LOVES fish! Now your turn: 2 truths + 1 lie about you.', 'Think: what do cats love to eat?', None, cls='')
P.append({'tag': 'BONUS · TWO TRUTHS AND A LIE · 10 POINTS', 'title': 'Two truths and a lie', 'sub': 'Click the sentence that is NOT true.',
          'html': f'<div style="width:760px">{lie}</div><img class="cat" src="img/cat.webp" alt="Lingo the cat" style="right:0;bottom:-10px;height:440px">',
          'notes': 'Котик Lingo каже три речення. Яке з них неправда? Потім кожен учень вигадує 2 правди й 1 неправду про себе в Present Perfect.'})
CH = [('USE', 'gold', 'Life experience.<br>No time mentioned.<br><i class="m">I’ve tried sushi.</i>'),
      ('FORM', 'lil', 'have / has + V3<br>haven’t / hasn’t + V3<br><i class="m">Have you …? Has she …?</i>'),
      ('EVER / NEVER', 'oli', 'Have you ever …?<br>I’ve never … (no “not”!)<br><i class="m">go → been</i>'),
      ('VS PAST SIMPLE', 'wht', 'When? → Past Simple<br>yesterday, last week,<br><i class="m">in 2025, two days ago</i>')]
P.append({'tag': 'CHEAT SHEET', 'title': 'Present Perfect in 30 seconds', 'sub': None,
          'html': '<div class="g c4">' + ''.join(f'<div><div class="pill {c}" style="display:block;text-align:center;padding:10px">{h}</div><div class="card" style="margin-top:10px;font-size:22px;line-height:1.6;min-height:300px">{t}</div></div>' for h, c, t in CH) + '</div>',
          'notes': 'Підсумок: Коли вживаємо? Формула? Де ставимо never? Що робимо, якщо є yesterday?'})
P.append(end_slide('Winners get Lingo Coins. Homework: write 2 things you’ve done and 1 you’ve never done — one is a lie!'))

for folder, title, did, sl in [('2026-12-07_gg4-1-7-writing-interactive', 'My Best Friend Show', 'gg4-writing-friend', W),
                               ('2026-12-07_gg4-3-2-present-perfect-interactive', 'Have You Ever Show', 'gg4-present-perfect', P)]:
    open(R + folder + '/index.html', 'w').write(page(title, did, sl))
    print(folder, len(sl), 'slides')
