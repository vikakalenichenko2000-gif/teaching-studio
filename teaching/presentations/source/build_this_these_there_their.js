const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const sharp = require("sharp");
const { applyTheme } = require(process.env.SKILL + "/scripts/apply_theme.js");

const OUT = process.argv[2];
const IMG = process.env.IMGDIR;
const CAT = process.env.CAT;
const HEAD = "Press Start 2P", BODY = "Nunito";
const THEME = {
  name: "Lingo Block Quest", headFontFace: HEAD, bodyFontFace: BODY,
  colors: { dk1: "152547", lt1: "F4EFFC", dk2: "1B2D5A", lt2: "C9BFE6", accent1: "EDC35F", accent2: "7CE05A", accent3: "5AD1F0", accent4: "FF6FAE", accent5: "C9B3F2", accent6: "FF5A5A", hlink: "EDC35F", folHlink: "7CE05A" },
};
const H = { bg: "152547", panel: "22386B", panel2: "2C4580", line: "4A63A8", text: "F4EFFC", muted: "C9BFE6", gold: "EDC35F", goldD: "A97E22", lime: "7CE05A", limeD: "3F8A2B", cyan: "5AD1F0", pink: "FF6FAE", pinkD: "B83F78", lilac: "C9B3F2", red: "FF5A5A", ink: "152547", sky: "9FD8FF", wall: "D9CCF2", floor: "B98552" };

// ---------- original pixel art ----------
function pix(rows, pal, scale = 20) {
  const h = rows.length, w = rows[0].length;
  let r = "";
  rows.forEach((row, y) => [...row].forEach((ch, x) => { if (pal[ch]) r += `<rect x="${x}" y="${y}" width="1.02" height="1.02" fill="${pal[ch]}"/>`; }));
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w * scale}" height="${h * scale}" shape-rendering="crispEdges">${r}</svg>`;
}
function rng(seed) { return () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; }; }
function grass(cols, rows, seed) {
  const r = rng(seed), out = [];
  for (let y = 0; y < rows; y++) {
    let row = "";
    for (let x = 0; x < cols; x++) row += y === 0 ? (r() < 0.35 ? "g" : "G") : y === 1 ? (r() < 0.45 ? "G" : "d") : (r() < 0.18 ? "D" : r() < 0.1 ? "s" : "d");
    out.push(row);
  }
  return pix(out, { G: "#5BBF3A", g: "#7CE05A", d: "#8B5A2B", D: "#6B4220", s: "#A0703C" }, 16);
}
function wall(cols, rows, seed) {
  const r = rng(seed), out = [];
  for (let y = 0; y < rows; y++) {
    let row = "";
    for (let x = 0; x < cols; x++) row += (x % 4 === 0 || y % 4 === 0) ? "K" : (r() < 0.25 ? "a" : r() < 0.3 ? "c" : "b");
    out.push(row);
  }
  return pix(out, { K: "#3B3F66", a: "#7A7FB0", b: "#6A6E9E", c: "#8C92C4" }, 16);
}
const QMARK = [[4, 2], [5, 2], [3, 3], [6, 3], [6, 4], [5, 5], [4, 6], [4, 8]];
function stone(q) {
  const r = rng(q ? 5 : 9), out = [];
  for (let y = 0; y < 10; y++) {
    let row = "";
    for (let x = 0; x < 10; x++) row += (x === 0 || y === 0 || x === 9 || y === 9) ? "K" : (r() < 0.3 ? "a" : r() < 0.3 ? "c" : "b");
    out.push(row);
  }
  if (q) QMARK.forEach(([x, y]) => { out[y] = out[y].slice(0, x) + "Y" + out[y].slice(x + 1); });
  return pix(out, q ? { K: "#5B3B8C", a: "#9C7AD6", b: "#8A68C6", c: "#B092E6", Y: "#EDC35F" } : { K: "#3B3F66", a: "#7A7FB0", b: "#6A6E9E", c: "#8C92C4" }, 16);
}
const HEART = [".RR.RR.", "RRRRRRR", "RRRRRRR", ".RRRRR.", "..RRR..", "...R..."];
const hearts3 = pix(HEART.map((r) => r + "." + r + "." + r), { R: "#FF5A5A" }, 16);
const CUBE = [".K......K.", "KLK....KLK", "KLLKKKKLLK", "KLLLLLLLLK", "KLGGLLGGLK", "KLGWLLGWLK", "KLLLPPLLLK", "KLLLLLLLLK", "KLLLLLLLLK", "KKKKKKKKKK"];
const cube = pix(CUBE, { K: "#152547", L: "#C9B3F2", G: "#3FAE5A", W: "#F4EFFC", P: "#FF8FB8" }, 20);
const board = pix(["BBBBBBBBBBBBBBBB", "BGGGGGGGGGGGGGGB", "BGWWWWWGGGGGGGGB", "BGGGGGGGGGGGGGGB", "BGWWWWWWWWGGGGGB", "BGGGGGGGGGGGGGGB", "BGWWWWGGGGWWWGGB", "BGGGGGGGGGGGGGGB", "BBBBBBBBBBBBBBBB", "...TTTTTTTTTT..."], { B: "#8B5A2B", G: "#2E6B4F", W: "#E8F0E8", T: "#C98A4B" }, 20);
const desk = pix(["TTTTTTTTTTTTTTTT", "DDDDDDDDDDDDDDDD", "DD............DD", "DD.SSSSSSSSSS.DD", "DD.SSSSSHSSSS.DD", "DD.SSSSSSSSSS.DD", "DD............DD", "DD............DD", "DD............DD", "DD............DD"], { T: "#D99A5B", D: "#8B5A2B", S: "#A0703C", H: "#EDC35F" }, 20);
const cloud = pix(["....WWW.....", "..WWWWWWW...", ".WWWWWWWWWW.", "WWWWWWWWWWWW", ".WWWWWWWWWW."], { W: "#F4EFFC" }, 20);
const xmark = pix(["RR...RR", "RRR.RRR", ".RRRRR.", "..RRR..", ".RRRRR.", "RRR.RRR", "RR...RR"], { R: "#FF5A5A" }, 20);
const spikes = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 34" width="480" height="170">${[0, 32, 64].map((x) => `<polygon points="${x + 3},32 ${x + 16},3 ${x + 29},32" fill="#101C3A" stroke="#7CE05A" stroke-width="3" stroke-linejoin="miter"/>`).join("")}</svg>`;
const FLAG = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60" width="120" height="120"><rect width="60" height="60" fill="#012169"/><path d="M0 0L60 60M60 0L0 60" stroke="#fff" stroke-width="12"/><path d="M0 0L60 60M60 0L0 60" stroke="#C8102E" stroke-width="4.5"/><path d="M30 0V60M0 30H60" stroke="#fff" stroke-width="18"/><path d="M30 0V60M0 30H60" stroke="#C8102E" stroke-width="10"/></svg>`;
(async () => {
  const png = async (buf) => "image/png;base64," + (await sharp(buf).png().toBuffer()).toString("base64");
  const P = {};
  const svgs = { grassScene: grass(72, 4, 3), grassStrip: grass(160, 3, 17), stone: stone(false), qblock: stone(true), hearts3, cube, xmark, flag: FLAG };
  for (const [k, v] of Object.entries(svgs)) P[k] = await png(Buffer.from(v));
  for (const f of fs.readdirSync(IMG)) if (f.endsWith(".png")) P[f.replace(".png", "")] = await png(await sharp(fs.readFileSync(path.join(IMG, f))).resize(200, 200).png().toBuffer());
  P.lingo = await png(fs.readFileSync(CAT));

  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.author = "Lingo English School";
  pres.title = "This is · These are · There is · Their";
  pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
  const C = pres.SchemeColor;
  pres.defineSlideMaster({
    title: "GAME", background: { color: H.bg },
    objects: [
      { image: { x: 0, y: 5.44, w: 10, h: 0.1875, data: P.grassStrip } },
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.45, w: 7.3, h: 0.55, fontSize: 19, color: C.background1, fontFace: HEAD, valign: "middle", align: "left", margin: 0 }, text: "" } },
      { image: { x: 9.05, y: 0.22, w: 0.42, h: 0.42, data: P.flag } },
      { image: { x: 7.95, y: 0.3, w: 0.95, h: 0.27, data: P.hearts3 } },
      { text: { text: "This · These · There · Their · Lingo English School", options: { x: 0.5, y: 5.13, w: 6.0, h: 0.24, fontSize: 9, color: C.background2, margin: 0, fontFace: BODY } } },
    ],
    slideNumber: { x: 9.05, y: 5.12, w: 0.45, h: 0.26, fontSize: 9, color: C.background2, align: "right", fontFace: BODY },
  });
  pres.defineSlideMaster({ title: "COVER", background: { color: H.bg }, objects: [{ image: { x: 0, y: 5.44, w: 10, h: 0.1875, data: P.grassStrip } }] });

  const rect = (s, x, y, w, h, fill, line = fill, name = "box", extra = {}) => s.addShape(pres.shapes.RECTANGLE, Object.assign({ x, y, w, h, fill: { color: fill }, line: { color: line, width: 1.25 }, objectName: name }, extra));
  const card = (s, x, y, w, h, line = H.line, fill = H.panel, name = "card") => rect(s, x, y, w, h, fill, line, name);
  const T = (s, text, o) => s.addText(text, Object.assign({ color: H.text, margin: 0, isTextBox: true, valign: "top", fontSize: 14, fontFace: BODY }, o));
  const PX = (s, text, o) => T(s, text, Object.assign({ fontFace: HEAD }, o));
  const lab = (s, t) => T(s, t, { x: 0.5, y: 0.17, w: 7.2, h: 0.26, fontSize: 10.5, bold: true, color: H.gold, charSpacing: 2 });
  const ua = (s, t, y = 1.06) => T(s, [{ text: "UA  ", options: { bold: true, color: H.gold, fontSize: 9 } }, { text: t }], { x: 0.5, y, w: 9.0, h: 0.34, fontSize: 12, color: H.muted });
  const pic = (s, key, x, y, w, h, alt) => s.addImage({ data: P[key], x, y, w, h: h || w, altText: alt || key });
  const chip = (s, t, x, y, w, fill, color = H.ink, fs = 13, h = 0.4) => { rect(s, x, y, w, h, fill, fill, "chip"); T(s, t, { x, y, w, h, fontSize: fs, bold: true, color, align: "center", valign: "middle" }); };
  const btn = (s, text, slide, x, y, w = 2.6, fill = H.gold, shadow = H.goldD, color = H.ink) => {
    rect(s, x, y + 0.06, w, 0.46, shadow, shadow, "button shadow");
    rect(s, x, y, w, 0.46, fill, shadow, "button", { hyperlink: { slide, tooltip: text } });
    PX(s, [{ text, options: { hyperlink: { slide, tooltip: text } } }], { x, y, w, h: 0.46, fontSize: 11, color, align: "center", valign: "middle" });
  };
  const slide = (title, label, uaText, notes) => {
    const s = pres.addSlide({ masterName: "GAME" });
    s.addText(title, { placeholder: "title" });
    lab(s, label);
    if (uaText) ua(s, uaText);
    s.addNotes(notes);
    return s;
  };

  let s;
  // 2 THIS IS / THESE ARE
  s = slide("This is / These are", "WORD 1 · THIS / THESE = ЦЕ", "Показуємо пальцем і називаємо, що це. Один предмет — This is. Багато — These are.",
    "Жест: показуємо пальцем на предмет. This is a cat — один. These are cats — багато (тут знадобиться множина з епізоду Plurals). Діти показують на предмети в класі: This is a pen. These are books.");
  [["This is", "a cat.", "це (один / одна / одне)", 1, H.lime], ["These are", "cats.", "це (багато)", 3, H.cyan]].forEach(([w, rest, u, n, col], i) => {
    const x = 0.5 + i * 4.6;
    card(s, x, 1.5, 4.4, 3.0, col);
    pic(s, "point", x + 0.25, 1.85, 0.7);
    for (let c = 0; c < n; c++) pic(s, "cat", x + 1.15 + c * 0.95, 1.75, 0.9);
    T(s, [{ text: w + " ", options: { color: col } }, { text: rest }], { x: x + 0.25, y: 2.85, w: 3.9, h: 0.6, fontSize: 26, bold: true, valign: "middle" });
    T(s, u, { x: x + 0.25, y: 3.5, w: 3.9, h: 0.35, fontSize: 14, bold: true, color: H.muted });
  });
  T(s, [{ text: "this", options: { bold: true, color: H.lime } }, { text: " → is     ·     " }, { text: "these", options: { bold: true, color: H.cyan } }, { text: " → are" }], { x: 0.5, y: 4.6, w: 9.0, h: 0.4, fontSize: 18, align: "center", valign: "middle" });

  // 3 THIS IS vs THERE IS
  s = slide("This is or There is?", "WORD 2 · THERE IS = Є (ДЕСЬ)", "Питай себе: «Що це?» → This is…  «Що є і де?» → There is / There are…",
    "Головна плутанина! This is a box — показуємо й називаємо (що це?). There is a cat on the box — розповідаємо, що є і де. Підказка: якщо в реченні є місце (on the box, in my bag, in my room) — майже завжди There is / There are.");
  card(s, 0.5, 1.5, 4.4, 2.95, H.lime);
  chip(s, "Що це?", 0.75, 1.68, 1.5, H.lime);
  pic(s, "point", 0.8, 2.3, 0.65); pic(s, "box", 1.6, 2.15, 1.0);
  T(s, [{ text: "This is ", options: { color: H.lime } }, { text: "a box." }], { x: 0.75, y: 3.3, w: 4.0, h: 0.5, fontSize: 24, bold: true, valign: "middle" });
  T(s, "Це коробка.", { x: 0.75, y: 3.85, w: 4.0, h: 0.35, fontSize: 14, bold: true, color: H.muted });
  card(s, 5.1, 1.5, 4.4, 2.95, H.gold);
  chip(s, "Що є і де?", 5.35, 1.68, 1.8, H.gold);
  pic(s, "box", 7.6, 2.3, 0.95); pic(s, "cat", 7.75, 1.7, 0.7);
  T(s, [{ text: "There is ", options: { color: H.gold } }, { text: "a cat on the box." }], { x: 5.35, y: 3.3, w: 4.1, h: 0.5, fontSize: 22, bold: true, valign: "middle" });
  T(s, "На коробці є кіт.", { x: 5.35, y: 3.85, w: 4.0, h: 0.35, fontSize: 14, bold: true, color: H.muted });
  T(s, [{ text: "This is = Це …", options: { bold: true, color: H.lime } }, { text: "      ·      " }, { text: "There is / There are = Є … (десь)", options: { bold: true, color: H.gold } }], { x: 0.5, y: 4.6, w: 9.0, h: 0.4, fontSize: 16, align: "center", valign: "middle" });

  // 4 THEIR
  s = slide("Their or There?", "WORD 3 · THEIR SOUNDS LIKE THERE!", "Their і there звучать однаково, але значать різне. Their — чий? їхній (про людей).",
    "Скажіть обидва слова — звучать однаково! Трюк для запам'ятовування: tHERE — всередині слово HERE (тут), тому there — про місце. Their — про людей: чий? їхній. Діти придумують: their cat, their school, their teacher.");
  card(s, 0.5, 1.5, 4.4, 2.95, H.pink);
  pic(s, "kids", 0.8, 1.75, 1.1); pic(s, "dog", 2.1, 1.85, 0.95);
  T(s, [{ text: "This is ", options: { color: H.lime } }, { text: "their", options: { color: H.pink } }, { text: " dog." }], { x: 0.75, y: 3.0, w: 4.0, h: 0.5, fontSize: 24, bold: true, valign: "middle" });
  T(s, "Це їхній пес (Тома і Мії).", { x: 0.75, y: 3.55, w: 4.0, h: 0.35, fontSize: 14, bold: true, color: H.muted });
  T(s, [{ text: "their", options: { bold: true, color: H.pink } }, { text: " house · " }, { text: "their", options: { bold: true, color: H.pink } }, { text: " books" }], { x: 0.75, y: 3.95, w: 4.0, h: 0.35, fontSize: 14 });
  card(s, 5.1, 1.5, 4.4, 2.95, H.gold);
  PX(s, [{ text: "t" }, { text: "HERE", options: { color: H.gold } }], { x: 5.35, y: 1.75, w: 4.0, h: 0.55, fontSize: 24 });
  T(s, "У there сховалося HERE (тут) — це слово про МІСЦЕ.", { x: 5.35, y: 2.4, w: 3.9, h: 0.6, fontSize: 14, bold: true });
  PX(s, [{ text: "the" }, { text: "IR", options: { color: H.pink } }], { x: 5.35, y: 3.1, w: 4.0, h: 0.5, fontSize: 24 });
  T(s, "Their — про ЛЮДЕЙ: чий? їхній.", { x: 5.35, y: 3.7, w: 3.9, h: 0.5, fontSize: 14, bold: true });
  T(s, [{ text: "there", options: { bold: true, color: H.gold } }, { text: " = є / там     ·     " }, { text: "their", options: { bold: true, color: H.pink } }, { text: " = їхній" }], { x: 0.5, y: 4.6, w: 9.0, h: 0.4, fontSize: 18, align: "center", valign: "middle" });

  // 6 PRACTICE
  const PR = [["___ my sister Ann.", "This is / There is", "This is"], ["In my bag, ___ a pen and a book.", "this is / there is", "there is"], ["___ my new shoes.", "These are / Their", "These are"], ["Tom and Mia have a dog. ___ dog is big.", "There / Their", "Their"],
    ["___ three windows in our classroom.", "There are / This is", "There are"], ["Look! ___ my cats, Tom and Bob.", "These are / There is", "These are"], ["Max and Mia love ___ teacher.", "there / their", "their"], ["___ a computer in my room.", "There is / These are", "There is"]];
  s = slide("Choose the right word!", "PRACTICE · WORD BATTLE", "Оберіть правильне слово з дужок. Скажіть уголос або запишіть номер і слово в зошит.",
    "8 речень, у кожному лише одна правильна відповідь. Можна грати командами: команда називає відповідь — інша команда каже, правильно чи ні. Перевірка — наступний слайд.");
  PR.forEach(([q, o], i) => {
    const col = Math.floor(i / 4), row = i % 4, x = 0.5 + col * 4.6, y = 1.5 + row * 0.76;
    card(s, x, y, 4.4, 0.66, H.line);
    chip(s, String(i + 1), x + 0.1, y + 0.13, 0.4, H.gold, H.ink, 12);
    T(s, [{ text: q.replace("___", "_____"), options: { breakLine: true } }, { text: "(" + o + ")", options: { color: H.gold, fontSize: 12 } }], { x: x + 0.62, y, w: 3.7, h: 0.66, fontSize: 13.5, bold: true, valign: "middle" });
  });
  btn(s, "CHECK", 5, 6.7, 4.55, 2.8);

  // 7 ANSWERS
  s = slide("Answers", "PRACTICE · CHECK", "Перевірте відповіді. За кожну правильну — +10 XP!",
    "Обговоріть помилки за шпаргалкою: «Що це?» → This is; «Що є і де?» → There is/are; «Чий?» → their.");
  PR.forEach(([q, , a], i) => {
    const col = Math.floor(i / 4), row = i % 4, x = 0.5 + col * 4.6, y = 1.5 + row * 0.76;
    card(s, x, y, 4.4, 0.66, H.lime);
    T(s, [{ text: (i + 1) + "  " + q.replace("___", a), options: { breakLine: true } }], { x: x + 0.2, y, w: 4.1, h: 0.66, fontSize: 13.5, bold: true, valign: "middle" });
  });
  btn(s, "BACK TO START", 1, 6.7, 4.55, 2.8, H.lime, H.limeD);
  pic(s, "lingo", 0.6, 4.55, 0.42, 0.53, "Lingo the cat");

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
