**English** · [Русский ниже](#русский)

A test build for NVIDIA cards with 8 GB. Tested on an RTX 4060 8 GB + Ryzen 5 7500F, 32 GB.

### New in 0.11

- **One known crash is taken away.** When an entry of the runner's own lists held garbage where a
  pointer to a card resource should be, the runner used it and ended with `exception 0xc0000005`
  (seen after nine minutes of play, and in two test runs). Now such an entry is left out and an
  `ERROR` line with the values around it goes to the log. Where the garbage comes from is not known,
  so the game can still close for other reasons: save often.
- **The runner and this archive are built by GitHub Actions** from this tag
  (`.github/workflows/runner.yml`), not on the author's PC. This exact file has not been played
  yet; the same code, built on 29 November, ran the test scenes at the same speed.
- Frame rate, launch settings and the shader cache are those of 0.10: shaders need not be
  prepared again.

### What you get (real frames, no frame generation, the dock scene; measured on 0.10)

| Launch | Frames a second |
|---|---|
| `Играть.cmd` (Play) — DLSS balanced | **23.7-24.9** |
| `Играть (чётче).cmd` (Play, sharper) — DLSS quality | 22.5-23.9 |
| no DLSS | 19.0-20.5 |
| `Играть (генерация кадров).cmd` (Play, frame generation) | 21.6 real, 43 on screen |

### How to run it

The easy way is **LinkoArts Launcher** (the release named so on this page): it downloads this
build, checks it and starts it.

By hand:

1. Unpack all of `LinkoArts-build.zip` into the game's folder, next to `Game`.
2. Once: `Подготовка шейдеров (один раз).cmd` (Prepare shaders). Not needed after 0.9 or 0.10.
3. Optional, once: `Скачать DLSS (один раз).cmd` (Download DLSS).
4. `Играть.cmd` (Play).

The English how-to is [linkoarts/HOW-TO-RUN.en.md](https://github.com/linkoovosh/LinkoArts-build/blob/main/linkoarts/HOW-TO-RUN.en.md); the manual inside the archive is in Russian.

The archive contains no game files and no NVIDIA files. The runner `runner\LinkoArts-VI.exe` is built from this repository's source at this tag (base commit `63b902f` plus the local changes); the file is not signed.

---

## Русский

Тестовый билд для видеокарт NVIDIA с 8 ГБ. Проверен на RTX 4060 8 ГБ + Ryzen 5 7500F, 32 ГБ.

### Что нового в 0.11

- **Убран один известный вылет.** Когда в списках раннера на месте указателя на ресурс видеокарты
  оказывался мусор, раннер использовал такую запись и закрывался с `exception 0xc0000005` (так
  закончилась игра на девятой минуте и два проверочных прогона). Теперь запись пропускается, а в
  журнал идёт строка `ERROR` с соседними значениями. Откуда берётся мусор, не установлено, так что
  игра по-прежнему может закрыться по другим причинам: сохраняйтесь чаще.
- **Раннер и этот архив собраны GitHub Actions** из этого тега (`.github/workflows/runner.yml`),
  а не на ПК автора. Именно этот файл игрой ещё не проверен; тот же код в сборке от 29 ноября
  прошёл проверочные сцены с той же скоростью.
- Кадры, настройки запуска и кэш шейдеров — как в 0.10: готовить шейдеры заново не нужно.

### Что получается (настоящие кадры, без генерации, сцена у причала; замер на 0.10)

| Запуск | Кадров в секунду |
|---|---|
| `Играть.cmd` — DLSS «баланс» | **23,7–24,9** |
| `Играть (чётче).cmd` — DLSS «качество» | 22,5–23,9 |
| без DLSS | 19,0–20,5 |
| `Играть (генерация кадров).cmd` | 21,6 настоящих, 43 на экране |

### Как запустить

Проще всего через **LinkoArts Launcher** (релиз с таким названием на этой странице): он сам
скачает этот билд, проверит и запустит.

Вручную:

1. Распакуйте `LinkoArts-build.zip` целиком в папку игры, рядом с папкой `Game`.
2. Один раз: «Подготовка шейдеров (один раз).cmd». После 0.9 и 0.10 не нужно.
3. По желанию один раз: «Скачать DLSS (один раз).cmd».
4. «Играть.cmd».

Подробности — в `README.md` и `КАК ЗАПУСТИТЬ.txt` внутри архива.

В архиве нет файлов игры и файлов NVIDIA. Раннер `runner\LinkoArts-VI.exe` собран из исходников этого репозитория по этому тегу (коммит основы `63b902f` + местные правки); файл не подписан.
