# The story file

One file: `src/stories/<number>-<name>.js`, starting with `STORIES.<key>={`. The key is one or two letters, never changed afterwards: saved games use it. Copy the shape of an existing file. All texts are pairs: `['English','Français']`.

## The story

| field | meaning |
|---|---|
| `name`, `when`, `pitch` | shown on the home page. The pitch ends on the question that makes people press Open |
| `theme` | `{e: accent, d: dark background, d2: lighter dark}`. A new trio for every story |
| `back`, `table`, `cover` | picture names: card back, table top, home picture |
| `cast` | `['cast_x', N]`, the strip of N portraits |
| `glass`, `lens` | name of the viewing glass, and its effect: `amber`, `blue` or `red` (red hides everything red). A new effect is a CSS rule `.lens.<name> .tint` |
| `bagName`, `bag` | the bag picture and its items: `{lens:1}` for the glass, `{n:9}` an object that adds 9, `later:1` when it is won during the game |
| `found` | for `tests/logic.js`: numbers players work out, and the card(s) that give them, `{19:29, 92:[35,10]}` |
| `cards` | the deck, by number. 1 is the opening card, 10 the first room, 70 the ending |

## A card

| field | meaning |
|---|---|
| `t` | `start`, `place` (room or discovery), `obj` (gold circle), `use` (blue diamond: add an object here), `gear` (has a machine), `doc` (paper to read), `no` (trap, costs two minutes), `end` |
| `img` | picture name. `paper:1` for a sheet of paper instead |
| `n`, `x` | name and text. `x2` replaces the text once the machine is solved |
| `need` | what must have happened before the card can be turned: card numbers, `'bag'`, `'done32'` (machine of card 32 solved). A card taken too early goes back and costs 30 seconds. **Every card except 1 and 10 needs this**, or a lucky guess breaks the story |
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

## Machines (`mach`)

`win` is the text on success; `go` offers the next card; `bag` adds an object with that number to the bag.

| `k` | the player | data |
|---|---|---|
| `code` | sets four wheels | `a:'3524'`, `sep:1` for a time |
| `dials` | turns three rings of words | `o:` the words, `a:[i,j,k]`, `s:` start |
| `books` | presses the true items in order | `b:[[description, sunAngle, shadow], …]` or `[description, '<svg…>']`, `a:` order |
| `plates` | slides and turns one glass plate over another until a number appears | `a:'58'`, card has `overlay:'plates'` |
| `strips` | puts a torn page back together; a pale number appears | card has `overlay:'torn', torn:{n, h, rows}` |
| `wheel` | sets a cipher wheel | `code:[[TEXT, shift],[TEXTE, shift]]`, card has `overlay:'cipher'` |
| `pipes` | turns pipes until the gas flows | nothing, or `path` and `rot` for a new layout. `shadow:'42'` adds a second half: slide the lamp until the shadow draws that number |
| `fold` | chooses two of three folds, so that the letter says something else | `rows:` four columns of words per language, `a:[1,3]` the right folds; every other pair of folds must read as nonsense or as innocent. Card has `overlay:'fold'` |
| `seats` | places people round a table from what they said | `behind:` what stands behind each chair, clockwise, `names:`, `a:` index of the name on each chair. Card has `overlay:'seats'`. Check on paper that only one seating works |

`overlay:'ticket', tick:{n:'40', t:[…]}` is a punched ticket whose true holes only show through the glass.

**Every new story brings at least one new machine.** Add an entry to `MA` in `src/app.js`: `html(d, m)` draws it, `ok(d, m)` or `bind(d)` decides. Keep the state in `d` while it is open, or in `S().m[d.n]` when it must be saved. It must work with a finger, a mouse and the keyboard, and be drawn like the cards: thick ink outline, flat colour.

## The ending (card 70)

`q` holds three or four questions. They are choices: `{q, o:[…], a:index}`. The last one is the proof: `{q, pr:[six card numbers], a:'38,97'}`, the two numbers in rising order. The game counts right answers but does not say which are wrong. `end` is the final text.
