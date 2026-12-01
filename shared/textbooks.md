# Підручники

| Підручник | Клас / рівень | Файл (у `textbooks/` на комп'ютері) | Нумерація сторінок | Примітки |
|---|---|---|---|---|
| Beehive 3 (Oxford University Press) | група Beehive 3 (~3 клас, A1) | архів у викладачки (SB, WB, TB, аудіо); у хмарі — лише надіслані сторінки | ❓ | SB — **американська** англійська (mall, movie theater, recreation center, college); WB — **британська** (shopping centre, cinema, sports centre, university). Unit 2 «In the City»: SB с.18–21, WB с.16–19; аудіо SB 027–034. |

«Нумерація сторінок»: номер у підручнику часто не збігається з номером сторінки PDF. Зазначте зсув (наприклад, «PDF = друкована + 2»), щоб я відкривав правильні сторінки.
| Go Getter 4 (Pearson) | ❓ клас (A2+) | у викладачки; у хмарі — надіслані сторінки | ❓ | Unit 1, урок 1.5 Reading «Teenage fashions» (с.17): hippies, punks, skaters; Vocabulary Hairstyles; аудіо 1.24, 1.25. Урок у ReadyTo вже є (lid=1538561). |
| Round-Up 1 (Pearson) | група Round-Up 1 (A1) | у `textbooks/` на комп'ютері викладачки; у хмарі — надіслані сторінки | ❓ | Unit 6 «There is / There are»: діалог-картинка, таблиця (affirmative/negative/interrogative), вправа 1 (circle There is/There are, аудіо 23–24). |

## Полиця «Мої підручники» в Claude (з 2026-12-01)
- Сторінка: https://claude.ai/artifact/5YUH5K3aHQZpCunVqJBXFa — закріплена в бічній панелі claude.ai викладачки. Вона завантажує туди PDF/фото підручників (PDF > 20 МБ сторінка ділить на частини «· с. N–M»).
- Для Claude: перед тим як просити фото сторінок, прочитай полицю: `ArtifactData list` колекції `books` (назва, група, files[{id, name, pages}]) → потрібний PDF відкрий через `Artifact read` з `path` = id файлу. Нумерація «с. N–M» у частинах — це сторінки PDF, не друковані.
- Там же колекція `links` — посилання на презентації, Grammar Show, Wordwall/ReadyTo/Baamboozle. Нові матеріали можна додавати туди (ArtifactData).
- Джерело сторінки: `tools/library/textbooks-shelf.html`.

