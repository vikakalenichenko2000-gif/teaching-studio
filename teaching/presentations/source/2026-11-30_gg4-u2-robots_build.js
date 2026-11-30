const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const sharp = require("sharp");
const { applyTheme } = require(process.env.SKILL + "/scripts/apply_theme.js");

const OUT = process.argv[2];
const IMGDIR = process.env.IMGDIR;
const THEME = {
  name: "Lingo Robots at Work",
  headFontFace: "Black Ops One",
  bodyFontFace: "Manrope",
  colors: { dk1: "141B0E", lt1: "F2F0E3", dk2: "26321B", lt2: "B6BC9C", accent1: "FFD23F", accent2: "A8E06B", accent3: "7FB6FF", accent4: "FF6B5A", accent5: "33432A", accent6: "4E6136", hlink: "FFD23F", folHlink: "A8E06B" },
};
const H = { bg: "141B0E", bg2: "1E2716", panel: "26321B", panel2: "33432A", line: "4E6136", text: "F2F0E3", muted: "B6BC9C", gold: "FFD23F", green: "A8E06B", blue: "7FB6FF", red: "FF6B5A", ink: "141B0E" };

// ---------- SVG drawings (from the original lesson) ----------
const st = 'stroke="#10160B" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"';
const SVG = {
  recon: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140" width="400" height="280"><path d="M96 10 L104 10 L108 58 L192 70 L192 80 L108 82 L106 110 L126 118 L126 126 L100 124 L74 126 L74 118 L94 110 L92 82 L8 80 L8 70 L92 58 Z" fill="#B9C78E" ${st}/><path d="M100 14 L100 120" stroke="#7E8C5A" stroke-width="3"/><circle cx="100" cy="44" r="9" fill="#10160B"/><circle cx="100" cy="44" r="4" fill="#7FD4FF"/><path d="M84 130 L116 130" stroke="#10160B" stroke-width="4"/></svg>`,
  fpv: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140" width="400" height="280"><g stroke="#10160B" stroke-width="11" stroke-linecap="round"><line x1="50" y1="26" x2="150" y2="114"/><line x1="150" y1="26" x2="50" y2="114"/></g>${[[50, 26], [150, 26], [50, 114], [150, 114]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="25" fill="#C9D2A6" fill-opacity=".6" ${st}/><circle cx="${x}" cy="${y}" r="6" fill="#10160B"/>`).join("")}<rect x="78" y="50" width="44" height="40" rx="9" fill="#5C6B3C" ${st}/><circle cx="100" cy="60" r="7" fill="#7FD4FF" ${st}/><rect x="90" y="80" width="20" height="6" rx="3" fill="#FFD23F"/></svg>`,
  sea: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140" width="400" height="280"><path d="M10 80 L168 80 L192 66 L188 94 L42 104 Z" fill="#7B8C92" ${st}/><rect x="74" y="62" width="58" height="20" rx="6" fill="#4C5C62" ${st}/><line x1="100" y1="62" x2="100" y2="34" stroke="#10160B" stroke-width="3"/><circle cx="100" cy="32" r="6" fill="#FFD23F" ${st}/><path d="M0 114 q12 -9 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0" fill="none" stroke="#4FA3E0" stroke-width="6" stroke-linecap="round"/><path d="M20 128 q12 -9 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0" fill="none" stroke="#2C6EA8" stroke-width="5" stroke-linecap="round"/></svg>`,
  ugv: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140" width="400" height="280"><rect x="26" y="88" width="148" height="32" rx="16" fill="#2C3A20" ${st}/>${[46, 80, 120, 154].map((x) => `<circle cx="${x}" cy="104" r="10" fill="#8A9670" ${st}/>`).join("")}<rect x="36" y="60" width="128" height="30" rx="7" fill="#7E8C5A" ${st}/><rect x="66" y="26" width="62" height="36" rx="5" fill="#F4F1E6" ${st}/><path d="M92 31h10v10h10v10h-10v8h-10v-8h-10v-10h10z" fill="#E53935"/><line x1="152" y1="60" x2="152" y2="22" stroke="#10160B" stroke-width="3"/><circle cx="152" cy="20" r="5" fill="#FFD23F" ${st}/></svg>`,
  demine: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140" width="400" height="280"><rect x="14" y="88" width="120" height="30" rx="15" fill="#2C3A20" ${st}/>${[32, 62, 94, 118].map((x) => `<circle cx="${x}" cy="103" r="9" fill="#8A9670" ${st}/>`).join("")}<rect x="22" y="56" width="104" height="34" rx="7" fill="#C9A85C" ${st}/><path d="M124 66 L160 58 L184 98" fill="none" stroke="#10160B" stroke-width="7" stroke-linecap="round"/><ellipse cx="184" cy="106" rx="16" ry="6" fill="#FFD23F" ${st}/><path d="M160 126 q12 -16 24 0 z" fill="#5E4A2E" ${st}/><path d="M64 34 L78 60 L50 60 Z" fill="#FFD23F" ${st}/><rect x="62" y="42" width="4" height="10" fill="#10160B"/><circle cx="64" cy="56" r="2" fill="#10160B"/></svg>`,
  intercept: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140" width="400" height="280"><path d="M22 44 L70 44 M10 70 L62 70 M22 96 L70 96" stroke="#7FB6FF" stroke-width="6" stroke-linecap="round"/><path d="M80 70 L150 46 L190 70 L150 94 Z" fill="#B9C78E" ${st}/><path d="M118 58 L106 30 L126 30 L136 52 Z M118 82 L106 110 L126 110 L136 88 Z" fill="#8A9670" ${st}/><circle cx="174" cy="70" r="6" fill="#7FD4FF" ${st}/></svg>`,
  rescue: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 140" width="400" height="280"><defs><linearGradient id="th" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF9A3D" stop-opacity=".75"/><stop offset="1" stop-color="#7B3FBF" stop-opacity=".35"/></linearGradient></defs><path d="M88 46 L56 128 L144 128 L112 46 Z" fill="url(#th)"/><rect x="62" y="20" width="76" height="22" rx="8" fill="#B9C78E" ${st}/><line x1="40" y1="16" x2="70" y2="16" stroke="#10160B" stroke-width="5" stroke-linecap="round"/><line x1="130" y1="16" x2="160" y2="16" stroke="#10160B" stroke-width="5" stroke-linecap="round"/><circle cx="100" cy="44" r="7" fill="#10160B"/><circle cx="100" cy="98" r="9" fill="#FFE15A"/><path d="M88 128 q12 -26 24 0 z" fill="#FFE15A"/></svg>`,
};
const FLAG = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60" width="120" height="120"><rect width="60" height="60" fill="#012169"/><path d="M0 0L60 60M60 0L0 60" stroke="#fff" stroke-width="12"/><path d="M0 0L60 60M60 0L0 60" stroke="#C8102E" stroke-width="4.5"/><path d="M30 0V60M0 30H60" stroke="#fff" stroke-width="18"/><path d="M30 0V60M0 30H60" stroke="#C8102E" stroke-width="10"/></svg>`;

(async () => {
  const png = async (buf) => "image/png;base64," + (await sharp(buf).png().toBuffer()).toString("base64");
  const P = {};
  for (const [k, v] of Object.entries(SVG)) P[k] = await png(Buffer.from(v));
  P.flag = await png(Buffer.from(FLAG));
  for (const f of fs.readdirSync(IMGDIR)) if (f.endsWith(".webp")) P[f.replace(".webp", "")] = await png(fs.readFileSync(path.join(IMGDIR, f)));

  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.author = "Lingo English School";
  pres.title = "Robots at Work: Ukraine";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  pres.defineSlideMaster({
    title: "MISSION",
    background: { color: H.bg2 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.5, w: 8.2, h: 0.62, fontSize: 28, color: C.background1, fontFace: THEME.headFontFace, valign: "middle", align: "left", margin: 0 }, text: "" } },
      { image: { x: 9.05, y: 0.22, w: 0.42, h: 0.42, data: P.flag } },
      { text: { text: "Robots at Work: Ukraine · Lingo English School", options: { x: 0.5, y: 5.25, w: 5.5, h: 0.25, fontSize: 9, color: C.background2, margin: 0 } } },
    ],
    slideNumber: { x: 9.05, y: 5.22, w: 0.45, h: 0.28, fontSize: 9, color: C.background2, align: "right" },
  });
  pres.defineSlideMaster({ title: "COVER", background: { color: H.bg }, objects: [] });

  // ---------- helpers ----------
  const card = (s, x, y, w, h, fill = H.panel, name = "card", line = H.line) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.1, fill: { color: fill }, line: { color: line, width: 1 }, objectName: name });
  const T = (s, text, o) => s.addText(text, Object.assign({ color: H.text, margin: 0, isTextBox: true, valign: "top", fontSize: 14 }, o));
  const lab = (s, t) => T(s, t, { x: 0.5, y: 0.2, w: 8.3, h: 0.3, fontSize: 11, bold: true, color: H.gold, charSpacing: 2 });
  const ua = (s, t, y = 1.13) => T(s, [{ text: "UA  ", options: { bold: true, color: H.gold, fontSize: 9 } }, { text: t }], { x: 0.5, y, w: 9.0, h: 0.38, fontSize: 12, color: H.muted });
  const mission = (title, label, uaText, sec) => {
    const s = pres.addSlide({ masterName: "MISSION", sectionTitle: sec });
    s.addText(title, { placeholder: "title" });
    lab(s, label);
    if (uaText) ua(s, uaText);
    return s;
  };
  const button = (s, text, slide, x, y, w = 2.8, fill = H.gold, color = H.ink) => {
    card(s, x, y, w, 0.48, fill, "button", fill);
    T(s, [{ text, options: { hyperlink: { slide, tooltip: text } } }], { x, y, w, h: 0.48, fontSize: 14, bold: true, color, align: "center", valign: "middle" });
  };
  const pic = (s, key, x, y, w, h, alt) => s.addImage({ data: P[key], x, y, w, h, altText: alt || key });

  // ---------- slide map ----------
  const QS = [
    ["A soldier is hurt and can't walk. Send ___.", ["a recon drone", "a ground robot", "a sea drone"], 1, "Ground robots can evacuate hurt soldiers."],
    ["We need to see what is behind the forest. Send ___.", ["a ground robot", "a demining robot", "a recon drone"], 2, "A recon drone watches the area and sends video to soldiers."],
    ["There are mines in a farmer's field. Send ___.", ["a demining robot", "an FPV drone", "a sea drone"], 0, "Demining robots find mines in fields and on roads."],
    ["An enemy drone is flying to the city. Send ___.", ["a rescue drone", "an interceptor drone", "a ground robot"], 1, "Interceptor drones stop enemy drones in the sky."],
    ["People are inside a broken building at night. Use ___.", ["a sea drone", "software", "a thermal camera"], 2, "A thermal camera sees warm things, even at night."],
    ["Enemy ships are near our coast. Ukraine uses ___.", ["sea drones", "ground robots", "demining robots"], 0, "Sea drones protect the Black Sea."],
  ];
  const LQ = [
    ["Farmers use robots ___ grow crops.", ["for", "to", "at"], 1, "use … to + verb: Farmers use robots to grow crops."],
    ["A recon drone ___ see the enemy from far away.", ["can", "cans", "is can"], 0, "can + verb: A recon drone can see the enemy."],
    ["Ukraine uses sea drones to ___ the coast.", ["protects", "protecting", "protect"], 2, "to + verb (no -s, no -ing): to protect."],
    ["Doctors use robotic arms to ___ surgeries.", ["do", "doing", "does"], 0, "to + verb: to do surgeries."],
  ];
  // order: 1 cover,2 check,3 check answers,4 hook,5 words1,6 words2,7-10 missions,11 quiz intro,12-17 Q,18 TF,19 TF answers,20 language,21-24 LQ,25 opinion,26 design,27 writing,28 finale, 29.. feedback
  const S = { quiz: 11, q: [12, 13, 14, 15, 16, 17], tf: 18, tfA: 19, lang: 20, lq: [21, 22, 23, 24], op: 25, fin: 28 };
  const fbStart = 29;
  const allQ = [...QS.map((q, i) => ({ q, at: S.q[i], next: i < 5 ? S.q[i + 1] : S.tf, hint: "Read Missions 02–05 again (slides 7–10).", num: i + 1, of: 6, title: "Mission 06 · Which robot?" })),
    ...LQ.map((q, i) => ({ q, at: S.lq[i], next: i < 3 ? S.lq[i + 1] : S.op, hint: "Look at the rules on slide 20.", num: i + 1, of: 4, title: "Mission 08 · Language" }))];
  allQ.forEach((o, i) => { o.ok = fbStart + i * 2; o.no = fbStart + i * 2 + 1; });

  // 1 COVER
  pres.addSection({ title: "Briefing" });
  let s = pres.addSlide({ masterName: "COVER", sectionTitle: "Briefing" });
  s.addShape(pres.shapes.OVAL, { x: 6.1, y: 1.1, w: 3.6, h: 3.6, fill: { color: H.panel }, line: { color: H.green, width: 2 }, objectName: "radar" });
  s.addShape(pres.shapes.OVAL, { x: 6.85, y: 1.85, w: 2.1, h: 2.1, fill: { color: H.panel2 }, line: { color: H.line, width: 1 }, objectName: "radar inner" });
  pic(s, "fpv", 6.7, 2.05, 2.4, 1.68, "FPV drone");
  pic(s, "flag", 0.5, 0.45, 0.5, 0.5, "flag");
  T(s, [{ text: "lingo", options: { fontFace: "Playfair Display", bold: true, fontSize: 22, breakLine: true } }, { text: "ENGLISH SCHOOL", options: { fontSize: 8, bold: true, color: H.muted, charSpacing: 3 } }], { x: 1.1, y: 0.42, w: 2.5, h: 0.6 });
  T(s, "Go Getter 4 · Unit 2 · Get more on Technology! · A2+", { x: 0.5, y: 1.3, w: 5.5, h: 0.3, fontSize: 11, bold: true, color: H.gold });
  T(s, [{ text: "ROBOTS", options: { breakLine: true } }, { text: "AT WORK:", options: { breakLine: true } }, { text: "UKRAINE", options: { color: H.gold } }], { x: 0.5, y: 1.65, w: 5.6, h: 2.3, fontFace: THEME.headFontFace, fontSize: 48, lineSpacingMultiple: 0.9 });
  T(s, "Дрони й роботи, які сьогодні захищають Україну: що вони роблять і навіщо.", { x: 0.5, y: 4.05, w: 5.4, h: 0.55, fontSize: 13, color: H.muted });
  T(s, "MISSION BRIEFING", { x: 6.9, y: 0.45, w: 2.6, h: 0.42, fontFace: THEME.headFontFace, fontSize: 16, color: H.red, align: "center", valign: "middle", rotate: 8 });
  card(s, 0.5, 4.75, 9.0, 0.5, H.panel, "how to use");
  T(s, "How to use: open it in Slideshow mode (▶ Slideshow / Present) and click the yellow buttons and the answers.", { x: 0.7, y: 4.75, w: 8.6, h: 0.5, fontSize: 12, valign: "middle", color: H.text });

  // 2 QUICK CHECK
  const RC = [["farming, growing plants", "agriculture"], ["to put something new in the place of an old thing", "replace"], ["people in the army", "soldiers"], ["computer programs", "software"],
    ["to watch something carefully all the time", "monitor"], ["operations in a hospital", "surgeries"], ["a train with no driver", "driverless train"], ["the army, the navy and the air force", "military"]];
  s = mission("Words from the text", "MISSION 00 · QUICK CHECK", "Згадайте слова з уроку. Прочитайте пояснення і скажіть слово. Потім перевірте.", "Briefing");
  RC.forEach(([d], k) => {
    const col = k % 2, row = Math.floor(k / 2), x = 0.5 + col * 4.6, y = 1.6 + row * 0.78;
    card(s, x, y, 4.4, 0.66, H.panel, "def " + (k + 1));
    card(s, x + 0.12, y + 0.15, 0.36, 0.36, H.gold, "num", H.gold);
    T(s, String(k + 1), { x: x + 0.12, y: y + 0.15, w: 0.36, h: 0.36, fontFace: THEME.headFontFace, fontSize: 13, color: H.ink, align: "center", valign: "middle" });
    T(s, d, { x: x + 0.62, y, w: 2.75, h: 0.66, fontSize: 13, valign: "middle" });
    card(s, x + 3.45, y + 0.13, 0.82, 0.4, H.panel2, "blank");
    T(s, "?", { x: x + 3.45, y: y + 0.13, w: 0.82, h: 0.4, fontSize: 16, bold: true, color: H.gold, align: "center", valign: "middle" });
  });
  button(s, "Check answers  →", 3, 6.7, 4.75);

  // 3 ANSWERS
  s = mission("Words from the text: answers", "MISSION 00 · ANSWERS", "Порівняйте зі своїми відповідями.", "Briefing");
  RC.forEach(([d, w], k) => {
    const col = k % 2, row = Math.floor(k / 2), x = 0.5 + col * 4.6, y = 1.6 + row * 0.78;
    card(s, x, y, 4.4, 0.66, H.panel, "ans " + (k + 1));
    T(s, [{ text: (k + 1) + "  " + w, options: { bold: true, color: H.green, fontSize: 16, breakLine: true } }, { text: d, options: { fontSize: 11, color: H.muted } }], { x: x + 0.2, y, w: 4.0, h: 0.66, valign: "middle" });
  });

  // 4 HOOK
  s = mission("Robots replace soldiers in danger", "MISSION 01 · FROM THE TEXT", "З тексту: «Військові використовують роботів, щоб замінити солдатів у небезпечних ситуаціях».", "Briefing");
  card(s, 0.5, 1.6, 9.0, 0.78, H.panel, "quote");
  T(s, [{ text: "“The military uses robots to " }, { text: "replace soldiers", options: { bold: true, color: H.gold } }, { text: " in dangerous situations and that means soldiers " }, { text: "don't die or get hurt", options: { bold: true, color: H.gold } }, { text: ".”" }], { x: 0.75, y: 1.6, w: 8.5, h: 0.78, fontSize: 15, valign: "middle" });
  [["recon", "In the SKY", "drones"], ["ugv", "On the GROUND", "robots"], ["sea", "At SEA", "sea drones"]].forEach(([k, h, t], i) => {
    const x = 0.5 + i * 3.07;
    card(s, x, 2.52, 2.87, 1.75, H.panel, "zone " + h);
    pic(s, k, x + 0.83, 2.6, 1.2, 0.84, h);
    T(s, h, { x, y: 3.48, w: 2.87, h: 0.4, fontFace: THEME.headFontFace, fontSize: 17, color: H.gold, align: "center" });
    T(s, t, { x, y: 3.88, w: 2.87, h: 0.3, fontSize: 12, color: H.muted, align: "center" });
  });
  [["2022: Ukraine started the project “Army of Drones”."], ["Today Ukraine makes many of its own drones and robots."]].forEach(([t], i) => {
    const x = 0.5 + i * 4.6;
    card(s, x, 4.4, 4.4, 0.62, H.panel2, "fact", H.gold);
    T(s, t, { x: x + 0.2, y: 4.4, w: 4.0, h: 0.62, fontSize: 12.5, valign: "middle" });
  });

  // 5-6 NEW WORDS
  const NW1 = [["drone", "fpv", "a flying machine with no pilot inside", "дрон"], ["pilot", "gamepad", "a person who controls a drone from far away", "пілот, оператор"], ["goggles", "goggles", "special glasses: you see what the drone sees", "окуляри (FPV)"], ["scout", "map", "to look for information about a place", "вести розвідку"],
    ["enemy", "target", "people who fight against your country", "ворог"], ["protect", "shield", "to keep someone safe from danger", "захищати"], ["deliver", "package", "to bring things to people", "доставляти"]];
  const NW2 = [["mine", "warning", "a hidden bomb in the ground", "міна"], ["clear mines", "demine", "to find mines and take them away", "розміновувати"], ["sea drone", "sea", "a small fast boat with no people inside", "морський дрон"], ["ground robot", "ugv", "a robot that drives on the ground", "наземний робот"],
    ["evacuate", "ambulance", "to take people away from danger", "евакуювати"], ["thermal camera", "camera", "a camera that sees warm things, even at night", "тепловізор"], ["interceptor", "intercept", "a drone that stops enemy drones in the sky", "перехоплювач"]];
  pres.addSection({ title: "New words" });
  [[NW1, "NEW WORDS · 1/2", "Drone talk"], [NW2, "NEW WORDS · 2/2", "Robots on a mission"]].forEach(([ws, l, t]) => {
    s = mission(t, l, "Прочитайте пояснення англійською. Переклад — унизу картки. Запишіть слова в зошит.", "New words");
    ws.forEach(([w, p, d, u], i) => {
      const col = i % 4, row = Math.floor(i / 4), x = 0.5 + col * 2.3, y = 1.6 + row * 1.85;
      card(s, x, y, 2.15, 1.72, H.panel, "word " + w);
      const svgKey = ["fpv", "demine", "sea", "ugv", "intercept"].includes(p);
      pic(s, p, x + 0.15, y + 0.12, svgKey ? 0.8 : 0.56, 0.56, w);
      T(s, w, { x: x + 0.15, y: y + 0.7, w: 1.9, h: 0.34, fontSize: 15, bold: true });
      T(s, d, { x: x + 0.15, y: y + 1.02, w: 1.9, h: 0.42, fontSize: 10, color: H.muted });
      T(s, u, { x: x + 0.15, y: y + 1.42, w: 1.9, h: 0.24, fontSize: 10.5, bold: true, color: H.gold });
    });
    card(s, 7.4, 3.45, 2.1, 1.72, H.panel2, "notebook", H.gold);
    T(s, "Notebook: write 3 sentences with new words.", { x: 7.55, y: 3.45, w: 1.8, h: 1.72, fontSize: 13, bold: true, color: H.gold, valign: "middle", align: "center" });
  });

  // 7-10 MISSIONS
  const MS = {
    recon: { tag: "SKY", name: "recon drone", lines: ["It flies very high and has a good camera.", "It watches the area and sends video to soldiers."], why: "Soldiers can see danger early and stay safe.", ua: "Розвідувальний дрон — «очі в небі»." },
    fpv: { tag: "SKY", name: "FPV drone", lines: ["It is small and very fast.", "The pilot wears goggles and sees what the drone sees."], why: "It can stop enemy tanks and cars from far away.", ua: "FPV = first-person view: пілот бачить «очима» дрона." },
    sea: { tag: "SEA", name: "sea drone", lines: ["It is a fast boat with no people inside.", "Ukrainian sea drones, like Magura and Sea Baby, helped push enemy ships away from our coast."], why: "Ships with Ukrainian grain can sail to other countries again.", ua: "Морські дрони допомогли захистити Чорне море й зерновий коридор." },
    ugv: { tag: "GROUND", name: "ground robot", lines: ["It drives on the ground. Nobody sits inside.", "It delivers food, water and medicine. It can evacuate hurt soldiers."], why: "Fewer people need to go into danger.", ua: "Наземний робот: доставка й евакуація без ризику для людей." },
    demine: { tag: "GROUND", name: "demining robot", lines: ["Ukraine is one of the most mined countries in the world.", "Robots and drones find mines in fields and on roads."], why: "Farmers can grow crops again, and children can play safely.", ua: "Роботи-сапери шукають міни на полях і дорогах." },
    intercept: { tag: "SKY", name: "interceptor drone", lines: ["It flies very fast.", "It finds enemy drones and stops them in the sky."], why: "It protects our cities and people's homes.", ua: "Дрон-перехоплювач зупиняє ворожі дрони в небі." },
    rescue: { tag: "RESCUE", name: "rescue drone", lines: ["Rescuers use drones with thermal cameras.", "A thermal camera sees warm things — even at night or in smoke."], why: "Rescuers can find people quickly after an attack.", ua: "Рятувальники знаходять людей за допомогою тепловізора." },
  };
  const mcard = (s, k, x, w = 4.4) => {
    const m = MS[k], y = 1.6;
    card(s, x, y, w, 2.95, H.panel, "mission " + m.name);
    card(s, x + 0.18, y + 0.16, 0.85, 0.3, H.green, "tag", H.green);
    T(s, m.tag, { x: x + 0.18, y: y + 0.16, w: 0.85, h: 0.3, fontSize: 9, bold: true, color: H.ink, align: "center", valign: "middle" });
    T(s, m.name, { x: x + 1.15, y: y + 0.08, w: w - 1.3, h: 0.45, fontFace: THEME.headFontFace, fontSize: 18, valign: "middle" });
    pic(s, k, x + 0.18, y + 0.62, 1.4, 0.98, m.name);
    T(s, m.lines.join("\n"), { x: x + 1.72, y: y + 0.6, w: w - 1.9, h: 1.2, fontSize: 12 });
    card(s, x + 0.18, y + 1.85, w - 0.36, 0.55, H.panel2, "why", H.gold);
    T(s, [{ text: "WHY?  ", options: { bold: true, color: H.gold } }, { text: m.why }], { x: x + 0.32, y: y + 1.85, w: w - 0.6, h: 0.55, fontSize: 11.5, valign: "middle" });
    T(s, m.ua, { x: x + 0.18, y: y + 2.45, w: w - 0.36, h: 0.4, fontSize: 10.5, color: H.muted });
  };
  const talk = (s, t) => T(s, "Talk: " + t, { x: 0.5, y: 4.68, w: 9.0, h: 0.4, fontSize: 14, bold: true, color: H.gold, align: "center", valign: "middle" });
  pres.addSection({ title: "Missions" });
  s = mission("Eyes and wings in the sky", "MISSION 02 · IN THE SKY", "Дрони в небі. Прочитайте і дайте відповідь на питання внизу.", "Missions");
  mcard(s, "recon", 0.5); mcard(s, "fpv", 5.1); talk(s, "Which drone is more useful for scouting? Why?");
  s = mission("Sea drones protect the Black Sea", "MISSION 03 · AT SEA", "Морські дрони. Як вони допомогли фермерам?", "Missions");
  mcard(s, "sea", 0.5, 5.2);
  card(s, 5.9, 1.6, 3.6, 2.95, H.panel, "chain");
  T(s, "How does it help farmers?", { x: 6.0, y: 1.68, w: 3.4, h: 0.4, fontFace: THEME.headFontFace, fontSize: 14, color: H.gold, align: "center" });
  [["sea", "sea drones protect the sea"], ["ship", "ships with grain can sail"], ["crops", "farmers can sell their crops"]].forEach(([k, t], i) => {
    const y = 2.15 + i * 0.8;
    card(s, 6.05, y, 3.3, 0.6, H.panel2, "chain step");
    pic(s, k, 6.12, y + 0.06, k === "sea" ? 0.68 : 0.48, 0.48, t);
    T(s, t, { x: 6.9, y, w: 2.4, h: 0.6, fontSize: 12, bold: true, valign: "middle" });
  });
  talk(s, "Why is the sea important for Ukraine?");
  s = mission("Robots on the ground", "MISSION 04 · ON THE GROUND", "Наземні роботи. Як вони рятують людей?", "Missions");
  mcard(s, "ugv", 0.5); mcard(s, "demine", 5.1); talk(s, "How do these robots help soldiers and farmers?");
  s = mission("Protect the cities, rescue people", "MISSION 05 · PROTECT & RESCUE", "Захист міст і порятунок людей.", "Missions");
  mcard(s, "intercept", 0.5); mcard(s, "rescue", 5.1); talk(s, "Who uses these drones: soldiers or rescuers?");

  // 11 QUIZ INTRO
  pres.addSection({ title: "Practice" });
  s = mission("Which robot for the job?", "MISSION 06 · CHOOSE", "Оберіть потрібного робота для кожної ситуації. Натискайте на відповідь.", "Practice");
  card(s, 0.5, 1.65, 9.0, 2.75, H.panel, "quiz intro");
  pic(s, "ugv", 0.9, 2.2, 2.0, 1.4, "robot");
  T(s, [{ text: "6 situations. Click the right robot!", options: { bold: true, fontSize: 20, breakLine: true } }, { text: "Correct → next question. Wrong → try again.", options: { fontSize: 14, color: H.muted } }], { x: 3.2, y: 1.8, w: 6.1, h: 2.45, valign: "middle" });
  button(s, "Start  →", S.q[0], 3.6, 4.6);

  const qSlide = (o) => {
    const [q, opts, right] = o.q;
    const sl = mission(o.title, `QUESTION ${o.num} OF ${o.of}`, null, "Practice");
    card(sl, 0.5, 1.35, 9.0, 1.0, H.panel, "question", H.gold);
    T(sl, q.replace("___", "______"), { x: 0.8, y: 1.35, w: 8.4, h: 1.0, fontSize: 20, bold: true, valign: "middle" });
    opts.forEach((op, oi) => {
      const y = 2.6 + oi * 0.72;
      card(sl, 0.5, y, 9.0, 0.58, oi % 2 ? H.panel2 : H.panel, "option " + oi);
      T(sl, [{ text: ["A", "B", "C"][oi] + "   " + op, options: { hyperlink: { slide: oi === right ? o.ok : o.no, tooltip: "Click" } } }], { x: 0.8, y, w: 8.4, h: 0.58, fontSize: 18, bold: true, valign: "middle" });
    });
    T(sl, "Click an answer.", { x: 0.5, y: 4.85, w: 6, h: 0.3, fontSize: 11, italic: true, color: H.muted });
  };
  allQ.slice(0, 6).forEach(qSlide);

  // 18 TRUE/FALSE
  const TF = [["A drone has a pilot inside.", "FALSE — the pilot is far away"], ["An FPV pilot wears goggles.", "TRUE"], ["Sea drones carry a team of sailors.", "FALSE — no people inside"],
    ["Ground robots can bring food and medicine.", "TRUE"], ["A thermal camera works only in the day.", "FALSE — it works at night too"], ["Mines in fields are dangerous for farmers.", "TRUE"]];
  s = mission("True or false?", "MISSION 07 · TRUE OR FALSE?", "Скажіть TRUE або FALSE. Якщо FALSE — виправте речення. Потім перевірте.", "Practice");
  TF.forEach(([t], k) => {
    const col = k % 2, row = Math.floor(k / 2), x = 0.5 + col * 4.6, y = 1.6 + row * 0.95;
    card(s, x, y, 4.4, 0.8, H.panel, "tf " + (k + 1));
    card(s, x + 0.12, y + 0.22, 0.36, 0.36, H.gold, "num", H.gold);
    T(s, String(k + 1), { x: x + 0.12, y: y + 0.22, w: 0.36, h: 0.36, fontFace: THEME.headFontFace, fontSize: 13, color: H.ink, align: "center", valign: "middle" });
    T(s, t, { x: x + 0.62, y, w: 3.65, h: 0.8, fontSize: 14, valign: "middle" });
  });
  button(s, "Check answers  →", S.tfA, 6.7, 4.6);

  // 19 TF answers
  s = mission("True or false: answers", "MISSION 07 · ANSWERS", null, "Practice");
  TF.forEach(([t, a], k) => {
    const col = k % 2, row = Math.floor(k / 2), x = 0.5 + col * 4.6, y = 1.35 + row * 1.05;
    const ok = a.startsWith("TRUE");
    card(s, x, y, 4.4, 0.9, H.panel, "tfa " + (k + 1), ok ? H.green : H.red);
    T(s, [{ text: a, options: { bold: true, color: ok ? H.green : H.red, fontSize: 14, breakLine: true } }, { text: (k + 1) + ". " + t, options: { fontSize: 12, color: H.muted } }], { x: x + 0.2, y, w: 4.0, h: 0.9, valign: "middle" });
  });
  button(s, "Next: Language  →", S.lang, 6.7, 4.6);

  // 20 LANGUAGE
  s = mission("use … to … · can", "MISSION 08 · LANGUAGE", "Навіщо щось використовують: use + річ + to + дієслово. Що робот уміє: can + дієслово.", "Practice");
  [[[{ text: "Soldiers " }, { text: "use", options: { color: H.gold } }, { text: " drones " }, { text: "to", options: { color: H.green } }, { text: " watch the area." }], "use … to … = використовувати, щоб…"],
    [[{ text: "A ground robot " }, { text: "can", options: { color: H.gold } }, { text: " deliver food." }], "can + verb (без to!) = може, вміє"]].forEach(([runs, u], i) => {
    const x = 0.5 + i * 4.6;
    card(s, x, 1.65, 4.4, 1.6, H.panel, "rule " + (i + 1));
    T(s, runs, { x: x + 0.25, y: 1.75, w: 3.9, h: 0.95, fontSize: 19, bold: true, valign: "middle" });
    T(s, u, { x: x + 0.25, y: 2.72, w: 3.9, h: 0.4, fontSize: 12, color: H.muted });
  });
  card(s, 0.5, 3.45, 9.0, 0.9, H.panel2, "practice note", H.gold);
  T(s, "Now 4 questions. Click the right word!", { x: 0.75, y: 3.45, w: 8.5, h: 0.9, fontSize: 17, bold: true, color: H.gold, valign: "middle" });
  button(s, "Start  →", S.lq[0], 3.6, 4.6);
  allQ.slice(6).forEach(qSlide);

  // 25 OPINION
  pres.addSection({ title: "Speaking" });
  const OP = ["robots that clear mines", "drones that deliver medicine", "robot soldiers that decide alone", "drones that deliver pizza", "robot doctors", "drones that watch your street", "robot teachers", "rescue drones"];
  s = mission("Good idea or bad idea?", "MISSION 09 · YOUR OPINION", "Для кожного робота скажіть: гарна чи погана ідея? Поясніть чому!", "Speaking");
  OP.forEach((o, i) => {
    const col = i % 4, row = Math.floor(i / 4), x = 0.5 + col * 2.3, y = 1.6 + row * 1.0;
    card(s, x, y, 2.15, 0.85, H.panel, "opinion " + (i + 1));
    T(s, o, { x: x + 0.15, y, w: 1.85, h: 0.85, fontSize: 13.5, bold: true, valign: "middle", align: "center" });
  });
  card(s, 0.5, 3.75, 9.0, 1.3, H.panel2, "say", H.gold);
  T(s, [{ text: "Say:  ", options: { bold: true, color: H.gold } }, { text: "I think … is a good idea because …   ·   … is a bad idea because …   ·   It can save lives.   ·   It's dangerous because …" }], { x: 0.75, y: 3.75, w: 8.5, h: 1.3, fontSize: 14, valign: "middle" });

  // 26 DESIGN
  s = mission("Design a robot for Ukraine", "MISSION 10 · ENGINEER", "Ви — інженер. Придумайте робота, який допоможе Україні після війни.", "Speaking");
  card(s, 0.5, 1.6, 5.0, 3.5, H.panel, "design tasks");
  T(s, [
    { text: "Choose one task:", options: { bold: true, color: H.gold, breakLine: true } },
    { text: "a robot that helps farmers after the war", options: { bullet: true, breakLine: true } },
    { text: "a drone that helps doctors", options: { bullet: true, breakLine: true } },
    { text: "a robot that helps people in your city", options: { bullet: true, breakLine: true } },
    { text: "a robot for your school", options: { bullet: true, breakLine: true } },
    { text: "1 Its name is …  2 It works in …  3 It can … and it can …  4 It is a good idea because …", options: { color: H.muted, fontSize: 12 } },
  ], { x: 0.75, y: 1.75, w: 4.55, h: 3.25, fontSize: 14, paraSpaceAfter: 5 });
  card(s, 5.7, 1.6, 3.8, 3.5, H.panel2, "example", H.gold);
  T(s, "EXAMPLE", { x: 5.9, y: 1.7, w: 3.4, h: 0.3, fontSize: 11, bold: true, color: H.gold });
  pic(s, "demine", 6.55, 2.0, 2.1, 1.47, "demining robot");
  T(s, "My robot is called Farm Hero. It works in fields. It can find mines and it can help farmers grow crops. It's a good idea because farmers will be safe.", { x: 5.9, y: 3.5, w: 3.4, h: 1.5, fontSize: 12 });

  // 27 WRITING
  pres.addSection({ title: "Writing" });
  s = mission("Write your report", "MISSION 11 · REPORT", "Напишіть у зошиті 2 речення про роботів з уроку.", "Writing");
  card(s, 0.5, 1.6, 9.0, 1.25, H.panel, "frame");
  T(s, "I think ____________ are a good idea because ______________________.\nI think ____________ are a bad idea because ______________________.", { x: 0.75, y: 1.6, w: 8.5, h: 1.25, fontSize: 16, bold: true, valign: "middle", lineSpacingMultiple: 1.3 });
  card(s, 0.5, 3.0, 9.0, 1.05, H.panel2, "word bank");
  T(s, [{ text: "WORD BANK  ", options: { bold: true, color: H.gold } }, { text: "recon drones · sea drones · ground robots · demining robots · rescue drones · robot soldiers · robot teachers · protect · save lives · find mines · deliver medicine · dangerous · safe" }], { x: 0.75, y: 3.0, w: 8.5, h: 1.05, fontSize: 13, valign: "middle" });
  T(s, [{ text: "Model: ", options: { bold: true, color: H.gold } }, { text: "I think demining robots are a good idea because they find mines and save lives." }], { x: 0.5, y: 4.2, w: 9.0, h: 0.5, fontSize: 13, color: H.muted, valign: "middle" });

  // 28 FINALE
  pres.addSection({ title: "Finish" });
  s = pres.addSlide({ masterName: "COVER", sectionTitle: "Finish" });
  pic(s, "medal", 4.4, 0.45, 1.2, 1.2, "medal");
  T(s, [{ text: "MISSION", options: { breakLine: true } }, { text: "COMPLETE", options: { color: H.gold } }], { x: 0.5, y: 1.75, w: 9.0, h: 1.8, fontFace: THEME.headFontFace, fontSize: 52, align: "center", valign: "middle", lineSpacingMultiple: 0.9 });
  T(s, "Thank you to everyone who protects Ukraine", { x: 0.5, y: 3.65, w: 9.0, h: 0.45, fontSize: 18, bold: true, align: "center", valign: "middle" });
  pic(s, "heartb", 4.45, 4.15, 0.45, 0.45, "blue heart"); pic(s, "hearty", 5.1, 4.15, 0.45, 0.45, "yellow heart");
  T(s, "Дякуємо всім, хто захищає Україну.", { x: 0.5, y: 4.7, w: 9.0, h: 0.4, fontSize: 13, color: H.muted, align: "center" });

  // 29.. FEEDBACK
  pres.addSection({ title: "Quiz answers" });
  allQ.forEach((o) => {
    let f = mission("Correct!", o.title.toUpperCase() + " · ✓", null, "Quiz answers");
    card(f, 0.5, 1.5, 9.0, 2.5, H.panel, "correct", H.green);
    f.addShape(pres.shapes.OVAL, { x: 0.95, y: 2.2, w: 1.1, h: 1.1, fill: { color: H.green }, line: { color: H.green, width: 0 }, objectName: "ok circle" });
    T(f, "✓", { x: 0.95, y: 2.2, w: 1.1, h: 1.1, fontSize: 44, bold: true, color: H.ink, align: "center", valign: "middle" });
    T(f, [{ text: "Mission accomplished!", options: { bold: true, fontSize: 24, color: H.green, breakLine: true } }, { text: o.q[3], options: { fontSize: 16 } }], { x: 2.35, y: 1.6, w: 6.9, h: 2.3, valign: "middle", paraSpaceAfter: 6 });
    button(f, o.next === S.tf ? "Next: True or false  →" : o.next === S.op ? "Next: Your opinion  →" : "Next question  →", o.next, 3.4, 4.35, 3.2);
    f = mission("Not quite…", o.title.toUpperCase() + " · ✗", null, "Quiz answers");
    card(f, 0.5, 1.5, 9.0, 2.5, H.panel, "wrong", H.red);
    f.addShape(pres.shapes.OVAL, { x: 0.95, y: 2.2, w: 1.1, h: 1.1, fill: { color: H.red }, line: { color: H.red, width: 0 }, objectName: "no circle" });
    T(f, "✗", { x: 0.95, y: 2.2, w: 1.1, h: 1.1, fontSize: 40, bold: true, color: H.ink, align: "center", valign: "middle" });
    T(f, [{ text: "Not quite. Try again!", options: { bold: true, fontSize: 24, color: H.red, breakLine: true } }, { text: o.hint, options: { fontSize: 16 } }], { x: 2.35, y: 1.6, w: 6.9, h: 2.3, valign: "middle", paraSpaceAfter: 6 });
    button(f, "←  Back to the question", o.at, 3.4, 4.35, 3.2);
  });

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
