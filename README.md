# Cyber Knight (PC Engine): English translation

Unofficial English fan translation of **Cyber Knight** (サイバーナイト, PC Engine HuCard, Tonkin House / Group SNE,
1990): the English text and the tools that build the patch.

![The opening credits, the intro, the bridge, the hangar and a battle, in English](docs/img/gameplay.gif)

| | |
|---|---|
| ![Title menu](docs/img/title.png) | ![Opening credits](docs/img/credits.png) |
| ![Intro](docs/img/intro.png) | ![Captain's log](docs/img/narration.png) |
| ![Bridge](docs/img/bridge.png) | ![Hangar](docs/img/hangar.png) |
| ![Battle](docs/img/battle.png) | ![Status](docs/img/status.png) |

**Trailer:** [youtu.be/TpXuGF9H1i8](https://youtu.be/TpXuGF9H1i8)

**Just want to play?** Download the patch from [Releases](../../releases) and follow its README. This repository
holds no game data: you need your own dump of the Japanese HuCard.

**Found a bug?** [Report it](../../issues/new): untranslated text, typos, overflow, crashes.

All the text is in English, but the game has **not been played from start to finish**: the opening, name entry,
the ship's rooms and menus, the landing on the first planet, the field menus and a full battle were checked in an
emulator, the rest by tools.

## Translation status

| Part | Status |
|---|---|
| Dialogue and narration (1,574 strings) | English; only the opening hours were seen on screen |
| Menus, status, hangar, battle and system messages | English |
| Enemy, weapon, item, planet and module names | English |
| Opening credits (two kanji tile screens) | Redrawn in English |
| Kanji menu labels (tall tiles) | Replaced with English text |
| Weapon info panel labels (tile maps) | English |
| Name entry | Alphabet only, names up to 6 letters (was 4) |
| Ending narration | English, not seen on screen |
| Ending staff roll, title logo | Already in Latin letters in the original |
| "号" on the three medical pods | Left as is: part of the background picture |

Honorifics are dropped. Names and terms are in `docs/translation-guide.md`.

## Known issues

- Dialogue is printed single-spaced in the original windows, so the letters are small.
- Weapon and field names are cut to 10 letters ("LaserRifle", "Plas Rifle", "Disintegr."), enemy names to 12.
- Battle orders read "Atk / Def / Opt / Fld". The battle side panel shows name, LP and EP, not the module name.
- The module screen's tab bar uses 5-letter forms ("Winnr", "Shrff", "Saurs").
- Two long words run 1 to 3 letters past a narrow window ("Symbol-like", "intelligence.").
- Lines with special effects (text that overwrites itself, flashes or wobbles) were laid out by cell count and
  not seen on screen.
- Clone-code and save screens, the Lounge, towns and shops were not opened in the emulator.

## Patching

Apply the IPS patch from the release to the Japanese ROM, without a copier header:

| File | Size | SHA-1 |
|---|---|---|
| Cyber Knight (Japan).pce | 524,288 | 3a860735700dcf7b5dfd83e63b2a50c715abccb5 |
| patched (v1.0) | 1,048,576 | 0108432ec1ff0d0136c567087e303fedda79a29e |

The patch expands the ROM to 1 MB. Tested in MAME 0.289. Start from a cold boot: savestates made on the Japanese
ROM keep the old text.

## What's here

| Path | What it is |
|---|---|
| `script/gNN.en.txt` | The English text, one file per text group, keyed by string number. Translation fixes go here. |
| `docs/translation-guide.md` | File format, control codes, names, terms and style rules. |
| `tools/extract.py` | Dumps the Japanese strings from your ROM to `script/gNN.jp.txt` (not kept in this repository). |
| `tools/build.py` | Builds the patched ROM: `fmt.py` wraps the text, `patches.py` patches the engine, font, name entry, windows and panels, `credits.py` redraws the opening credits. |
| `tools/sys_tr.py`, `tools/mk_sys.py` | Source of the menu, battle, name and narration groups (0, 2, 3, 4, 6, 7). |
| `tools/check.py` | Compares the control codes of each English string with the original. |
| `tools/emu.sh`, `tools/emu.lua`, `tools/seq.lua` | Headless MAME harness used for the checks. |
| `tools/release.sh`, `tools/ips.py` | Make the IPS patch. |

## Building from source

Needs Python 3 (with Pillow for the contact sheets only) and the original ROM as `orig.pce` in this folder.

    python3 tools/extract.py     # -> script/gNN.jp.txt
    python3 tools/build.py       # -> cyberknight_en.pce
    tools/release.sh 1.0         # -> release/

## Credits

- Hacking, translation and testing: Second Save.
- Made with extensive AI assistance (Anthropic's Claude) for reverse engineering, tools, translation and review.
  Corrections are very welcome.

If you enjoy it: [ko-fi.com/second_save](https://ko-fi.com/second_save)

*Cyber Knight* belongs to Group SNE, Tonkin House and its other rights holders. This is an unofficial,
non-commercial fan work, not affiliated with or endorsed by them. No pre-patched ROMs, please.

## Licence

Tools and docs: MIT (see LICENSE). The game itself is not included.
