const path = require("path");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const gi = require("react-icons/gi");
const { applyTheme } = require(process.env.SKILL + "/scripts/apply_theme.js");

const OUT = process.argv[2];
const THEME = {
  name: "Lingo English School",
  headFontFace: "Playfair Display",
  bodyFontFace: "Nunito",
  colors: {
    dk1: "152547", lt1: "FFFFFF", dk2: "7C5AA1", lt2: "E1D4F8",
    accent1: "7C5AA1", accent2: "C4CBA7", accent3: "EDC35F", accent4: "4E5536",
    accent5: "EEE6FB", accent6: "152547", hlink: "7C5AA1", folHlink: "4E5536",
  },
};
const HEX = { navy: "152547", lilac: "E1D4F8", lilac2: "F4EFFC", accent: "7C5AA1", olive: "C4CBA7", oliveInk: "4E5536", gold: "EDC35F", white: "FFFFFF" };

async function icon(Comp, color, size = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: String(size) }));
  const buf = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9"; // 10 x 5.625
  pres.author = "Lingo English School";
  pres.title = "Drones: Eyes in the Sky";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;

  // ---------- layouts ----------
  pres.defineSlideMaster({
    title: "COVER",
    background: { color: C.text1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.2, w: 5.8, h: 1.75, fontSize: 42, bold: true, color: C.background1, fontFace: THEME.headFontFace, valign: "top", align: "left", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.6, y: 3.15, w: 5.8, h: 1.2, fontSize: 18, color: C.background2, valign: "top", margin: 0 }, text: "" } },
      { text: { text: "lingo  english school", options: { x: 0.6, y: 4.85, w: 4, h: 0.35, fontSize: 12, color: C.background2, bold: true, margin: 0 } } },
    ],
  });
  pres.defineSlideMaster({
    title: "ROUND",
    background: { color: C.background1 },
    margin: [0.5, 0.5, 0.5, 0.5],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 1.35, y: 0.32, w: 8.1, h: 0.7, fontSize: 32, bold: true, color: C.text1, fontFace: THEME.headFontFace, valign: "middle", align: "left", margin: 0 }, text: "" } },
      { text: { text: "Drones: Eyes in the Sky · Lingo English School", options: { x: 0.5, y: 5.22, w: 5, h: 0.25, fontSize: 10, color: C.accent1, margin: 0 } } },
    ],
    slideNumber: { x: 9.05, y: 5.2, w: 0.45, h: 0.28, fontSize: 10, color: C.accent1, align: "right" },
  });

  // ---------- helpers ----------
  const badge = (s, label) => {
    s.addShape(pres.shapes.OVAL, { x: 0.5, y: 0.32, w: 0.7, h: 0.7, fill: { color: C.accent3 }, line: { color: "C99A2E", width: 1.5 }, objectName: "round badge" });
    s.addText(label, { x: 0.5, y: 0.32, w: 0.7, h: 0.7, fontSize: 20, bold: true, color: C.text1, align: "center", valign: "middle", margin: 0, isTextBox: true, fontFace: THEME.headFontFace });
  };
  const card = (s, x, y, w, h, fill, name) =>
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: fill }, line: { color: fill, width: 0 }, objectName: name });
  const say = (s, text, y = 4.6) => {
    card(s, 0.5, y, 9.0, 0.48, C.accent2, "phrase bank");
    s.addText(text, { x: 0.7, y, w: 8.6, h: 0.48, fontSize: 15, color: C.text1, valign: "middle", margin: 0, isTextBox: true, italic: true });
  };
  const addRound = (title, label, section) => {
    const s = pres.addSlide({ masterName: "ROUND", sectionTitle: section });
    s.addText(title, { placeholder: "title" });
    badge(s, label);
    return s;
  };

  const IC = {
    laptop: await icon(fa.FaLaptop, HEX.accent), phone: await icon(fa.FaMobileAlt, HEX.accent), robot: await icon(fa.FaRobot, HEX.accent),
    users: await icon(fa.FaUsers, HEX.accent), comment: await icon(fa.FaComments, HEX.accent), star: await icon(fa.FaStar, HEX.navy),
    tools: await icon(fa.FaTools, HEX.accent), cart: await icon(fa.FaShoppingCart, HEX.accent), globe: await icon(fa.FaGlobe, HEX.accent),
    bolt: await icon(fa.FaBolt, HEX.navy), coin: await icon(fa.FaCoins, HEX.navy), check: await icon(fa.FaCheck, HEX.oliveInk), cross: await icon(fa.FaTimes, "B3261E"),
    laptopW: await icon(fa.FaLaptop, HEX.navy), phoneW: await icon(fa.FaMobileAlt, HEX.navy), robotW: await icon(fa.FaRobot, HEX.navy),
  };

  const DR = {
    droneW: await icon(gi.GiDeliveryDrone, HEX.navy), drone: await icon(gi.GiDeliveryDrone, HEX.accent),
    cam: await icon(fa.FaCamera, HEX.accent), batt: await icon(fa.FaBatteryFull, HEX.accent), pad: await icon(fa.FaGamepad, HEX.accent),
    gps: await icon(fa.FaMapMarkerAlt, HEX.accent), radar: await icon(gi.GiRadarSweep, HEX.accent),
    box: await icon(fa.FaBox, HEX.accent), aid: await icon(fa.FaFirstAid, HEX.accent), seed: await icon(fa.FaSeedling, HEX.accent),
    film: await icon(fa.FaFilm, HEX.accent), bld: await icon(fa.FaBuilding, HEX.accent), star: await icon(fa.FaStar, HEX.accent),
    shield: await icon(fa.FaShieldAlt, HEX.accent), ok: await icon(fa.FaCheckCircle, HEX.oliveInk), no: await icon(fa.FaTimesCircle, "B3261E"),
    pen: await icon(fa.FaPenFancy, HEX.accent), bulb: await icon(fa.FaLightbulb, HEX.navy), talk: await icon(fa.FaComments, HEX.accent),
    hand: await icon(fa.FaHandPointer, HEX.navy),
  };
  const iconCard = (s, x, y, w, h, img, head, text, fill, fsHead = 17, fsText = 14) => {
    card(s, x, y, w, h, fill, "card " + head);
    s.addShape(pres.shapes.OVAL, { x: x + 0.18, y: y + 0.18, w: 0.62, h: 0.62, fill: { color: C.background1 }, line: { color: C.background1, width: 0 }, objectName: "icon bg " + head });
    s.addImage({ data: img, x: x + 0.3, y: y + 0.3, w: 0.38, h: 0.38, altText: head });
    s.addText(head, { x: x + 0.95, y: y + 0.15, w: w - 1.1, h: 0.62, fontSize: fsHead, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
    s.addText(text, { x: x + 0.2, y: y + 0.9, w: w - 0.4, h: h - 1.0, fontSize: fsText, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  };

  // slide numbers (fixed order)
  const N = { quizIntro: 9, q: [10, 11, 12, 13, 14], afterQuiz: 15, end: 21, ok: [22, 24, 26, 28, 30], no: [23, 25, 27, 29, 31], key: 32 };

  // 1 cover
  pres.addSection({ title: "Start" });
  let s = pres.addSlide({ masterName: "COVER", sectionTitle: "Start" });
  s.addText("Drones: Eyes in the Sky", { placeholder: "title" });
  s.addText("An interactive lesson: read, learn new words, do the quiz and share your ideas", { placeholder: "body" });
  s.addShape(pres.shapes.OVAL, { x: 6.9, y: 1.2, w: 2.5, h: 2.5, fill: { color: C.background2 }, line: { color: C.background2, width: 0 }, objectName: "drone circle" });
  s.addImage({ data: DR.droneW, x: 7.4, y: 1.7, w: 1.5, h: 1.5, altText: "drone" });

  // 2 how to use
  s = addRound("How to use this presentation", "★", "Start");
  iconCard(s, 0.5, 1.3, 2.85, 2.95, DR.hand, "Slideshow", "Open the presentation in Slideshow mode. Then you can click the answers in the quiz.", C.accent5);
  iconCard(s, 3.575, 1.3, 2.85, 2.95, DR.pen, "Notebook", "Do the tasks with the pen icon in your notebook.", C.background2);
  iconCard(s, 6.65, 1.3, 2.85, 2.95, DR.bulb, "New words", "Learn the words on slides 4 and 5. They will help you in the quiz!", C.accent3);
  say(s, "Ready? Let's take off!");

  // 3 warm-up
  pres.addSection({ title: "Warm-up" });
  s = addRound("Warm-up", "1", "Warm-up");
  const wu = ["Have you ever seen a drone? Where?", "What can drones do? Name three things.", "Would you like to fly a drone? Why? Why not?", "Are drones useful or dangerous? Why?"];
  wu.forEach((q, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.5 + col * 4.6, y = 1.3 + row * 1.45;
    card(s, x, y, 4.4, 1.25, row ? C.background2 : C.accent5, "warm-up " + (i + 1));
    s.addText(q, { x: x + 0.25, y, w: 3.9, h: 1.25, fontSize: 18, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  say(s, "Notebook: answer two questions in full sentences.");

  // 4 vocabulary parts
  pres.addSection({ title: "Vocabulary" });
  s = addRound("Words: parts of a drone", "2", "Vocabulary");
  const parts = [
    [DR.drone, "propeller", "a part that turns very fast and lifts the drone", "гвинт"],
    [DR.batt, "battery", "it gives the drone energy", "акумулятор"],
    [DR.cam, "camera", "it takes photos and films videos", "камера"],
    [DR.pad, "remote control", "the pilot uses it to control the drone", "пульт"],
    [DR.gps, "GPS", "it shows where the drone is", "навігація"],
    [DR.radar, "sensor", "it notices things around the drone", "датчик"],
  ];
  parts.forEach(([img, w, d, ua], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.5 + col * 3.07, y = 1.3 + row * 1.6;
    card(s, x, y, 2.87, 1.42, row ? C.background2 : C.accent5, "word " + w);
    s.addImage({ data: img, x: x + 0.2, y: y + 0.2, w: 0.4, h: 0.4, altText: w });
    s.addText([{ text: w, options: { bold: true } }, { text: "  " + ua, options: { color: C.accent1, fontSize: 13 } }], { x: x + 0.75, y: y + 0.15, w: 2.0, h: 0.5, fontSize: 17, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
    s.addText(d, { x: x + 0.2, y: y + 0.7, w: 2.5, h: 0.65, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  });
  say(s, "Notebook: write the six words and draw a drone with the parts.");

  // 5 vocabulary verbs
  s = addRound("Words: what drones do", "2", "Vocabulary");
  const verbs = [
    ["control", "to make a machine do what you want", "керувати"],
    ["film", "to make a video", "знімати"],
    ["deliver", "to bring something to a person or place", "доставляти"],
    ["rescue", "to save someone from danger", "рятувати"],
    ["check", "to look at something carefully", "перевіряти"],
    ["take off / land", "to go up into the air / to come down", "злітати / сідати"],
  ];
  verbs.forEach(([w, d, ua], i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.5 + col * 4.6, y = 1.3 + row * 1.05;
    card(s, x, y, 4.4, 0.88, row % 2 ? C.background2 : C.accent5, "verb " + w);
    s.addText([{ text: w, options: { bold: true, fontSize: 17 } }, { text: "  " + ua, options: { color: C.accent1, fontSize: 13, breakLine: true } }, { text: d, options: { fontSize: 14 } }], { x: x + 0.25, y, w: 3.95, h: 0.88, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  say(s, "Notebook: write one sentence with each word. Example: Drones can film football matches.");

  // 6 read: what is a drone
  pres.addSection({ title: "Reading" });
  s = addRound("Read: What is a drone?", "3", "Reading");
  card(s, 0.5, 1.25, 6.4, 3.15, C.accent5, "text card");
  s.addText([
    { text: "A drone is a flying machine with no pilot on board. It is controlled by a person on the ground with a remote control, or by a computer.", options: { breakLine: true } },
    { text: "Most drones have four propellers, a battery and a camera. Many drones also have GPS and sensors, so they don't hit trees or buildings.", options: { breakLine: true } },
    { text: "Small drones can usually fly for 20 to 40 minutes. Then the battery needs to be charged again.", options: {} },
  ], { x: 0.75, y: 1.4, w: 5.9, h: 2.85, fontSize: 15, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 8, isTextBox: true });
  card(s, 7.1, 1.25, 2.4, 3.15, C.accent3, "questions card");
  s.addText([
    { text: "Answer:", options: { bold: true, breakLine: true } },
    { text: "1 Who controls a drone?", options: { breakLine: true } },
    { text: "2 How many propellers do most drones have?", options: { breakLine: true } },
    { text: "3 How long can small drones fly?", options: {} },
  ], { x: 7.25, y: 1.4, w: 2.1, h: 2.85, fontSize: 14, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 8, isTextBox: true });
  say(s, "Notebook: answer the three questions. Then check your answers in the quiz!");

  // 7 read: what do drones do
  s = addRound("Read: how are drones used?", "3", "Reading");
  const uses = [
    [DR.film, "Films and sports", "Amazing videos are filmed from the sky."],
    [DR.box, "Delivery", "In some countries, parcels are delivered by drones."],
    [DR.aid, "Medicine", "Blood and medicine are delivered to hospitals far away."],
    [DR.seed, "Farms", "Fields are checked by farmers with drones."],
    [DR.shield, "Rescue", "Missing people are found faster with drones."],
    [DR.star, "Light shows", "Pictures in the night sky are made by hundreds of drones."],
  ];
  uses.forEach(([img, h, t], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.5 + col * 3.07, y = 1.3 + row * 1.6;
    card(s, x, y, 2.87, 1.42, row ? C.background2 : C.accent5, "use " + h);
    s.addImage({ data: img, x: x + 0.2, y: y + 0.2, w: 0.4, h: 0.4, altText: h });
    s.addText(h, { x: x + 0.75, y: y + 0.15, w: 2.0, h: 0.5, fontSize: 17, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
    s.addText(t, { x: x + 0.2, y: y + 0.7, w: 2.5, h: 0.65, fontSize: 14, color: C.text1, valign: "top", margin: 0, isTextBox: true });
  });
  say(s, "Grammar: Parcels are delivered by drones. → Passive: is / are + past participle (V3)");

  // 8 fun facts
  s = addRound("Fun facts", "4", "Reading");
  const facts = [
    "The word \"drone\" also means a male bee. Listen to a drone: it buzzes like a bee!",
    "In Rwanda, drones have delivered blood and medicine to hospitals since 2016.",
    "Some light shows use more than 1,000 drones instead of fireworks.",
    "Farmers use drones to see which plants need more water.",
  ];
  facts.forEach((f, i) => {
    const y = 1.25 + i * 0.8;
    card(s, 0.5, y, 9.0, 0.66, i % 2 ? C.background2 : C.accent5, "fact " + (i + 1));
    s.addText(String(i + 1), { x: 0.65, y, w: 0.45, h: 0.66, fontSize: 18, bold: true, color: C.accent1, align: "center", valign: "middle", margin: 0, isTextBox: true, fontFace: THEME.headFontFace });
    s.addText(f, { x: 1.25, y, w: 8.1, h: 0.66, fontSize: 15, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  say(s, "Which fact is the most surprising for you? Why?", 4.55);

  // 9 quiz intro
  pres.addSection({ title: "Quiz" });
  s = addRound("Quiz time!", "5", "Quiz");
  card(s, 0.5, 1.3, 9.0, 2.95, C.accent5, "quiz intro");
  s.addImage({ data: DR.drone, x: 0.9, y: 2.05, w: 1.4, h: 1.4, altText: "drone" });
  s.addText([
    { text: "5 questions. Click the right answer!", options: { bold: true, fontSize: 22, breakLine: true } },
    { text: "Use Slideshow mode so the answers work.", options: { fontSize: 16, breakLine: true } },
    { text: "Wrong answer? No problem: try again!", options: { fontSize: 16 } },
  ], { x: 2.7, y: 1.4, w: 6.6, h: 2.75, color: C.text1, valign: "middle", margin: 0, paraSpaceAfter: 6, isTextBox: true });
  s.addText([{ text: "Start the quiz  →", options: { hyperlink: { slide: N.q[0], tooltip: "Start" } } }], { x: 3.5, y: 4.55, w: 3.0, h: 0.5, shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.12, fill: { color: C.accent3 }, fontSize: 16, bold: true, color: C.text1, align: "center", valign: "middle", margin: 0, objectName: "start button" });

  // 10-14 questions
  const Q = [
    ["What is a drone?", ["a flying machine with no pilot on board", "a small plane with one pilot", "a big bird that can carry things"], 0],
    ["Which part makes a drone fly?", ["the camera", "the propellers", "the remote control"], 1],
    ["Complete: Parcels ___ by drones in some countries.", ["deliver", "is delivering", "are delivered"], 2],
    ["What does \"rescue\" mean?", ["to save someone from danger", "to take a photo", "to buy something online"], 0],
    ["Which rule is right for drone pilots?", ["Fly over big crowds.", "Keep your drone where you can see it.", "Fly near airports."], 1],
  ];
  Q.forEach(([q, opts, right], qi) => {
    s = addRound("Question " + (qi + 1) + " of 5", "?", "Quiz");
    card(s, 0.5, 1.25, 9.0, 0.95, C.accent5, "question");
    s.addText(q, { x: 0.75, y: 1.25, w: 8.5, h: 0.95, fontSize: 22, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
    opts.forEach((o, oi) => {
      const target = oi === right ? N.ok[qi] : N.no[qi];
      card(s, 0.5, 2.4 + oi * 0.72, 9.0, 0.6, oi % 2 ? C.background2 : C.accent2, "option " + oi);
      s.addText([{ text: ["A", "B", "C"][oi] + "   " + o, options: { hyperlink: { slide: target, tooltip: "Click" } } }], { x: 0.75, y: 2.4 + oi * 0.72, w: 8.5, h: 0.6, fontSize: 18, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
    });
    s.addText("Click an answer.", { x: 0.5, y: 4.62, w: 9.0, h: 0.4, fontSize: 14, italic: true, color: C.accent1, margin: 0, isTextBox: true });
  });

  // 15 pros and cons
  pres.addSection({ title: "Think and speak" });
  s = addRound("Good or bad? Drones in our lives", "6", "Think and speak");
  card(s, 0.5, 1.3, 4.4, 3.05, C.accent2, "pros");
  card(s, 5.1, 1.3, 4.4, 3.05, C.accent5, "cons");
  s.addText("Advantages", { x: 0.75, y: 1.4, w: 4.0, h: 0.5, fontSize: 19, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  s.addText([
    { text: "Things are delivered fast.", options: { bullet: true, breakLine: true } },
    { text: "They help to rescue people.", options: { bullet: true, breakLine: true } },
    { text: "They film amazing videos.", options: { bullet: true, breakLine: true } },
    { text: "Your idea: …", options: { bullet: true } },
  ], { x: 0.75, y: 2.0, w: 4.0, h: 2.2, fontSize: 16, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true });
  s.addText("Disadvantages", { x: 5.35, y: 1.4, w: 4.0, h: 0.5, fontSize: 19, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  s.addText([
    { text: "They can be noisy.", options: { bullet: true, breakLine: true } },
    { text: "People can be filmed without permission.", options: { bullet: true, breakLine: true } },
    { text: "They can fall and hurt someone.", options: { bullet: true, breakLine: true } },
    { text: "Your idea: …", options: { bullet: true } },
  ], { x: 5.35, y: 2.0, w: 4.0, h: 2.2, fontSize: 16, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true });
  say(s, "Notebook: add one idea to each list. Are drones more good or more bad? Write 3 sentences.");

  // 16 rules
  s = addRound("Drone rules", "6", "Think and speak");
  const rules = ["Keep your drone where you can see it.", "Don't fly near airports.", "Don't fly over big crowds of people.", "Don't film people without asking.", "Check the battery and the weather before you fly."];
  rules.forEach((r, i) => {
    const y = 1.25 + i * 0.64;
    card(s, 0.5, y, 6.3, 0.54, i % 2 ? C.background2 : C.accent5, "rule " + (i + 1));
    s.addImage({ data: DR.shield, x: 0.68, y: y + 0.11, w: 0.32, h: 0.32, altText: "rule" });
    s.addText(r, { x: 1.15, y, w: 5.5, h: 0.54, fontSize: 16, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  card(s, 7.0, 1.25, 2.5, 3.1, C.accent3, "rules task");
  s.addText("Which rule is the most important? Why? Can you add one more rule?", { x: 7.15, y: 1.35, w: 2.2, h: 2.9, fontSize: 16, bold: true, color: C.text1, align: "center", valign: "middle", margin: 0, isTextBox: true });
  say(s, "I think the most important rule is … because …");

  // 17 would you rather
  s = addRound("Would you rather…?", "7", "Think and speak");
  const wyr = [
    "…get your pizza delivered by a drone or by a person?",
    "…fly a drone over the sea or over the mountains?",
    "…have a drone that films you or a drone that does your shopping?",
    "…be a drone pilot or a real plane pilot?",
  ];
  wyr.forEach((q, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.5 + col * 4.6, y = 1.3 + row * 1.55;
    card(s, x, y, 4.4, 1.38, i === 1 || i === 2 ? C.background2 : C.accent5, "wyr " + (i + 1));
    s.addImage({ data: DR.drone, x: x + 0.25, y: y + 0.44, w: 0.5, h: 0.5, altText: "drone" });
    s.addText(q, { x: x + 0.95, y, w: 3.3, h: 1.38, fontSize: 16, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  say(s, "I'd rather … because …");

  // 18 discussion
  s = addRound("Let's talk", "8", "Think and speak");
  const disc = [
    "Should drones deliver food in our city? Why? Why not?",
    "Would you like to work as a drone pilot? Why?",
    "Which job can a drone do better than a person?",
    "Which job can a person do better than a drone?",
    "How will drones be used in 20 years?",
    "Should children be allowed to fly drones?",
  ];
  disc.forEach((q, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = 0.5 + col * 4.6, y = 1.25 + row * 1.05;
    card(s, x, y, 4.4, 0.88, row % 2 ? C.background2 : C.accent5, "disc " + (i + 1));
    s.addText(q, { x: x + 0.25, y, w: 3.95, h: 0.88, fontSize: 15, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  say(s, "In my opinion …   ·   I think …   ·   I'm not sure, but …");

  // 19 creative task
  pres.addSection({ title: "Create" });
  s = addRound("Design your own drone", "9", "Create");
  const steps = [[DR.bulb, "Name", "Give your drone a cool name."], [DR.box, "Job", "What is it used for?"], [DR.cam, "Parts", "What has it got?"], [DR.talk, "Who", "Who does it help?"]];
  steps.forEach(([img, h, t], i) => {
    const x = 0.5 + i * 2.3;
    card(s, x, 1.3, 2.1, 2.2, i % 2 ? C.background2 : C.accent5, "step " + h);
    s.addShape(pres.shapes.OVAL, { x: x + 0.7, y: 1.5, w: 0.7, h: 0.7, fill: { color: C.background1 }, line: { color: C.background1, width: 0 }, objectName: "step icon " + h });
    s.addImage({ data: img, x: x + 0.85, y: 1.65, w: 0.4, h: 0.4, altText: h });
    s.addText(h, { x: x + 0.1, y: 2.3, w: 1.9, h: 0.45, fontSize: 18, bold: true, color: C.text1, align: "center", margin: 0, isTextBox: true });
    s.addText(t, { x: x + 0.15, y: 2.75, w: 1.8, h: 0.7, fontSize: 14, color: C.text1, align: "center", valign: "top", margin: 0, isTextBox: true });
  });
  s.addText("Notebook: write 5–7 sentences about your drone and draw it. Present it in our next lesson!", { x: 0.5, y: 3.7, w: 9.0, h: 0.6, fontSize: 16, bold: true, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  say(s, "It is called …   ·   It is used to …   ·   It is controlled by …   ·   It can …");

  // 20 example
  s = addRound("Example", "9", "Create");
  card(s, 0.5, 1.25, 6.2, 3.1, C.accent5, "example text");
  s.addText([
    { text: "My drone is called SkyHelper.", options: { breakLine: true } },
    { text: "It is used to deliver medicine to old people in villages.", options: { breakLine: true } },
    { text: "It has got six propellers, a big battery and a camera.", options: { breakLine: true } },
    { text: "It is controlled by a computer, so it can fly at night.", options: { breakLine: true } },
    { text: "I think it is a great idea because it helps people quickly.", options: {} },
  ], { x: 0.75, y: 1.4, w: 5.8, h: 2.85, fontSize: 16, color: C.text1, valign: "top", margin: 0, paraSpaceAfter: 6, isTextBox: true });
  s.addShape(pres.shapes.OVAL, { x: 7.1, y: 1.45, w: 2.2, h: 2.2, fill: { color: C.background2 }, line: { color: C.background2, width: 0 }, objectName: "example drone circle" });
  s.addImage({ data: DR.drone, x: 7.6, y: 1.95, w: 1.2, h: 1.2, altText: "drone" });
  say(s, "Now it's your turn!");

  // 21 end
  pres.addSection({ title: "End" });
  s = pres.addSlide({ masterName: "COVER", sectionTitle: "End" });
  s.addText("Great job, pilots!", { placeholder: "title" });
  s.addText("Today I can talk about drones, use new words and the passive: Parcels are delivered by drones.", { placeholder: "body" });
  s.addShape(pres.shapes.OVAL, { x: 6.9, y: 1.2, w: 2.5, h: 2.5, fill: { color: C.accent3 }, line: { color: "C99A2E", width: 2 }, objectName: "coin" });
  s.addImage({ data: DR.droneW, x: 7.4, y: 1.7, w: 1.5, h: 1.5, altText: "drone" });

  // 22-31 feedback
  pres.addSection({ title: "Quiz answers" });
  const why = [
    "A drone has no pilot on board. It is controlled from the ground.",
    "Propellers turn very fast and lift the drone into the air.",
    "Passive: parcels are delivered (are + past participle).",
    "To rescue = to save someone from danger.",
    "Pilots must keep the drone where they can see it.",
  ];
  Q.forEach((_, qi) => {
    let f = addRound("Correct!", "✓", "Quiz answers");
    card(f, 0.5, 1.3, 9.0, 2.6, C.accent2, "correct card");
    f.addImage({ data: DR.ok, x: 0.9, y: 2.05, w: 1.1, h: 1.1, altText: "correct" });
    f.addText([{ text: "Well done!", options: { bold: true, fontSize: 26, breakLine: true } }, { text: why[qi], options: { fontSize: 18 } }], { x: 2.3, y: 1.4, w: 7.0, h: 2.4, color: C.text1, valign: "middle", margin: 0, isTextBox: true, paraSpaceAfter: 6 });
    const nextT = qi < 4 ? N.q[qi + 1] : N.afterQuiz;
    f.addText([{ text: qi < 4 ? "Next question  →" : "Finish the quiz  →", options: { hyperlink: { slide: nextT, tooltip: "Next" } } }], { x: 3.5, y: 4.2, w: 3.0, h: 0.55, shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.12, fill: { color: C.accent3 }, fontSize: 16, bold: true, color: C.text1, align: "center", valign: "middle", margin: 0, objectName: "next button" });

    f = addRound("Not quite…", "✗", "Quiz answers");
    card(f, 0.5, 1.3, 9.0, 2.6, C.accent5, "wrong card");
    f.addImage({ data: DR.no, x: 0.9, y: 2.05, w: 1.1, h: 1.1, altText: "wrong" });
    f.addText([{ text: "Not quite. Try again!", options: { bold: true, fontSize: 26, breakLine: true } }, { text: "Look at the words on slides 4 and 5 and the texts on slides 6 and 7.", options: { fontSize: 18 } }], { x: 2.3, y: 1.4, w: 7.0, h: 2.4, color: C.text1, valign: "middle", margin: 0, isTextBox: true, paraSpaceAfter: 6 });
    f.addText([{ text: "←  Back to question " + (qi + 1), options: { hyperlink: { slide: N.q[qi], tooltip: "Back" } } }], { x: 3.5, y: 4.2, w: 3.0, h: 0.55, shape: pres.shapes.ROUNDED_RECTANGLE, rectRadius: 0.12, fill: { color: C.accent3 }, fontSize: 16, bold: true, color: C.text1, align: "center", valign: "middle", margin: 0, objectName: "back button" });
  });

  // 32 answer key
  s = addRound("Answer key", "✓", "Quiz answers");
  const keyRows = [
    "Slide 6: 1 a person on the ground (or a computer) · 2 four · 3 20 to 40 minutes",
    "Quiz: 1 A · 2 B · 3 C · 4 A · 5 B",
  ];
  keyRows.forEach((k, i) => {
    card(s, 0.5, 1.3 + i * 1.0, 9.0, 0.8, i ? C.background2 : C.accent5, "key " + (i + 1));
    s.addText(k, { x: 0.75, y: 1.3 + i * 1.0, w: 8.5, h: 0.8, fontSize: 17, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  });
  say(s, "Check your notebook answers here.", 3.5);

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
