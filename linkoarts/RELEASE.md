**English** · [Русский ниже](#русский)

A test build for NVIDIA cards with 8 GB.

> **0.12 is the first build on a new base. Before this release it was only started briefly on one
> PC (RTX 4060 8 GB): it starts, and nothing more is known.** No frame rate was measured and no
> long play was made on it.
> If it does not start or runs worse for you, build 0.11 is on this page too: its shader cache is
> left untouched.

### New in 0.12

- **New base: VIctory-NVIDIA v2026.11.29.05** (commit `41adb551`), about 1,700 of its authors'
  changes past the base of builds 0.9-0.11. Among them: work on the speed of the runner's own
  processor side (write tracking, small copies, texture checks), the F1 menu with key bindings
  and "SAVE AND CLOSE GAME", foliage and start-up fixes.
- **Frame rate is not measured.** The numbers of 0.10 / 0.11 (23.7-24.9 at the dock on an RTX 4060)
  do not carry over; an earlier state of this base measured slower than 0.10 on the same PC.
- **Controls are the base's own now**: native mouse and keyboard (WASD, mouse buttons to fire and
  aim, Space / Enter, R, Q / E, Shift, Ctrl), keys can be changed in F1. The layout of builds
  0.2-0.11 is gone. F9 frees the mouse.
- **Shaders have to be prepared again** (`Подготовка шейдеров (один раз).cmd`, or the launcher's
  button): the base translates them differently, and the build keeps its cache in a folder of its
  own, `cache-victory-nvidia-b3`.
- **Frame generation keys**: F5 off, F6 on (x2). F7 is the base's own key on this base; more than
  two frames (RTX 50) is chosen in F1.
- The guard of 0.11 against the `0xc0000005` crash on a damaged entry is carried over.
- Launch settings are those of 0.10 / 0.11, found on the old base and not tried on this one.

### How to run it

The easy way is **LinkoArts Launcher** (the release named so on this page): it downloads this
build, checks it and starts it.

By hand:

1. Unpack all of `LinkoArts-build.zip` into the game's folder, next to `Game`.
2. Once: `Подготовка шейдеров (один раз).cmd` (Prepare shaders). **Needed again after 0.9-0.11.**
3. Optional, once: `Скачать DLSS (один раз).cmd` (Download DLSS).
4. `Играть.cmd` (Play).

The English how-to is [linkoarts/HOW-TO-RUN.en.md](https://github.com/linkoovosh/LinkoArts-build/blob/main/linkoarts/HOW-TO-RUN.en.md); the manual inside the archive is in Russian.

The archive contains no game files and no NVIDIA files. The runner `runner\LinkoArts-VI.exe` is built from this repository's source at this tag (base commit `41adb551` plus the local changes); the file is not signed.

---

## Русский

Тестовый билд для видеокарт NVIDIA с 8 ГБ.

> **0.12 — первый билд на новой основе. До выпуска он только коротко запущен на одном ПК
> (RTX 4060 8 ГБ): запускается, и больше о нём ничего не известно.** Скорость не замерялась, долгой
> игры на нём не было. Если он не запустится или окажется хуже,
> билд 0.11 лежит на этой же странице: его кэш шейдеров этот билд не трогает.

### Что нового в 0.12

- **Новая основа: VIctory-NVIDIA v2026.11.29.05** (коммит `41adb551`), примерно на 1 700 правок её
  авторов новее основы билдов 0.9–0.11. Среди них: ускорение процессорной части самого раннера
  (слежение за записью в память, мелкие копии, проверка текстур), меню F1 с назначением клавиш и
  строкой «SAVE AND CLOSE GAME», исправления листвы и запуска.
- **Скорость не замерена.** Цифры 0.10 / 0.11 (23,7–24,9 у причала на RTX 4060) сюда не
  переносятся; более ранняя версия этой основы на том же ПК была медленнее 0.10.
- **Управление теперь самой основы**: родные мышь и клавиатура (WASD, кнопки мыши — огонь и
  прицел, пробел / Enter, R, Q / E, Shift, Ctrl), клавиши меняются в F1. Раскладки билдов
  0.2–0.11 больше нет. Мышь отпускает F9.
- **Шейдеры нужно подготовить заново** («Подготовка шейдеров (один раз).cmd» или кнопка в
  запускателе): основа переводит их иначе, и кэш этого билда лежит в своей папке,
  `cache-victory-nvidia-b3`.
- **Клавиши генерации кадров**: F5 — выключить, F6 — включить (×2). F7 на этой основе занята ею
  самой; больше двух кадров (RTX 50) выбирается в F1.
- Защита билда 0.11 от вылета `0xc0000005` на повреждённой записи перенесена.
- Настройки запуска — те же, что в 0.10 / 0.11: найдены на прежней основе, на этой не проверялись.

### Как запустить

Проще всего через **LinkoArts Launcher** (релиз с таким названием на этой странице): он сам
скачает этот билд, проверит и запустит.

Вручную:

1. Распакуйте `LinkoArts-build.zip` целиком в папку игры, рядом с папкой `Game`.
2. Один раз: «Подготовка шейдеров (один раз).cmd». **После 0.9–0.11 нужно заново.**
3. По желанию один раз: «Скачать DLSS (один раз).cmd».
4. «Играть.cmd».

Подробности — в `README.md` и `КАК ЗАПУСТИТЬ.txt` внутри архива.

В архиве нет файлов игры и файлов NVIDIA. Раннер `runner\LinkoArts-VI.exe` собран из исходников этого репозитория по этому тегу (коммит основы `41adb551` + местные правки); файл не подписан.
