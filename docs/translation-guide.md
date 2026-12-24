# Cyber Knight (PC Engine) — translation guide

You translate script files `script/gNN.jp.txt` into `script/gNN.en.txt` (same directory).
Work only on the group numbers you were assigned. Do not touch any other file.

## File format

`gNN.jp.txt` holds entries:

```
@16:21
J <1a 51><10 30>｢ﾁｷｭｳﾆ ﾆﾀ ﾜｸｾｲﾃﾞｽ｡ﾀｲｷﾉ<03>ｾｲﾌﾞﾝﾊ ...｣<08>
```

Write `gNN.en.txt` with, for **every entry whose J line is not empty**:

```
@16:21
E <1a 51>{<10 30>: A planet much like Earth. The air is oxygen and nitrogen, breathable.}<08>
```

(Only the `@` line and the `E` line. Entries with an empty J line may be omitted.)

The text is half-width katakana (JIS X 0201). A backslash `\` toggles between hiragana
(default) and katakana display — it carries no meaning for you except that words between
backslashes are katakana (loanwords / proper names). `;` is an ellipsis dot (`;;;;` = "....").
`｢ ｣` are quote brackets, `､ ｡` comma / period, `･` middle dot.

## Control codes `<..>`

Codes are hex bytes in angle brackets. **Copy every code into the E line unchanged, in the
same order and at the equivalent place in the sentence**, with these exceptions:

* `<03>` and `<02>` are line breaks. Inside ordinary prose, DROP them (the build tool
  re-wraps text automatically). Keep a `<03>` only where a hard line break is really wanted
  (lists, tables, one item per line).
* `\` toggles are dropped (English is plain ASCII).

Meaning of the common codes (for understanding context):

| code | meaning |
|---|---|
| `<1a NN>` `<19 NN>` | open / switch to dialogue window NN |
| `<1b NN>` | close NN windows |
| `<10 NN>` | prints a NAME (speaker). 28 = the player (Commander), 29 Klein, 2a Kiri, 2b Shine, 2c Vind, 2d Nijina, 30 MICA (ship computer). Other values: see `script/g01.en.txt` (NN is hex; the entry number there is decimal). `<10 ff>`, `<10 00>`… = a name chosen at run time |
| `<0f>` | prints an enemy/item name chosen at run time |
| `<08>` | wait for button |
| `<0c>` | clear the window (new page) |
| `<04 NN>` `<1c NN>` | pause |
| `<06 NN>` `<05 NN>` | sound effect / music |
| `<07 NN>` | text speed |
| `<18 a b c>` | prints a number |
| `<13 a b>` `<14 a b>` | prints another string |
| `<0b x y>` `<0d n>` `<0e n>` `<09 n>` | cursor positioning (absolute / relative x / relative y / tab) |
| `<11 NN>` | display mode |
| `<1d ...>` | a label drawn with tall kanji tiles (see table below) |

## Flow blocks `{ ... }`

Wrap every run of prose / speech in braces. The build tool word-wraps the content of a
brace block to the window width. Everything outside braces is emitted literally.

* Put the speaker code inside the block, followed by `: ` — `{<10 2a>: Let's go down and see.}`
  The Japanese `｢` `｣` brackets are dropped when a speaker name precedes them.
  For speech with no `<10 ..>` speaker code (radio voices etc.) use plain double quotes
  inside the block: `{"Somebody help us!"}`.
* A block ends where the page ends (before `<08>`, `<0c>`, `<1a ..>`, `<19 ..>`, `<1b ..>`, `<1c ..>`, or end of string).
  Pause / sound / speed codes that occur in the middle of a sentence stay inside the block
  at the equivalent position.
* A new page after `<0c>` starts a new block: `{<10 30>: text}<08><0c>{<10 30>: more text}<08>`
* Do not nest braces. Do not put `<0c>`, `<1a>`, `<19>`, `<1b>`, `<08>` inside braces.
* Text that is positioned with `<0b>`/`<0d>`/`<0e>`/`<09>` codes (menus, tables, effects such as
  `A51-23X<0d f9>`) stays OUTSIDE braces, codes kept exactly.
* Length: translate naturally and completely; a page that gets too long is split
  automatically. Still, prefer concise phrasing (a line is 26 characters wide).

## Style

* Natural, fluent English; this is a serious space-opera SF RPG (group SNE, 1990) with some
  humour. Keep each character's voice (see below). Do not censor, do not embellish.
* **No Japanese honorifics** (-san, -kun, -sama, -dono…): drop them.
* Allowed characters ONLY: `A-Z a-z 0-9` space and `! ? . , ' " - : ( ) / + * = % & #`.
  No other symbols (no `;` `~` `_` `@` `[` `]` `<` `>` outside codes, no accented letters,
  no curly quotes, no ellipsis character — write `...`).
* Units / numbers as in the original. `ﾟC` → write `C` (e.g. `1000 C`).
* Dialects: the Traders (ﾄﾚｰﾀﾞｰ) speak Kansai merchant dialect → render as breezy,
  folksy salesman talk. The Gordic (ｺﾞｰﾃﾞｨｸ) speak Kyushu dialect ("～ﾊﾞｲ", "～ｼﾞｬ")
  → gruff rustic warriors. Robots/Berserkers: cold, terse, capitals not required.

## Glossary (use exactly these spellings)

People: Commander = the player (ｺﾏﾝﾀﾞｰ); crew: Klein (ｸﾚｲﾝ, pilot/soldier, male, rough and
cheerful), Kiri (ｷﾘ, female), Shine (ｼｬｲﾝ, scientist, polite, analytical), Vind (ｳﾞｨﾝﾄﾞ,
mechanic/engineer), Nijina (ﾆｼﾞｰﾅ, female doctor); MICA = ship's computer (polite, female voice).
Captain (ｷｬﾌﾟﾃﾝ) = the dead former captain.

Ship & tech: Swordfish (ｿｰﾄﾞﾌｨｯｼｭ, the player's starship); Module (ﾓｼﾞｭｰﾙ, the combat
mechs — "Battle Module"); Jump / Jump Drive / Jump Generator / jump miss (ｼﾞｬﾝﾌﾟ･ﾐｽ =
"misjump"); Monopole Coil; Clone / Clone Code (save system: dead crew are re-cloned);
LP, EP stay as is; Lab, Medical, Lounge, Hangar, Bridge (ship rooms).
Weapon types: Impact, Laser, Beam, Heat. Field (defensive field), Option.

Factions / names: Berserker(s) (ﾊﾞｰｻｰｶｰ, hostile machine race); Berserker Queen;
Mentana (ﾒﾝﾀｰﾅ, ancient godlike being / black hole); Farworld (ﾌｧｰﾜｰﾙﾄﾞ, human colony);
Europa (ﾕｰﾛﾊﾟ, old emigrant ship); Trader(s) (ﾄﾚｰﾀﾞｰ, merchant race, planet Larven ﾗｰﾌﾞﾝ);
Gordic (ｺﾞｰﾃﾞｨｸ, warrior race); Seekran (ｼｰｸﾗﾝ); Galaisian (ｶﾞﾗｲｼｱﾝ) of planet Galais;
Slaure (ｽﾗｳﾚ); Pyroworm (ﾊﾟｲﾛﾜｰﾑ); Black Globe (ﾌﾞﾗｯｸ･ｸﾞﾛｰﾌﾞ); Black Cube (ｸﾛｲ ｷｭｰﾌﾞ);
G-Wave (Gｳｪｰﾌﾞ) communicator; Monument (ﾓﾆｭﾒﾝﾄ); Red Crystal; Disintegrator;
Star systems & planets: see `script/g01.en.txt` entries 131–175 (e.g. Oribo system,
planet Quasi (ｸｱｼﾞ), Seloid system, Kugel, Xanter, Jance …). Earth = ﾁｷｭｳ, the galaxy = ｷﾞﾝｶﾞｹｲ.
Other katakana names not listed: romanize sensibly and consistently (check with grep
whether another file you own already used the name).

## Tall-label table (`<1d ...>` sequences)

Replace a whole `<1d ...>` code by the plain English word (the label then occupies one row
instead of two — that is expected). The full list of byte sequences is in `dump/seq1d.txt`
(index + bytes); meanings by index:

00 Stats Setup, 01 STR (体力), 02 INT (知力), 03 AGI (すばやさ), 04 Name Entry, 05 Name, 06 Character,
07 Repair, 08 Heal, 09 Career, 10 Sex, 11 Class, 12 Skill Rank, 13 Weapon, 14 Field,
15 Option, 16 Code, 17 Rex, 18 Winner, 19 Sheriff, 20 Titan, 21 Saurus, 22 Fight, 23 Flee,
24 Attack, 25 Defend, 26 Equip, 27 Shoulder, 28 Arm, 29 Leg, 30 Lab, 31 Medical,
32 Lounge, 33 Hangar, 34 Bridge, 35 Survey, 36 Land, 37 S-Jump, 38 L-Jump, 39 Move,
40 Liftoff, 41 Analyze, 42 Clone Code, 43 Data, 44 Party, 45 Weapons, 46 Module,
47 Sortie, 48 Atk Type, 49 EP, 50 Pocket Size, 51 Armor, 52 Evade, 53 Melee

## Checking your work

Run from the `work` directory:

```
python3 check.py NN [NN ...]
```

It must end with `PROBLEMS: 0` for your groups (it checks that codes match, braces are
balanced and only allowed characters are used). Fix everything it reports.
Do not run any other script. Do not edit `*.jp.txt`.

## Worked examples

```
@16:22
J <1b 01><1a 4e><10 2d>｢ﾐﾄﾞﾘﾉﾎｼ;;;;ｳﾂｸｼｲﾜ｣<08><1a 52><10 29>｢ｺﾉﾎｼﾆ \ｴｲﾘｱﾝ\ｶﾞ ｲﾙｯﾃﾉ<03>ｶｲ?｣<08>
E <1b 01><1a 4e>{<10 2d>: A green world... it's beautiful.}<08><1a 52>{<10 29>: So there are aliens on this planet?}<08>

@16:26  (pause code inside a sentence)
J <1b 00><1a 55><10 2a>｢ｿｳﾀﾞﾜ!<04 3c><03>ｱﾉ ｷｮｳｼﾞｭｶﾞ ｲｯﾃｲﾀﾃﾞｼｮｳ｡｣<08>
E <1b 00><1a 55>{<10 2a>: That's it!<04 3c> Remember what the professor said?}<08>

@16:43  (speech without a speaker code)
J <1a 49>｢ﾀﾞﾚｶ ﾀｽｹﾃｵｸﾝﾅﾊﾚ! \ﾊﾞｰｻｰｶｰ\ﾆ<02> ｵｿﾜﾚﾃ ﾆｯﾁﾓｻｯﾁﾓ ｲｶﾝﾉﾔ!｣<08>
E <1a 49>{"Somebody help us! The Berserkers got us pinned down good!"}<08>

@16:40  (hard line breaks for a table)
J ...｣<03> ｼﾞｭｳﾘｮｸ ;;; 3･3G<03> ｷｵﾝ ;;;;;; 300Cﾟｲｼﾞｮｳ<08>
E ...}<03>{Gravity ..... 3.3G<03>Temp ........ 300 C+}<08>
```
