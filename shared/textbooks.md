# Підручники

| Підручник | Клас / рівень | Файл (у `textbooks/` на комп'ютері) | Нумерація сторінок | Примітки |
|---|---|---|---|---|
| Beehive 3 (Oxford University Press) | група Beehive 3 (~3 клас, A1) | архів у викладачки (SB, WB, TB, аудіо); у хмарі — лише надіслані сторінки | ❓ | SB — **американська** англійська (mall, movie theater, recreation center, college); WB — **британська** (shopping centre, cinema, sports centre, university). Unit 2 «In the City»: SB с.18–21, WB с.16–19; аудіо SB 027–034. |

«Нумерація сторінок»: номер у підручнику часто не збігається з номером сторінки PDF. Зазначте зсув (наприклад, «PDF = друкована + 2»), щоб я відкривав правильні сторінки.
| Go Getter 4 (Pearson) | ❓ клас (A2+) | у викладачки; у хмарі — надіслані сторінки | ❓ | Unit 1, урок 1.5 Reading «Teenage fashions» (с.17): hippies, punks, skaters; Vocabulary Hairstyles; аудіо 1.24, 1.25. Урок у ReadyTo вже є (lid=1538561). |
| Round-Up 1 (Pearson) | група Round-Up 1 (A1) | у `textbooks/` на комп'ютері викладачки; у хмарі — надіслані сторінки | ❓ | Unit 6 «There is / There are»: діалог-картинка, таблиця (affirmative/negative/interrogative), вправа 1 (circle There is/There are, аудіо 23–24). |

## Полиця «Мої підручники» в Claude (головна)
- **Справжня полиця (створена раніше в сесії «Пам'ять в Teaching Studio»):** https://claude.ai/artifact/LE8xMdWZ5Fj1C9awxJSp2j — закріплена в бічній панелі. Поділена за підручниками: Prepare 5, Prepare 6, Round Up 1, Go Get 4, Gateway 3, Gateway 4, Beehive 3, Beehive Starter, Smart Junior 4, Anfisa (EN/UA), «Школа», «Розподілити».
- Дані: колекція `books` (id підручника, клас, рівень, **rules** — правила стилю для кожного підручника, читати перед роботою!) і `items` (book, kind: interactive/slides/pdf/image/file/doc, title, desc, url, order, date). Нові матеріали — додавати в `items` з потрібним `book`; PDF — завантажити як asset (Artifact publish asset:true) і вказати `/_blob/<id>`.
- Папки учнів (поле `group` у `books`): «Заняття з Анфісою» (Українська, Англійська) і «Заняття з Катею» (2026-12-03): Smart Junior 4 (`katya-smart-junior-4`) + Round Up 1 (`katya-round-up-1`). Це окремі полиці Каті, не групові Smart Junior 4 / Round Up 1; матеріали Каті додавати з `book` = id її полиці.
- Prepare 6 = рівень A2 (6 клас, учениця 12 років, любить K-pop) — НЕ B2. Round Up 1 = 3 клас, стиль «Obby Quest» (Sam, Max, Mia, Anna, Tom, робопес Pixel).
- ⚠️ 2026-12-01 я помилково створив другу полицю https://claude.ai/artifact/5YUH5K3aHQZpCunVqJBXFa (порожня, з посиланнями) — відкріплена; видалити лише з дозволу викладачки.
- Джерело моєї (зайвої) сторінки: `tools/library/textbooks-shelf.html`.
- ✅ 2026-12-09 (запит викладачки): полиця «Мої підручники» — **лише для уроків з учнями**. Матеріали для команди вчителів (навчання колег, інструкції, документи школи для команди) — НЕ на полицю, а в окрему папку **«Lingo команда»**.

## Папка «Lingo команда» в Claude (для команди вчителів)
- https://claude.ai/artifact/Nn5MEXbBo26qUgLoeJSsQn — закріплена в бічній панелі. Джерело сторінки: `starter-kit/lingo-team-folder.html`.
- Дані: колекція `items` (kind: slides / guide / doc / file, title, desc, url, date, order). Новий матеріал — додати документ у `items` (ArtifactData), сторінку перепубліковувати не треба. Писати може лише власниця/редактори (правило db: write admin).
- Зараз там: презентація «Claude у команді Lingo» (Utp1HG5yM71kkoTgDD7Sih) і «Lingo Teaching Studio: інструкція для колег» (LpzzpLT5apiPoZqtRb9cJJ, перенесено з полиці «Школа»).

## Шкільний акаунт Claude: полиці вчительок (з 2026-12-11)
- Закріплені полиці: «Підручники · Соломія», «Підручники · Віка», «Підручники · Поліна», «Підручники · Галя». Створює Claude шкільного акаунта за `5-Lingo-загальне/ЗАВДАННЯ-ШКІЛЬНИЙ-АКАУНТ.md`; посилання — у `5-Lingo-загальне/README.md`.
- Шаблон сторінки — `tools/library/teacher-shelf.html` (та сама будова, що «Мої підручники»: колекції `books`, `items`, документ `meta/hub`; писати може лише admin).
- Полиця Віки заповнюється з `tools/library/seeds/vika-books.json` (копія `books` з особистої полиці, 2026-12-11). Матеріали (`items`) не переносяться: їхні посилання відкриваються лише в особистому акаунті Віки.
- Матеріал для вчительки → запис у `items` її полиці (поле `book` = id підручника) + артефакт у її папці на сторінці Artifacts.
