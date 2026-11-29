# LinkoArts build — how to run it

[Русская инструкция](КАК%20ЗАПУСТИТЬ.txt) · [Полное руководство (русский)](README.md)

Test build 0.11 for NVIDIA cards with 8 GB of video memory. This is a runner (a compatibility
layer) that starts your own copy of the game. The game itself is not in the archive.

The start files have Russian names; this page says which is which. The messages the scripts
print are in Russian too.

## What you need

- Windows 10 or 11, 64-bit; 32 GB of RAM; the game on an SSD.
- An NVIDIA RTX card with a current driver (the settings were measured on an RTX 4060 8 GB and a
  Ryzen 5 7500F). Other cards may work but were not tested.
- The game's folder with the file `Game\game_scarlett_master.exe`.

## Steps

1. Unpack the **whole** archive. The easiest place for the `LinkoArts-build` folder is the game's
   folder, next to `Game`:

   ```
   ...\<game folder>\Game\game_scarlett_master.exe
   ...\<game folder>\LinkoArts-build\Играть.cmd
   ```

   The game is then found automatically. If it lies elsewhere, open `game-path.txt` in Notepad
   and add one line with the full path to `game_scarlett_master.exe`.

2. **Once**, double-click `Подготовка шейдеров (один раз).cmd` (Prepare shaders, once).
   It takes 2-5 minutes with the processor fully loaded. A normal end is a green line and, above
   it, `25756 shaders in the cache, 229 do not translate` (229 is as it should be).
   Repeat it only after the runner (`runner\LinkoArts-VI.exe`) is replaced by a build with
   another shader translator; 0.11 and 0.10 use the same cache as 0.9.

3. **Once, optional:** `Скачать DLSS (один раз).cmd` (Download DLSS, once) — about 70 MB of
   libraries from NVIDIA's GitHub. With DLSS the game is 4 frames a second faster; it works
   without it as well.

4. Start `Играть.cmd` (Play). Close the browser and other heavy programs first: the game needs
   about 24 GB of memory and the whole card. The runner presses the A button on the start screen
   by itself in the first half minute.

## The start files

| File | Meaning | What it does |
|---|---|---|
| `Играть.cmd` | Play | DLSS balanced (a 1114x626 frame built up to 1920x1080) |
| `Играть (чётче).cmd` | Play, sharper | DLSS quality (1280x720) |
| `Играть (быстрее).cmd` | Play, faster | DLSS performance (960x540) |
| `Играть (макс. скорость).cmd` | Play, top speed | DLSS balanced without sun shadows at middle distance: 1.5-2 frames faster |
| `Играть (генерация кадров).cmd` | Play, frame generation | DLSS frame generation on from the start (RTX 40 and later) |
| `Подготовка шейдеров (один раз).cmd` | Prepare shaders, once | translates the game's shaders into the cache |
| `Скачать DLSS (один раз).cmd` | Download DLSS, once | fetches NVIDIA's libraries |

`Играть.cmd -Dry` starts nothing and prints what it found and what it would run with.
`Играть.cmd -Dlss off` runs without DLSS.

## Controls (no gamepad needed)

| Keys | Action |
|---|---|
| `W A S D` | move |
| mouse (click in the window first; `F2` lets the mouse go), or `I J K L` | camera |
| left / right mouse button, or `C` / `Z` | right / left trigger |
| `Enter` or `Shift` | A |
| `Backspace` or `R` | B |
| `X` or `Space` | X |
| `Y` or `F` | Y |
| `Q` / `E` | bumpers |
| `Ctrl` / `H` | stick clicks |
| arrows | D-pad |
| `Esc` | menu |
| `Tab` | view |
| `F1` | settings menu |
| `F3` | panel with the frame rate |
| `F5` / `F6` / `F7` | frame generation off / x2 / more (where it was started ready) |

## What to expect

- The first 10-20 seconds after the world loads run at a few frames a second: the driver is
  making pipelines. It passes by itself. The very first launch takes longer than the others.
- After that, on an RTX 4060 8 GB at the dock with DLSS: 23.7-24.9 frames a second. These are
  real frames, without generation. In heavy places (vegetation, the city) 16-18.
- The card's memory is nearly full (6.4-6.8 of 7 GB): close a browser playing video and a
  Discord stream, or expect stutter.
- Windows may ask about an unknown publisher at the first start: the file is not signed.
- Frame generation works only while the game's window is active, and only from about 12-13 real
  frames a second up; below that NVIDIA's library resets it and shows none of its frames.
- It is a test build: the game can close by itself (`exception 0xc0000005` in the log). Save
  often. 0.11 takes away one known cause of that; others may remain.

## If something goes wrong

- **"Игра не найдена"** (the game was not found): put the folder next to `Game`, or write the
  path into `game-path.txt`.
- **A black screen or missing objects for the first minutes:** the shader cache is empty; run
  the shader preparation (step 2).
- **Very few frames from the start:** something else is using the card or the memory. Close the
  browser, Discord streaming, recording software.
- The log of the last run is `%TEMP%\victory-nvidia.log`. Attach it when you report a problem.
