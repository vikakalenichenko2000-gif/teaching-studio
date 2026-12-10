# Anfisa's Beehive Adventure — Beehive Starter: Hello, Unit 1–2 (Pre-A1)

Інтерактивна піксельна гра для Анфіси (5 років, індивідуально, ще не читає). Перший урок за новим підручником **Beehive Starter**, с. 5–23.

- **Відкрити:** https://claude.ai/artifact/1eeYkwYb7NeV7qyJQvBysX (або `index.html` у браузері).
- **Пам'ятка для батьків:** `parents-memo.png` (також останній екран гри).
- **Картинки:** `img/` — власні SVG (зошит, парта, полиця, дошка, лялька, баночки з фарбою), Twemoji (CC BY 4.0) та піксельні картинки з гри «I can dance!». Картинок із підручника немає.
- **Перезібрати картинки:** `python3 source/build_assets.py --assets <папка з node_modules/@twemoji/svg>`.

## 13 світів (40 екранів)
| Світ | Сторінки | Що робимо | Треки |
|---|---|---|---|
| 1 ABC | с. 5 | ABC-пісенька (натисни літеру); числа 1–10 на прапорцях, COUNT! | 003, 004 |
| 2 School | с. 6–7 | bag, book, notebook, ruler, crayon, pencil; 2× Odd one out; хованки Where's my…? / Here it is! / Thanks! | 005, 006 |
| 3 It's a… | с. 8–9 | It's a…; «Що за віконцем?» (What is it?); гра «Пари» | 007–010 |
| 4 Class | с. 10 | desk, chair, board, bookshelf; What's missing? (Close your eyes!) | 011, 012 |
| 5 1 2 3 | с. 11 | числа 1–3, лічилка, How many? ×2 | 013, 014 |
| 6 Story | с. 12–13 | «Teacher's helper»: хто вчитель?; відео; Be helpful — прибери в рюкзак | 015 |
| 7 A B C | с. 14–15 | Aa apple/ant, Bb boat/butterfly, Cc crab/caterpillar; знайди A і a; B чи C? ×2 | 016–019 |
| 8 Colours | с. 16 | red, orange, yellow, green, blue, purple; «Лопни кульку» (Touch…); улюблений колір | 020–022 |
| 9 What colour? | с. 17 | What colour is it? It's…; пісенька; «Розфарбуй» (кулька, змій, зірка, рибка) | 023–026 |
| 10 More colours | с. 18 | black, white, pink, brown; Where's the black cat / white rabbit / pink bird / brown bear? | 027, 028 |
| 11 4 5 6 | с. 19 | числа 4–6 на кульках, How many? ×2 | 029, 030 |
| 12 Story | с. 20–21 | хамелеони; відео; «Де хамелеон?» | 031 |
| 13 Dd | с. 22–23 | Dd doll/dinosaur; знайди D і d | 032, 033 |

Потім — «YOU WIN!» і пам'ятка для батьків. За кожну гру +1 Lingo Coin; на карті пройдені світи з ✓.

## Керування
- ◀ ▶ або стрілки клавіатури; будиночок у кутку — до карти.
- «Нотатки вчителя» — що робити на екрані (українською); «Підказки» вмикає/вимикає рядок-підказку внизу.
- Натиснута картинка озвучується приємним жіночим англійським голосом браузера (якщо такий є на пристрої).

## Аудіо й відео
**Стан на 2026-12-10:** додано треки **006, 007, 008, 009, 010** (Unit 1) і обидва відео (YouTube): v1 «Teacher's helper» — https://www.youtube.com/watch?v=bVlnxsLK0e8, v2 «What's your favourite colour?» — https://www.youtube.com/watch?v=0Nf6JiIangM. Ще чекаємо: 003–005, 011–033.
mp3 лежать в опублікованому артефакті й локально в `audio/`, але **не в GitHub** (авторське право, як і PDF підручників — див. `.gitignore`).

- **Аудіо:** покласти mp3 у папку `audio/` з назвами `003.mp3` … `033.mp3` (номер треку з підручника) і перепублікувати. Поки файлу немає, кнопка ▶ показує «Трек NNN ще не додано».
- **Відео (2):** у `index.html` у рядку `const VIDEOS=…` вписати `src`: файл (`video/story1.mp4`) — грає прямо на екрані; посилання `https://…` — відкривається в новій вкладці. `v1` — «Teacher's helper», `v2` — «What's your favourite colour?».

⚠️ Чи проходять великі відео через публікацію артефакту — не перевірено; якщо ні, використаємо посилання.
