# The story file

One file: `src/stories/<number>-<name>.js`, starting with `STORIES.<key>={`. The key is one or two letters, never changed afterwards: saved games use it. Copy the shape of an existing file. All texts are pairs: `['English','Français']`.

## The story

| field | meaning |
|---|---|
| `name`, `when`, `pitch` | shown on the home page. The pitch ends on the question that makes people press Open |
| `theme` | `{e: accent, d: dark background, d2: lighter dark}`. A new trio for every story |
| `poster` | the poster on the home page: `{bg:'#c22f25',ink:'#fff',at:'50% 48%'}`: paper colour, letter colour, which part of the cover shows. A paper colour no other adventure has |
| `when`, `way` | one short line each, both languages: place and year; the way to play in three words |
| `back`, `table`, `cover` | picture names: card back, table top, home picture |
| `cast` | `['cast_x', N]`, a strip of N squares showing the belongings of N people (never faces) |
| `glass`, `lens` | name of the viewing glass, and its effect: `amber`, `blue` or `red` (red hides everything red). A new effect is a CSS rule `.lens.<name> .tint` |
| `bagName`, `bag` | the bag picture and its items: `{lens:1}` for the glass, `{n:9}` an object that adds 9, `later:1` when it is won during the game |
| `found` | for `tests/logic.js`: numbers players work out, and the card(s) that give them, `{19:29, 92:[35,10]}` |
| `cards` | the deck, by number. 1 is the opening card, 10 the first room, 70 the ending |

## A card

| field | meaning |
|---|---|
| `t` | `start`, `place` (room or discovery), `obj` (gold circle), `use` (blue square: add an object here), `gear` (has a machine), `doc` (paper to read), `no` (trap; three wrong cards in two minutes cost one minute), `end` |
| `img` | picture name. `paper:1` for a sheet of paper instead |
| `n`, `x` | name and text. `x2` replaces the text once the machine is solved |
| `need` | what must have happened before the card can be turned: card numbers, `'bag'`, `'done32'` (machine of card 32 solved). A card taken too early goes back. **Every card except 1 and 10 needs this**, or a lucky guess breaks the story |
| `out` | cards it sends to the discard, shown crossed out. Never discard a card whose text or picture is still useful for the final proof |
| `tags`, `hid` | numbers visible in the picture; small numbers hidden in it. Their places come from the drawing (`tag('7', point)`) or from `pos:{7:[x%, y%]}` |
| `glow` | what only the glass shows: `['book', key]`, `['print', key, dx, dy]`, `['num', key, dx, dy, 21]`. `key` is a position name of the picture |
| `labs` | small labels painted on the picture, `{position: text}` |
| `back` | handwriting on the back of the card. A sentence, or a small SVG |
| `over`, `os` | writing laid on the picture, and its place as CSS |
| `img2` | picture shown once the machine is solved |
| `dark:1` | a dark picture that lights up when the machine is solved |
| `doc`, `cls` | HTML of a paper; `cls` picks the look: `wire` telegram, `rail` timetable, `seal` official record, `bill` poster (a line with `<i class="redx"></i>` is painted over in red until the red glass is held on it), `cast` list of people made with `who('cast_x',N,i,name,text)`, `pict` with a picture `pic` |
| `h` | hints: `[[1, 2, solution], [1, 2, solution]]`. Hint 1 says where to look, hint 2 how to think, 3 is the full answer with the number of the next card |

Also:

| field | meaning |
|---|---|
| `early` | what the app says when a card is found by reasoning but the story is not there yet: the card goes back, free of charge. It must sound like "not yet", never like "wrong idea". The app says by itself when that card can be taken |
| `imgL:['x19','x19f']` | another picture per language, when lettering is painted in it |
| `[[94\|sentence]]` | in a text: a sentence with a number, which the notebook keeps |
| `act:['Fold the letter','Plier la lettre']` | what the button that opens the machine says: name the gesture |
| `mach.after:[50]` | the machine is only suggested once these cards have been seen |
| `pos:{17:[37,62]}` | place of a number in %, when it hides something in the picture |
| `cls:'… roomy'` | larger writing for a paper with few words |
| `<br>` in `end` | cuts the last text into paragraphs |
| `overlay`, `mach` | the machine opened on the card |
| `lay`, `bare` | full HTML of the text on the drawing: `<h4>` title, `<h6>` job, `<h5>` label, `<i class="nn">` narration; `bare:1` for a paper or a machine (no plate behind the text). Takes the place of `x` |
| `pap` | with `doc`: a paper with its own drawing and its own rules in the look's style sheet |
| `cc`, `raw`, `note` | extra class on the card; small HTML laid on the drawing (a door number); a handwritten remark under a letter |
| story `look:'manor'` | the cards get their own frame and floor, written in `src/manor.css` for `body[data-look=manor]` only |

## Machines

`mach:{k:'name', …, win:[en,fr], go:n}`: `win` is said on success, `go` offers the next card, `why:[[a, b, [en,fr]], …]` gives a reason when `a` was done before `b`.

Shared by all: `code`, `dials`. Everything else belongs to one adventure and is **not reused**: `src/moves.js` and `src/patrol.js` (train: `patrol`, `shunt`, `plan`), `src/lamps.js` (London: `strip`, `rub`, `gears`, `tint`, `sight`, `blink`, `pipes`, `fit`, `turns`, `fold`), the manor's `seats` and `grille` in `src/app.js`. Read them as examples.

A new adventure brings its own file `src/<name>.js`, added to the list in `build.py`:

- `MA.x={html(d,m){…}, ok(d,m){…}, bind(d){…}}` draws the machine in its window and decides;
- `OV.x=…` draws one that lies on the card itself, `DO.x=…` adds a tap action;
- words go in `TXT`, always `['English','Français']`;
- keep the state in `d` while it is open, or in `S().m[d.n]` when it must be saved;
- it works with a finger, a mouse and the keyboard, and is drawn like the cards: thick ink outline, flat colour;
- a program in `tests/machines.js` or `tests/logic.js` must prove that it has exactly one answer.

## The ending (card 70)

`q` holds three or four questions. They are choices: `{q, o:[…], a:index}`. The last one is the proof: `{q, pr:[six card numbers], a:'38,97'}`, the two numbers in rising order. The game counts right answers but does not say which are wrong. `end` is the final text.
