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
  const svgs = { grassScene: grass(72, 4, 3), grassStrip: grass(160, 3, 17), wall: wall(36, 14, 23), stone: stone(false), qblock: stone(true), hearts3, cube, board, desk, cloud, xmark, spikes, flag: FLAG };
  for (const [k, v] of Object.entries(svgs)) P[k] = await png(Buffer.from(v));
  for (const f of fs.readdirSync(IMG)) if (f.endsWith(".png")) P[f.replace(".png", "")] = await png(fs.readFileSync(path.join(IMG, f)));
  P.lingo = await png(fs.readFileSync(CAT));

  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.author = "Lingo English School";
  pres.title = "There is / There are · Block Quest";
  pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "GAME",
    background: { color: H.bg },
    objects: [
      { image: { x: 0, y: 5.44, w: 10, h: 0.1875, data: P.grassStrip } },
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.45, w: 7.3, h: 0.55, fontSize: 19, color: C.background1, fontFace: HEAD, valign: "middle", align: "left", margin: 0 }, text: "" } },
      { image: { x: 9.05, y: 0.22, w: 0.42, h: 0.42, data: P.flag } },
      { image: { x: 7.95, y: 0.3, w: 0.95, h: 0.27, data: P.hearts3 } },
      { text: { text: "There is / There are · Round-Up 1 · Lingo English School", options: { x: 0.5, y: 5.13, w: 6.0, h: 0.24, fontSize: 9, color: C.background2, margin: 0, fontFace: BODY } } },
    ],
    slideNumber: { x: 9.05, y: 5.12, w: 0.45, h: 0.26, fontSize: 9, color: C.background2, align: "right", fontFace: BODY },
  });
  pres.defineSlideMaster({ title: "COVER", background: { color: H.bg }, objects: [{ image: { x: 0, y: 5.44, w: 10, h: 0.1875, data: P.grassStrip } }] });

  // ---------- helpers ----------
  const rect = (s, x, y, w, h, fill, line = fill, name = "box", extra = {}) => s.addShape(pres.shapes.RECTANGLE, Object.assign({ x, y, w, h, fill: { color: fill }, line: { color: line, width: 1.25 }, objectName: name }, extra));
  const card = (s, x, y, w, h, fill = H.panel, name = "card", line = H.line) => rect(s, x, y, w, h, fill, line, name);
  const T = (s, text, o) => s.addText(text, Object.assign({ color: H.text, margin: 0, isTextBox: true, valign: "top", fontSize: 14, fontFace: BODY }, o));
  const PX = (s, text, o) => T(s, text, Object.assign({ fontFace: HEAD }, o));
  const lab = (s, t) => T(s, t, { x: 0.5, y: 0.17, w: 7.2, h: 0.26, fontSize: 10.5, bold: true, color: H.gold, charSpacing: 2 });
  const ua = (s, t, y = 1.06) => T(s, [{ text: "UA  ", options: { bold: true, color: H.gold, fontSize: 9 } }, { text: t }], { x: 0.5, y, w: 9.0, h: 0.34, fontSize: 12, color: H.muted });
  const pic = (s, key, x, y, w, h, alt) => s.addImage({ data: P[key], x, y, w, h: h || w, altText: alt || key });
  const btn = (s, text, slide, x, y, w = 2.6, fill = H.gold, shadow = H.goldD, color = H.ink, h = 0.46, fs = 11) => {
    rect(s, x, y + 0.06, w, h, shadow, shadow, "button shadow");
    rect(s, x, y, w, h, fill, shadow, "button", { hyperlink: { slide, tooltip: text } });
    PX(s, [{ text, options: { hyperlink: { slide, tooltip: text } } }], { x, y, w, h, fontSize: fs, color, align: "center", valign: "middle" });
  };
  const mapBtn = (s) => btn(s, "MAP", 2, 7.3, 5.1, 0.7, H.panel2, H.line, H.text, 0.26, 7);
  const level = (title, label, uaText, sec, notes) => {
    const s = pres.addSlide({ masterName: "GAME", sectionTitle: sec });
    s.addText(title, { placeholder: "title" });
    lab(s, label);
    if (uaText) ua(s, uaText);
    if (notes) s.addNotes(notes);
    return s;
  };
  const scene = (s, x, y, w, h, items, sky = H.sky) => {
    rect(s, x, y, w, h, sky, H.line, "game view");
    s.addImage({ data: P.grassScene, x, y: y + h - 0.5, w, h: 0.5, altText: "grass" });
    items.forEach(([k, ix, iy, iw, ih]) => pic(s, k, x + ix, y + iy, iw, ih || iw, k));
  };
  const chip = (s, t, x, y, w, fill = H.panel2, color = H.text, fs = 14, h = 0.42) => { rect(s, x, y, w, h, fill, fill, "chip"); T(s, t, { x, y, w, h, fontSize: fs, bold: true, color, align: "center", valign: "middle" }); };

  // ---------- slide map ----------
  const N = { cover: 1, map: 2, warm: 3, warm2: 4, voc1: 5, voc2: 6, rev: 7, gram: 10, jump: 15, q: [16, 17, 18, 19, 20, 21, 22, 23, 24, 25], miss: 26, count: 29, read: 30, readA: 31, room: 32, roomA: 33, build: 34, boss: 35, bossA: 36, fin: 37 };
  const fbStart = 38;
  const QS = [
    ["___ a diamond in the box.", ["There is", "There are"], 0, "One diamond → There is a diamond.", "diamond"],
    ["___ three coins on the floor.", ["There is", "There are"], 1, "Three coins → There are three coins.", "coin"],
    ["___ two pigs on the farm.", ["There is", "There are"], 1, "Two pigs → There are two pigs.", "pig"],
    ["___ an apple on the desk.", ["There is", "There are"], 0, "An apple = one apple → There is an apple.", "apple"],
    ["___ three spikes on the road.", ["There is", "There are"], 1, "Three spikes → There are three spikes.", "spikes"],
    ["___ a computer in the classroom.", ["There is", "There are"], 0, "One computer → There is a computer.", "computer"],
    ["There ___ a dog in my room.", ["isn't", "aren't"], 0, "A dog = one dog → There isn't a dog.", "dog"],
    ["There ___ two windows. There are three!", ["isn't", "aren't"], 1, "Two windows → There aren't two windows.", "window"],
    ["___ two trees in the game?", ["Is there", "Are there"], 1, "Two trees → Are there two trees?", "tree"],
    ["Is there a key? — Yes, there ___.", ["is", "are", "isn't"], 0, "Is there…? → Yes, there is. / No, there isn't.", "key"],
  ];
  const HINT = ["1 thing → There is. 2, 3, 4… things → There are.", "1 thing → There is. 2, 3, 4… things → There are.", "1 thing → There is. 2, 3, 4… things → There are.", "an apple = 1 thing.", "1 thing → There is. 2, 3, 4… things → There are.", "1 thing → There is. 2, 3, 4… things → There are.", "1 thing → isn't. 2+ things → aren't.", "1 thing → isn't. 2+ things → aren't.", "1 thing → Is there…? 2+ things → Are there…?", "Is there…? → Yes, there is."];
  const allQ = QS.map((q, i) => ({ q, at: N.q[i], next: i < 9 ? N.q[i + 1] : N.miss, num: i + 1, hint: HINT[i], ok: fbStart + i * 2, no: fbStart + i * 2 + 1 }));

  // 1 COVER
  pres.addSection({ title: "Start" });
  let s = pres.addSlide({ masterName: "COVER", sectionTitle: "Start" });
  s.addNotes("Обкладинка. Скажіть дітям, що сьогодні вони — гравці у світі з блоків. За кожен рівень — XP і Lingo Coins. Відкривайте презентацію в режимі показу (Present), щоб працювали кнопки.");
  rect(s, 5.35, 0.75, 4.2, 4.05, H.sky, H.line, "game window");
  s.addImage({ data: P.grassScene, x: 5.35, y: 4.3, w: 4.2, h: 0.5, altText: "grass" });
  pic(s, "cloud", 5.6, 1.0, 1.0, 0.42); pic(s, "cloud", 8.2, 1.25, 0.8, 0.33);
  pic(s, "tree", 5.55, 3.15, 1.15); pic(s, "house", 8.2, 2.95, 1.35);
  pic(s, "lingo", 6.55, 1.55, 2.0, 2.52, "Lingo the cat");
  pic(s, "diamond", 5.7, 4.38, 0.36); pic(s, "coin", 6.15, 4.4, 0.32); pic(s, "coin", 8.9, 4.4, 0.32);
  pic(s, "flag", 0.5, 0.45, 0.5, 0.5);
  T(s, [{ text: "lingo", options: { fontFace: "Playfair Display", bold: true, fontSize: 22, breakLine: true } }, { text: "ENGLISH SCHOOL", options: { fontSize: 8, bold: true, color: H.muted, charSpacing: 3 } }], { x: 1.1, y: 0.42, w: 2.5, h: 0.6 });
  T(s, "Round-Up 1 · Unit 6 · Block Quest", { x: 0.5, y: 1.3, w: 4.7, h: 0.3, fontSize: 12, bold: true, color: H.gold });
  PX(s, [{ text: "THERE IS", options: { breakLine: true } }, { text: "THERE ARE", options: { color: H.lime } }], { x: 0.5, y: 1.75, w: 4.8, h: 1.25, fontSize: 28, lineSpacingMultiple: 1.25 });
  T(s, "Що є у твоєму світі? Вчимося розповідати: There is a house. There are three trees.", { x: 0.5, y: 3.1, w: 4.6, h: 0.65, fontSize: 13, color: H.muted });
  btn(s, "PRESS START", N.map, 0.5, 3.95, 2.8, H.lime, H.limeD);
  T(s, "Відкрийте в режимі показу (Present) — кнопки працюють лише там.", { x: 0.5, y: 4.62, w: 4.7, h: 0.3, fontSize: 10, color: H.muted });

  // 2 MAP
  s = level("World map", "CHOOSE A LEVEL", "Клікніть на рівень. Кнопка MAP унизу кожного слайда повертає сюди.", "Start", "Карта рівнів: можна йти по черзі або повертатися до потрібного рівня.");
  const LV = [["1", "Warm-up", N.warm], ["2", "Items", N.voc1], ["3", "Grammar", N.gram], ["4", "Jump game", N.jump], ["5", "Missing!", N.miss], ["6", "Read", N.read], ["7", "Speak", N.room], ["B", "Boss", N.boss]];
  const pathPts = [[0.6, 3.6], [1.75, 2.35], [2.9, 3.6], [4.05, 2.35], [5.2, 3.6], [6.35, 2.35], [7.5, 3.6], [8.45, 1.75]];
  for (let i = 0; i < pathPts.length - 1; i++) {
    const [x1, y1] = pathPts[i], [x2, y2] = pathPts[i + 1];
    s.addShape(pres.shapes.LINE, { x: Math.min(x1, x2) + 0.45, y: Math.min(y1, y2) + 0.45, w: Math.abs(x2 - x1), h: Math.abs(y2 - y1), flipV: y2 < y1, line: { color: H.line, width: 3, dashType: "dash" }, objectName: "path" });
  }
  LV.forEach(([n, t, sl], i) => {
    const [x, y] = pathPts[i], boss = n === "B";
    pic(s, boss ? "qblock" : "stone", x, y, 0.9, 0.9, "level " + n);
    PX(s, [{ text: n, options: { hyperlink: { slide: sl, tooltip: t } } }], { x, y, w: 0.9, h: 0.9, fontSize: 20, color: boss ? H.gold : H.text, align: "center", valign: "middle" });
    T(s, [{ text: t, options: { hyperlink: { slide: sl, tooltip: t } } }], { x: x - 0.25, y: y + 0.95, w: 1.4, h: 0.3, fontSize: 12, bold: true, align: "center", color: boss ? H.gold : H.text });
  });

  // 3-4 WARM-UP
  pres.addSection({ title: "Warm-up" });
  const WORLD = [["cloud", 1.2, 0.7, 1.2, 0.5], ["cloud", 6.2, 0.85, 1.0, 0.42], ["house", 0.4, 1.4, 1.6], ["tree", 2.2, 1.75, 1.25], ["tree", 3.3, 1.8, 1.2], ["tree", 7.6, 1.75, 1.25], ["pig", 4.65, 2.2, 0.8], ["sheep", 5.6, 2.2, 0.8], ["sheep", 6.5, 2.2, 0.8], ["diamond", 5.2, 3.06, 0.4], ["diamond", 5.75, 3.06, 0.4], ["diamond", 6.3, 3.06, 0.4], ["diamond", 6.85, 3.06, 0.4]];
  s = level("Look and remember!", "LEVEL 1 · WARM-UP · MEMORY", "Подивіться на світ 10 секунд і запам'ятайте все, що в ньому є!", "Warm-up", "Покажіть світ 10–15 секунд, потім натисніть «Hide the world». Діти називають усе, що запам'ятали: a house, three trees, a pig, two sheep, four diamonds.");
  scene(s, 0.5, 1.45, 9.0, 3.05, WORLD.map(([k, x, y, w, h]) => [k, x, y - 0.45, w, h]));
  btn(s, "HIDE THE WORLD", N.warm2, 6.7, 4.6, 2.8);
  mapBtn(s);
  s = level("What is in the world?", "LEVEL 1 · WARM-UP · MEMORY", "Що було у світі? Назвіть: a house, three trees… Хто згадає найбільше?", "Warm-up", "Діти по черзі називають предмети. Підказки внизу — є й «зайві» (cars, a dog). Потім можна повернутися до світу кнопкою.");
  s.addImage({ data: P.wall, x: 0.5, y: 1.45, w: 9.0, h: 2.45, altText: "hidden world" });
  [[2.2, 2.2], [4.55, 2.2], [6.9, 2.2]].forEach(([x, y]) => pic(s, "qblock", x, y, 0.9));
  ["a house?", "trees?", "a car?", "pigs?", "sheep?", "a dog?", "diamonds?"].forEach((t, i) => chip(s, t, 0.5 + i * 1.3, 4.02, 1.2, H.panel2, H.text, 13, 0.4));
  btn(s, "SHOW THE WORLD", N.warm, 0.5, 4.6, 2.8, H.panel2, H.line, H.text);
  btn(s, "NEXT LEVEL", N.voc1, 6.7, 4.6, 2.8);
  mapBtn(s);

  // 5-6 VOCAB
  pres.addSection({ title: "Items" });
  const VC = [["board", "board", "дошка"], ["desk", "desk", "парта"], ["chair", "chair", "стілець"], ["window", "window", "вікно"], ["door", "door", "двері"], ["bag", "bag", "рюкзак"], ["book", "book", "книжка"], ["pen", "pen", "ручка"], ["notebook", "notebook", "зошит"], ["teacher", "teacher", "вчитель"]];
  const VG = [["coin", "coin", "монета"], ["diamond", "diamond", "алмаз"], ["tree", "tree", "дерево"], ["house", "house", "будинок"], ["pig", "pig", "свиня"], ["sheep", "sheep", "вівця (вівці)"], ["key", "key", "ключ"], ["heart", "heart", "серце"], ["sword", "sword", "меч"], ["spikes", "spike", "шип"]];
  [[VC, "Classroom items", "LEVEL 2 · ITEMS · 1/2", "Предмети в класі. Повторюйте за вчителем і покажіть такий предмет у своєму класі чи кімнаті."], [VG, "Game items", "LEVEL 2 · ITEMS · 2/2", "Предмети з гри. Повторюйте і скажіть, які з них є у ваших улюблених іграх."]].forEach(([ws, t, l, u]) => {
    s = level(t, l, u, "Items", "Покажіть картку → діти називають слово. Гра: вчитель каже слово пошепки — діти голосно, і навпаки.");
    ws.forEach(([k, w, tr], i) => {
      const col = i % 5, row = Math.floor(i / 5), x = 0.5 + col * 1.82, y = 1.5 + row * 1.72;
      card(s, x, y, 1.7, 1.58, H.panel, "item " + w);
      const wide = k === "spikes" || k === "board" || k === "desk";
      pic(s, k, x + (wide ? 0.33 : 0.45), y + 0.12, wide ? 1.04 : 0.8, wide ? (k === "spikes" ? 0.37 : 0.65) : 0.8, w);
      T(s, w, { x, y: y + 0.97, w: 1.7, h: 0.3, fontSize: 15, bold: true, align: "center" });
      T(s, tr, { x, y: y + 1.26, w: 1.7, h: 0.25, fontSize: 10, bold: true, color: H.gold, align: "center" });
    });
    mapBtn(s);
  });

  // 7-9 PIXEL REVEAL
  const order = [3, 17, 9, 21, 0, 12, 24, 6, 15, 19, 1, 11, 23, 5, 8, 13, 20, 2, 16, 22, 4, 10, 14, 18, 7];
  [[7, "What is behind the blocks?", "Блоки зникають! Що за ними? Хто перший вгадає?"], [16, "What is it? Guess!", "Ще трохи блоків зникло. Ваша версія?"], [25, "It's a computer!", "Так! Це комп'ютер. Знайдіть його на картці слів."]].forEach(([removed, t, u], step) => {
    s = level(t, "LEVEL 2 · ITEMS · PIXEL REVEAL " + (step + 1) + "/3", u, "Items", step < 2 ? "Діти вгадують предмет. Приймайте відповіді: a computer? a TV? a book?" : "Відповідь: a computer. Можна попросити: «Is there a computer in your room?» — підготовка до граматики.");
    pic(s, "computer", 3.65, 1.5, 2.7);
    for (let i = 0; i < 25; i++) {
      if (order.indexOf(i) < removed) continue;
      pic(s, i === 12 ? "qblock" : "stone", 3.65 + (i % 5) * 0.54, 1.5 + Math.floor(i / 5) * 0.54, 0.54);
    }
    if (step < 2) btn(s, "MORE BLOCKS AWAY", 8 + step, 6.7, 4.6, 2.8);
    else { PX(s, "A COMPUTER!", { x: 0.5, y: 4.32, w: 9, h: 0.4, fontSize: 18, color: H.lime, align: "center" }); btn(s, "NEXT LEVEL", N.gram, 6.7, 4.6, 2.8); }
    mapBtn(s);
  });

  // 10-14 GRAMMAR
  pres.addSection({ title: "Grammar" });
  s = level("There is or there are?", "LEVEL 3 · GRAMMAR · POWER-UP 1", "There is — коли ОДИН предмет. There are — коли ДВА і більше.", "Grammar", "Покажіть ліву і праву картки. Діти повторюють хором. Зверніть увагу: an apple (епізод A/AN), three sheep (епізод Plurals).");
  [["1", "There is", [["pig", 1], ["apple", 1]], ["There is a pig.", "There is an apple."], H.lime], ["2, 3, 4…", "There are", [["sheep", 3], ["coin", 2]], ["There are three sheep.", "There are two coins."], H.cyan]].forEach(([n, head, picsArr, sents, col], i) => {
    const x = 0.5 + i * 4.6;
    card(s, x, 1.5, 4.4, 3.0, H.panel, "rule card", col);
    chip(s, n, x + 0.2, 1.65, 1.1, col, H.ink, 16, 0.45);
    PX(s, head, { x: x + 1.45, y: 1.65, w: 2.8, h: 0.45, fontSize: 16, color: col, valign: "middle" });
    let px = x + 0.3;
    picsArr.forEach(([k, cnt]) => { for (let c = 0; c < cnt; c++) { pic(s, k, px, 2.3, 0.7); px += 0.75; } px += 0.3; });
    T(s, sents.join("\n"), { x: x + 0.3, y: 3.2, w: 3.9, h: 1.1, fontSize: 19, bold: true, lineSpacingMultiple: 1.15 });
  });
  T(s, [{ text: "There is", options: { bold: true, color: H.lime } }, { text: " + a / an + 1 thing     ·     " }, { text: "There are", options: { bold: true, color: H.cyan } }, { text: " + 2, 3, 4… things" }], { x: 0.5, y: 4.6, w: 9.0, h: 0.4, fontSize: 15, align: "center", valign: "middle" });
  mapBtn(s);

  s = level("Short form: There's", "LEVEL 3 · GRAMMAR · POWER-UP 2", "У розмові скорочуємо: There is = There's. There are — не скорочуємо.", "Grammar", "Покажіть «формулу» скорочення. Діти читають приклади вголос, спершу повною, потім короткою формою.");
  card(s, 0.5, 1.5, 9.0, 1.1, H.panel, "formula", H.gold);
  PX(s, [{ text: "There is", options: { color: H.lime } }, { text: "  =  " }, { text: "There's", options: { color: H.gold } }], { x: 0.5, y: 1.5, w: 9.0, h: 1.1, fontSize: 24, align: "center", valign: "middle" });
  card(s, 0.5, 2.8, 9.0, 1.75, H.panel, "example");
  pic(s, "diamond", 0.8, 3.0, 0.65); pic(s, "coin", 0.8, 3.75, 0.6); pic(s, "coin", 1.45, 3.75, 0.6); pic(s, "heart", 2.15, 3.0, 0.6); pic(s, "heart", 2.15, 3.75, 0.6); pic(s, "heart", 2.8, 3.75, 0.6);
  T(s, [{ text: "There's", options: { bold: true, color: H.gold } }, { text: " a diamond.", options: { bold: true, breakLine: true } }, { text: "There are", options: { bold: true, color: H.cyan } }, { text: " two coins and three hearts.", options: { bold: true } }], { x: 3.7, y: 2.8, w: 5.6, h: 1.75, fontSize: 20, valign: "middle", lineSpacingMultiple: 1.3 });
  mapBtn(s);

  s = level("Not here: isn't / aren't", "LEVEL 3 · GRAMMAR · POWER-UP 3", "Заперечення: There isn't (= is not) — один предмет. There aren't (= are not) — два і більше.", "Grammar", "Ліва картка: зомбі немає — ура! Права: тут не три свині, а дві. Діти виправляють за зразком.");
  card(s, 0.5, 1.5, 4.4, 3.05, H.panel, "isn't card", H.pink);
  PX(s, "There isn't", { x: 0.7, y: 1.65, w: 4, h: 0.4, fontSize: 15, color: H.pink });
  T(s, "= There is not", { x: 0.7, y: 2.08, w: 4, h: 0.3, fontSize: 12, color: H.muted });
  pic(s, "zombie", 1.85, 2.4, 1.0); pic(s, "xmark", 2.6, 2.95, 0.45);
  T(s, "There isn't a zombie. Phew!", { x: 0.7, y: 3.55, w: 4.0, h: 0.8, fontSize: 19, bold: true, valign: "middle" });
  card(s, 5.1, 1.5, 4.4, 3.05, H.panel, "aren't card", H.pink);
  PX(s, "There aren't", { x: 5.3, y: 1.65, w: 4, h: 0.4, fontSize: 15, color: H.pink });
  T(s, "= There are not", { x: 5.3, y: 2.08, w: 4, h: 0.3, fontSize: 12, color: H.muted });
  pic(s, "pig", 6.35, 2.45, 0.85); pic(s, "pig", 7.3, 2.45, 0.85);
  T(s, [{ text: "There aren't three pigs.", options: { breakLine: true } }, { text: "There are two pigs!", options: { color: H.lime } }], { x: 5.3, y: 3.45, w: 4.0, h: 1.0, fontSize: 18, bold: true, valign: "middle" });
  mapBtn(s);

  s = level("Questions: Is there...?", "LEVEL 3 · GRAMMAR · POWER-UP 4", "Питання: Is there…? (один) · Are there…? (два і більше). Коротка відповідь — без скорочення: Yes, there is.", "Grammar", "Програйте діалоги в парах: один питає, інший відповідає. Важливо: Yes, there is. (не Yes, there's).");
  [["Is there a key?", "key", 1, ["Yes, there is.", "No, there isn't."]], ["Are there two cats?", "cat", 2, ["Yes, there are.", "No, there aren't."]]].forEach(([q, k, cnt, ans], i) => {
    const x = 0.5 + i * 4.6;
    card(s, x, 1.5, 4.4, 3.05, H.panel, "question card", H.cyan);
    for (let c = 0; c < cnt; c++) pic(s, k, x + 0.3 + c * 0.85, 1.7, 0.8);
    T(s, q, { x: x + 0.3, y: 2.6, w: 3.9, h: 0.5, fontSize: 21, bold: true, color: H.cyan });
    chip(s, ans[0], x + 0.3, 3.25, 1.85, H.lime, H.ink, 14, 0.5);
    chip(s, ans[1], x + 2.3, 3.25, 1.85, H.pink, H.ink, 14, 0.5);
  });
  T(s, "Yes, there is.  ✓     Yes, there's.  ✗", { x: 0.5, y: 4.62, w: 6.6, h: 0.35, fontSize: 14, bold: true, color: H.gold, valign: "middle" });
  mapBtn(s);

  s = level("Power-up card", "LEVEL 3 · GRAMMAR · ALL IN ONE", "Уся граматика на одній картці. Сфотографуйте або перемалюйте в зошит.", "Grammar", "Підсумкова таблиця. Діти читають рядки вголос; можна закрити одну колонку і попросити відтворити.");
  const hdr = (t, c) => ({ text: t, options: { bold: true, color: H.ink, fill: { color: c }, fontFace: HEAD, fontSize: 10, align: "center", valign: "middle" } });
  const cell = (t, c = H.text) => ({ text: t, options: { color: c, fontSize: 14, bold: true, valign: "middle" } });
  s.addTable([
    [hdr("", H.gold), hdr("1 THING", H.lime), hdr("2, 3, 4... THINGS", H.cyan)],
    [cell("+", H.lime), cell("There is (There's) a pig."), cell("There are two pigs.")],
    [cell("−", H.pink), cell("There isn't a pig."), cell("There aren't two pigs.")],
    [cell("?", H.cyan), cell("Is there a pig?"), cell("Are there two pigs?")],
    [cell("✓ ✗", H.gold), cell("Yes, there is. / No, there isn't."), cell("Yes, there are. / No, there aren't.")],
  ], { x: 0.5, y: 1.5, w: 9.0, colW: [0.9, 4.05, 4.05], rowH: 0.6, fill: { color: H.panel }, border: { type: "solid", color: H.line, pt: 1 }, fontFace: BODY, margin: 0.08 });
  btn(s, "TO THE JUMP GAME", N.jump, 6.4, 4.62, 3.1);
  mapBtn(s);

  // 15 JUMP INTRO
  pres.addSection({ title: "Jump game" });
  s = level("Jump game", "LEVEL 4 · PRACTICE", "10 стрибків! Натисніть правильну відповідь. Правильно — JUMP і +10 XP. Помилка — CRASH, спробуйте ще.", "Jump game", "Гра на весь клас або по командах: команди по черзі обирають відповідь. Рахуйте XP на дошці.");
  card(s, 0.5, 1.5, 9.0, 2.6, H.panel, "track");
  for (let i = 0; i < 11; i++) pic(s, "stone", 0.8 + i * 0.75, 3.25, 0.6);
  pic(s, "cube", 0.85, 2.55, 0.62, 0.62, "player cube");
  [[2.3], [4.55], [6.8]].forEach(([x]) => pic(s, "spikes", x, 2.86, 0.85, 0.3));
  pic(s, "trophy", 8.45, 2.45, 0.75);
  PX(s, "JUMP = +10 XP", { x: 0.8, y: 1.7, w: 4.5, h: 0.4, fontSize: 14, color: H.lime });
  PX(s, "CRASH = TRY AGAIN", { x: 5.0, y: 1.7, w: 4.3, h: 0.4, fontSize: 14, color: H.pink, align: "right" });
  btn(s, "START", N.q[0], 3.6, 4.4, 2.8, H.lime, H.limeD);
  mapBtn(s);

  allQ.forEach((o) => {
    const [q, opts, right, , picKey] = o.q;
    const sl = level("Jump " + o.num + " of 10", "LEVEL 4 · JUMP GAME", null, "Jump game", "Відповідь: " + opts[right] + ". " + o.q[3]);
    for (let i = 0; i < 10; i++) pic(sl, i < o.num - 1 ? "stone" : "qblock", 4.4 + i * 0.42, 1.12, 0.34);
    pic(sl, "cube", 4.4 + (o.num - 1) * 0.42, 0.76, 0.34);
    card(sl, 0.5, 1.6, 9.0, 1.15, H.panel, "question", H.gold);
    T(sl, q.replace("___", "______"), { x: 0.8, y: 1.6, w: 7.2, h: 1.15, fontSize: 22, bold: true, valign: "middle" });
    if (picKey === "spikes") pic(sl, "spikes", 8.1, 1.95, 1.2, 0.42); else pic(sl, picKey, 8.25, 1.7, 0.95);
    const ow = opts.length === 2 ? 4.4 : 2.9;
    opts.forEach((op, oi) => {
      const x = 0.5 + oi * (ow + 0.15);
      rect(sl, x, 3.06, ow, 0.85, H.panel2, H.panel2, "option shadow");
      rect(sl, x, 3.0, ow, 0.85, oi === 0 ? H.panel : H.panel, H.lilac, "option " + oi, { hyperlink: { slide: oi === right ? o.ok : o.no, tooltip: "Click" } });
      PX(sl, [{ text: op, options: { hyperlink: { slide: oi === right ? o.ok : o.no, tooltip: "Click" } } }], { x, y: 3.0, w: ow, h: 0.85, fontSize: 16, align: "center", valign: "middle" });
    });
    T(sl, "Click an answer.", { x: 0.5, y: 4.1, w: 6, h: 0.3, fontSize: 11, italic: true, color: H.muted });
    mapBtn(sl);
  });

  // 26-28 WHAT'S MISSING
  pres.addSection({ title: "Missing!" });
  const MI = ["book", "pen", "pencil", "notebook", "ruler", "bag", "computer", "clock"];
  const MW = ["a book", "a pen", "a pencil", "a notebook", "a ruler", "a bag", "a computer", "a clock"];
  const missGrid = (sl, missing, show) => MI.forEach((k, i) => {
    const col = i % 4, row = Math.floor(i / 4), x = 0.5 + col * 2.3, y = 1.5 + row * 1.45;
    const gone = missing && k === "ruler";
    card(sl, x, y, 2.15, 1.3, gone ? H.panel2 : H.panel, "slot " + k, gone && show ? H.gold : H.line);
    if (!gone) { pic(sl, k, x + 0.2, y + 0.2, 0.9); T(sl, MW[i], { x: x + 1.15, y, w: 0.95, h: 1.3, fontSize: 13, bold: true, valign: "middle" }); }
    else if (show) { pic(sl, k, x + 0.2, y + 0.2, 0.9); T(sl, MW[i], { x: x + 1.15, y, w: 0.95, h: 1.3, fontSize: 13, bold: true, valign: "middle", color: H.gold }); }
    else PX(sl, "?", { x, y, w: 2.15, h: 1.3, fontSize: 30, color: H.gold, align: "center", valign: "middle" });
  });
  s = level("What's missing? Look!", "LEVEL 5 · MISSING ITEM 1/3", "Запам'ятайте всі 8 предметів. Потім один зникне!", "Missing!", "Дайте 10–15 секунд. Можна попросити описати: There is a book. There is a pen…");
  missGrid(s, false, false);
  btn(s, "ONE ITEM GOES…", N.miss + 1, 6.7, 4.6, 2.8);
  mapBtn(s);
  s = level("What's missing?", "LEVEL 5 · MISSING ITEM 2/3", "Чого не вистачає? Скажіть: There isn't a …!", "Missing!", "Чекаємо відповідь повним реченням: There isn't a ruler!");
  missGrid(s, true, false);
  card(s, 0.5, 4.48, 5.9, 0.5, H.panel2, "say");
  T(s, [{ text: "Say:  ", options: { bold: true, color: H.gold } }, { text: "There isn't a ________!", options: { bold: true } }], { x: 0.7, y: 4.48, w: 5.6, h: 0.5, fontSize: 16, valign: "middle" });
  btn(s, "CHECK", N.miss + 2, 6.7, 4.5, 2.8);
  mapBtn(s);
  s = level("There isn't a ruler!", "LEVEL 5 · MISSING ITEM 3/3", "Правильно! Лінійки немає. Тепер ваша черга: загадайте предмет для сусіда.", "Missing!", "Варіант гри онлайн: учень ховає предмет зі свого столу, інші питають: Is there a pen? Is there a ruler?");
  missGrid(s, true, true);
  PX(s, "THERE ISN'T A RULER!", { x: 0.5, y: 4.5, w: 6.0, h: 0.5, fontSize: 14, color: H.gold, valign: "middle" });
  btn(s, "NEXT", N.count, 6.7, 4.5, 2.8);
  mapBtn(s);

  // 29 COUNT & SAY
  s = level("Count and say", "LEVEL 5 · COUNT", "Порахуйте предмети у грі і скажіть: There are five coins. There is a trophy.", "Missing!", "Відповіді: There are five coins. There are three hearts. There is a key. There are two stars. There are three spikes. There is a trophy. Можна командами: хто швидше.");
  const CS = [["coin", 0.3, 1.0, 0.45], ["coin", 0.85, 0.75, 0.45], ["coin", 1.4, 1.0, 0.45], ["coin", 4.9, 0.55, 0.45], ["coin", 5.45, 0.55, 0.45], ["heart", 2.2, 0.4, 0.5], ["heart", 2.8, 0.4, 0.5], ["heart", 3.4, 0.4, 0.5], ["key", 7.1, 1.25, 0.6], ["star", 4.2, 1.3, 0.5], ["star", 8.2, 0.4, 0.5], ["cube", 0.4, 1.8, 0.55], ["trophy", 8.15, 1.6, 0.75]];
  scene(s, 0.5, 1.45, 9.0, 2.85, CS, "8FB8F0");
  pic(s, "spikes", 3.0, 3.3, 1.4, 0.5);
  ["There is a …", "There are two …", "There are three …", "There are five …"].forEach((t, i) => chip(s, t, 0.5 + i * 2.3, 4.48, 2.15, H.panel2, H.text, 13, 0.45));
  mapBtn(s);

  // 30-31 READ
  pres.addSection({ title: "Read" });
  const STORY = "Hi! I'm Max. This is my world in my favourite game. There is a big house. There are three trees. There is a pig and there are two sheep. There isn't a zombie — hooray! There are four diamonds under the grass. I love my world!";
  const TFQ = [["There is a big house.", "T"], ["There are two trees.", "F — three trees"], ["There is a pig.", "T"], ["There are three sheep.", "F — two sheep"], ["There is a zombie.", "F — there isn't"], ["There are four diamonds.", "T"]];
  s = level("Max's world", "LEVEL 6 · READ", "Прочитайте текст. Хто ще не читає — слухайте вчителя й показуйте предмети на картинці. Потім True чи False?", "Read", "Текст описує той самий світ, що на розминці. Для нечитаючих: вчитель читає речення — діти показують на картинці. Далі True/False усно.");
  card(s, 0.5, 1.5, 4.6, 3.45, H.panel, "story");
  T(s, STORY, { x: 0.7, y: 1.58, w: 4.25, h: 3.3, fontSize: 14, valign: "top", lineSpacingMultiple: 1.12 });
  scene(s, 5.3, 1.5, 4.2, 1.55, [["house", 0.15, 0.25, 0.8], ["tree", 1.0, 0.45, 0.6], ["tree", 1.55, 0.45, 0.6], ["tree", 3.55, 0.45, 0.6], ["pig", 2.15, 0.6, 0.42], ["sheep", 2.6, 0.6, 0.42], ["sheep", 3.05, 0.6, 0.42], ["diamond", 2.2, 1.12, 0.22], ["diamond", 2.5, 1.12, 0.22], ["diamond", 2.8, 1.12, 0.22], ["diamond", 3.1, 1.12, 0.22]]);
  TFQ.forEach(([t], i) => {
    const y = 3.15 + i * 0.3;
    T(s, (i + 1) + ". " + t, { x: 5.35, y, w: 3.2, h: 0.28, fontSize: 12.5, bold: true, valign: "middle" });
    chip(s, "T / F", 8.65, y + 0.02, 0.85, H.panel2, H.gold, 10, 0.25);
  });
  btn(s, "CHECK", N.readA, 8.05, 5.06, 0.92, H.gold, H.goldD, H.ink, 0.3, 8);
  mapBtn(s);
  s = level("Max's world: answers", "LEVEL 6 · READ · ANSWERS", "Порівняйте свої відповіді. Неправильні речення виправляємо!", "Read", "Попросіть виправити хибні речення повністю: There are three trees. There are two sheep. There isn't a zombie.");
  TFQ.forEach(([t, a], k) => {
    const col = k % 2, row = Math.floor(k / 2), x = 0.5 + col * 4.6, y = 1.5 + row * 1.05;
    const ok = a === "T";
    card(s, x, y, 4.4, 0.9, H.panel, "answer " + (k + 1), ok ? H.lime : H.pink);
    T(s, [{ text: ok ? "TRUE" : "FALSE" + a.slice(1), options: { bold: true, color: ok ? H.lime : H.pink, fontSize: 15, breakLine: true } }, { text: (k + 1) + ". " + t, options: { fontSize: 12.5, color: H.muted } }], { x: x + 0.2, y, w: 4.0, h: 0.9, valign: "middle" });
  });
  btn(s, "NEXT LEVEL", N.room, 6.7, 4.6, 2.8);
  mapBtn(s);

  // 32-34 SPEAK
  pres.addSection({ title: "Speak" });
  const BANK = [["bed", "a bed"], ["computer", "a computer"], ["cat", "cats"], ["books", "books"], ["gamepad", "a gamepad"], ["ball", "a ball"], ["dog", "a dog"], ["tv", "a TV"], ["guitar", "a guitar"], ["plant", "a plant"]];
  s = level("Lingo's secret room", "LEVEL 7 · SPEAK · GUESS", "Що є в кімнаті Лінго? Питайте: Is there a …? Are there two …? Вчитель відповідає: Yes, there is / No, there isn't.", "Speak", "У кімнаті: a bed, a computer, two cats, three books, a gamepad, a ball. Немає: a dog, a TV, a guitar, a plant. Відповідайте повними короткими відповідями. За кожне правильне питання — XP.");
  s.addImage({ data: P.wall, x: 0.5, y: 1.5, w: 5.0, h: 2.75, altText: "secret room" });
  pic(s, "qblock", 2.5, 2.4, 1.0);
  pic(s, "lingo", 0.6, 3.05, 0.95, 1.2, "Lingo");
  BANK.forEach(([k, w], i) => {
    const col = i % 2, row = Math.floor(i / 2), x = 5.7 + col * 1.92, y = 1.5 + row * 0.56;
    card(s, x, y, 1.8, 0.48, H.panel, "bank " + w);
    pic(s, k, x + 0.06, y + 0.05, 0.38);
    T(s, w, { x: x + 0.5, y, w: 1.25, h: 0.48, fontSize: 12.5, bold: true, valign: "middle" });
  });
  card(s, 0.5, 4.38, 6.0, 0.6, H.panel2, "ask");
  T(s, [{ text: "Ask:  ", options: { bold: true, color: H.gold } }, { text: "Is there a …?   ·   Are there two …?", options: { bold: true } }], { x: 0.7, y: 4.38, w: 5.7, h: 0.6, fontSize: 15, valign: "middle" });
  btn(s, "OPEN THE ROOM", N.roomA, 6.7, 4.45, 2.8);
  mapBtn(s);

  s = level("Lingo's room", "LEVEL 7 · SPEAK · ANSWER", "Ось кімната! Опишіть її: There is a bed. There are two cats… Чого немає?", "Speak", "Діти описують кімнату повними реченнями, потім кажуть, чого немає: There isn't a dog. There isn't a TV.");
  rect(s, 0.5, 1.5, 5.6, 2.2, H.wall, H.line, "room wall");
  rect(s, 0.5, 3.7, 5.6, 0.75, H.floor, H.line, "room floor");
  pic(s, "bed", 0.6, 2.55, 1.6); pic(s, "desk", 3.6, 2.75, 1.5, 0.95); pic(s, "computer", 3.97, 2.05, 0.75);
  pic(s, "gamepad", 1.0, 2.75, 0.45); pic(s, "cat", 2.3, 3.5, 0.6); pic(s, "cat", 2.9, 3.55, 0.55);
  pic(s, "ball", 3.65, 3.85, 0.45); pic(s, "book", 4.3, 3.9, 0.42); pic(s, "book", 4.72, 3.9, 0.42); pic(s, "book", 5.14, 3.9, 0.42); pic(s, "lingo", 5.3, 2.85, 0.7, 0.88, "Lingo");
  card(s, 6.3, 1.5, 3.2, 2.95, H.panel, "sentences");
  T(s, [
    { text: "There is a bed.", options: { breakLine: true } }, { text: "There is a computer.", options: { breakLine: true } }, { text: "There are two cats.", options: { breakLine: true } },
    { text: "There are three books.", options: { breakLine: true } }, { text: "There is a gamepad.", options: { breakLine: true } }, { text: "There isn't a dog!", options: { color: H.pink } },
  ], { x: 6.5, y: 1.6, w: 2.9, h: 2.75, fontSize: 14, bold: true, valign: "middle", lineSpacingMultiple: 1.2 });
  btn(s, "NEXT", N.build, 6.7, 4.6, 2.8);
  mapBtn(s);

  s = level("Build your world", "LEVEL 7 · SPEAK · CREATE", "Намалюйте свій ігровий світ (або кімнату) і розкажіть про нього: 3 речення з There is / There are і 1 — з isn't.", "Speak", "Онлайн: діти малюють у зошиті 3 хвилини, потім показують у камеру і розповідають. Офлайн: у парах. Хвалимо за кожне речення.");
  card(s, 0.5, 1.5, 4.6, 3.45, H.panel, "frames");
  T(s, [
    { text: "In my world…", options: { bold: true, color: H.gold, breakLine: true } },
    { text: "There is a ________.", options: { breakLine: true } }, { text: "There are ________.", options: { breakLine: true } }, { text: "There are ________.", options: { breakLine: true } }, { text: "There isn't a ________!", options: { color: H.pink } },
  ], { x: 0.75, y: 1.65, w: 4.2, h: 3.2, fontSize: 19, bold: true, valign: "middle", lineSpacingMultiple: 1.35 });
  card(s, 5.3, 1.5, 4.2, 3.45, H.panel2, "example", H.gold);
  T(s, "EXAMPLE", { x: 5.5, y: 1.6, w: 3.5, h: 0.3, fontSize: 11, bold: true, color: H.gold });
  pic(s, "castle", 5.55, 1.95, 0.9); pic(s, "tree", 6.55, 2.05, 0.75); pic(s, "tree", 7.25, 2.05, 0.75); pic(s, "cat", 8.05, 2.25, 0.55); pic(s, "cat", 8.6, 2.25, 0.55);
  T(s, "In my world, there is a castle. There are two trees. There are two cats. There isn't a zombie!", { x: 5.5, y: 3.0, w: 3.85, h: 1.8, fontSize: 15, bold: true, valign: "middle" });
  mapBtn(s);

  // 35-36 BOSS
  pres.addSection({ title: "Boss level" });
  const BOSS = [["___ a ruler in my bag.", "There is"], ["___ two windows in my room.", "There are"], ["___ an egg in the box.", "There is"], ["___ five books on the desk.", "There are"], ["There ___ a dog in the classroom.", "isn't"], ["There ___ two teachers. There is one!", "aren't"], ["___ there a computer? — Yes, there ___.", "Is · is"], ["___ there three sheep? — No, there ___.", "Are · aren't"]];
  s = level("Boss level: mini-test", "BOSS LEVEL · 5–7 MINUTES", null, "Boss level", "Міні-тест 5–7 хв. Варіанти для заповнення: There is / There are / isn't / aren't / Is / Are / is / are. Перевірка — наступний слайд. 8/8 — 2 Lingo Coins, 6–7 — 1 Lingo Coin (за вашими правилами).");
  T(s, [{ text: "UA  ", options: { bold: true, color: H.gold, fontSize: 9 } }, { text: "Міні-тест у зошит: запишіть номер і пропущені слова. Кожна правильна відповідь б'є боса!" }], { x: 0.5, y: 1.06, w: 7.9, h: 0.34, fontSize: 12, color: H.muted });
  pic(s, "zombie", 8.6, 0.85, 0.6); pic(s, "crown", 8.7, 0.6, 0.4);
  BOSS.forEach(([q], i) => {
    const col = Math.floor(i / 4), row = i % 4, x = 0.5 + col * 4.6, y = 1.5 + row * 0.72;
    card(s, x, y, 4.4, 0.62, H.panel, "boss " + (i + 1));
    chip(s, String(i + 1), x + 0.1, y + 0.11, 0.4, H.gold, H.ink, 12, 0.4);
    T(s, q.replace(/___/g, "_____"), { x: x + 0.62, y, w: 3.7, h: 0.62, fontSize: 13.5, bold: true, valign: "middle" });
  });
  T(s, [{ text: "Words:  ", options: { bold: true, color: H.gold } }, { text: "There is · There are · isn't · aren't · Is · Are · is · are" }], { x: 0.5, y: 4.45, w: 6.0, h: 0.45, fontSize: 13, valign: "middle" });
  btn(s, "CHECK", N.bossA, 6.7, 4.45, 2.8);
  mapBtn(s);
  s = level("Boss level: answers", "BOSS LEVEL · ANSWERS", "Перевірте й порахуйте правильні відповіді.", "Boss level", "Збираємо бали. Нагадайте правило для помилок: 1 thing → There is / isn't / Is there; 2+ things → There are / aren't / Are there.");
  BOSS.forEach(([q, a], i) => {
    const col = Math.floor(i / 4), row = i % 4, x = 0.5 + col * 4.6, y = 1.5 + row * 0.72;
    card(s, x, y, 4.4, 0.62, H.panel, "boss answer " + (i + 1), H.lime);
    T(s, [{ text: (i + 1) + "  " + a, options: { bold: true, color: H.lime, fontSize: 14, breakLine: true } }, { text: q, options: { fontSize: 10.5, color: H.muted } }], { x: x + 0.2, y, w: 4.1, h: 0.62, valign: "middle" });
  });
  btn(s, "FINISH", N.fin, 6.7, 4.45, 2.8, H.lime, H.limeD);
  mapBtn(s);

  // 37 FINALE
  pres.addSection({ title: "Finish" });
  s = pres.addSlide({ masterName: "COVER", sectionTitle: "Finish" });
  s.addNotes("Фінал: підрахуйте XP команд і роздайте Lingo Coins. Домашнє завдання — за підручником Round-Up 1 (на ваш вибір).");
  pic(s, "lingo", 0.7, 1.0, 2.6, 3.27, "Lingo the cat");
  pic(s, "trophy", 3.75, 0.55, 1.0);
  PX(s, [{ text: "LEVEL", options: { breakLine: true } }, { text: "COMPLETE!", options: { color: H.lime } }], { x: 3.6, y: 1.75, w: 6.0, h: 1.4, fontSize: 30, lineSpacingMultiple: 1.25 });
  T(s, [{ text: "Now you can say what there is in your world!", options: { bold: true, breakLine: true } }, { text: "There is a house. There are three trees. There isn't a zombie!", options: { color: H.muted, fontSize: 14 } }], { x: 3.6, y: 3.25, w: 6.0, h: 0.8, fontSize: 17 });
  chip(s, "Collect your Lingo Coins!", 3.6, 4.25, 3.6, H.gold, H.ink, 15, 0.5);
  T(s, "Pictures: Twemoji (CC BY 4.0) · pixel art: Lingo English School", { x: 3.6, y: 4.95, w: 6.0, h: 0.25, fontSize: 9, color: H.muted });

  // 38.. FEEDBACK
  pres.addSection({ title: "Jump answers" });
  allQ.forEach((o) => {
    let f = level("JUMP! +10 XP", "JUMP " + o.num + " OF 10 · CORRECT", null, "Jump answers");
    card(f, 0.5, 1.4, 9.0, 2.65, H.panel, "correct", H.lime);
    pic(f, "cube", 1.0, 1.75, 1.0, 1.0, "jumping cube");
    pic(f, "stone", 0.9, 3.0, 0.6); pic(f, "stone", 1.5, 3.0, 0.6);
    T(f, [{ text: "Great jump!", options: { bold: true, fontSize: 24, color: H.lime, breakLine: true } }, { text: o.q[3], options: { fontSize: 18, bold: true } }], { x: 2.5, y: 1.5, w: 6.8, h: 2.45, valign: "middle", paraSpaceAfter: 6 });
    btn(f, o.next === N.miss ? "NEXT LEVEL" : "NEXT JUMP", o.next, 3.4, 4.35, 3.2, H.lime, H.limeD);
    f = level("CRASH! Try again", "JUMP " + o.num + " OF 10 · OOPS", null, "Jump answers");
    card(f, 0.5, 1.4, 9.0, 2.65, H.panel, "wrong", H.pink);
    pic(f, "spikes", 0.85, 2.55, 1.4, 0.5); pic(f, "cube", 1.15, 1.85, 0.75, 0.75, "crashed cube");
    T(f, [{ text: "Oops! Not quite.", options: { bold: true, fontSize: 24, color: H.pink, breakLine: true } }, { text: "Hint: " + o.hint, options: { fontSize: 17, bold: true } }], { x: 2.5, y: 1.5, w: 6.8, h: 2.45, valign: "middle", paraSpaceAfter: 6 });
    btn(f, "TRY AGAIN", o.at, 3.4, 4.35, 3.2, H.pink, H.pinkD, H.ink);
  });

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
