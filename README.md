<img src="icons/icon-512.png" width="96" alt="Escapade, a letter d shaped like a door left ajar">

# Escapade

Escape games for the family, played together around one screen: a deck of numbered cards, objects to combine, small machines, hints and a clock. In English or French. Nothing to print, no account, no adverts, and it works without a connection.

![The Escapade home page, with its shelf of adventures](docs/guide/home.jpg)

| Adventure | Where | How it plays |
|---|---|---|
| Everyone against Lucie | A snowed-in manor, Normandy, 1912 | Words and logic: listen, and catch the sentence that cannot be true |
| Mr Tomorrow | The Night Express, 1932 | Moves and timing: tunnels, lanterns, wagons and costumes |
| The Croft lamps | London, 1895 | Hands and eyes: take things apart, look through them, light them |

For 1 to 6 players, from about 12 years old, up to 60 minutes each. A tablet or a computer is best with a group; a phone works too.

> **No spoilers, please.** The solutions are in `src/`, `docs/` and `tests/`. If you want to play, stop at "Make more adventures".

## Start

**1. Open it.** Once GitHub Pages is on (Settings → Pages → Deploy from a branch → `main`, `/ (root)`), the game is at `https://aniasnotebook.github.io/escape-game/`.

**2. Keep it on your phone or tablet.** Touch **Install the app** on the first screen.

| Device | If nothing happens |
|---|---|
| iPhone, iPad | in Safari: Share button, then *Add to Home Screen* |
| Android | browser menu, then *Install app* |
| Computer | the install icon at the end of the address bar |

After the first visit it also plays without a connection. It remembers where you stopped, on that device.

**3. Play the practice case first.** *The attic trunk* takes five minutes, and the game points at what to touch.

## How to play

![An open card and the table, with what each button does](docs/guide/play.jpg)

You start from one card. Every card you find leads to others, until the end.

| To do this | Touch |
|---|---|
| Take a card | its number in a picture. Or **Deck**, then the number you have worked out |
| Use an object | **Deck**: add its number (gold circle) to the number of what you use it on (blue diamond), and take that card |
| Look closer | the magnifier under the card, then drag |
| See the back of a card | **Turn over** |
| Open a lock or a mechanism | **Machine**, on cards with a green cog |
| Change clothes, in the train | **Outfits** |
| Read again what was said or found | **Notebook** |
| Get help | **Hint**: a first one, a second one, then the solution |

Three things worth knowing:

- Some numbers are never shown. They are counted, calculated, read on a map or worked out from what people say.
- Crossed-out numbers at the top of a card go away: you will not need them any more.
- A red cross is a wrong turn. It costs a little time, never the game.

## Make more adventures

Open this repository in Claude Code and ask for a new adventure, for example "a new story in a theatre". The skill in `.claude/skills/escape-game-story/` holds the whole method: the house rules, how to find a way to play that no other adventure has, the story format, how the pictures are drawn, and how strangers test it before the family plays.

| Folder | What |
|---|---|
| `src/` | the app (`app.js`, `home.css`), the look of the cards (`style.css`), one file per story, the machines |
| `img/` | the pictures of the cards |
| `studio/` | draws the pictures: scenes built in 3D, then inked and coloured |
| `tests/` | checks each story on paper, plays it from start to finish, and opens it to testers |
| `docs/` | plans and checks of each story (spoilers) |
| `build.py` | writes `index.html`, `game.js`, `style.css` and `sw.js` from `src/` |

After any change in `src/` or `img/`:

```bash
python3 build.py
```

To try it on a computer:

```bash
python3 -m http.server 8000
```

then open `http://localhost:8000`.

## Credits

3D models and textures: [Poly Haven](https://polyhaven.com), CC0. Fonts: Archivo, Bitter, Caveat, Dela Gothic One, Manrope, Playfair Display and Special Elite (Open Font License / Apache). Stories, puzzles and pictures were made for this game.
