# Three quiet mysteries

Three detective stories for the family, played around one screen in the manner of a boxed escape game: a deck of numbered cards, objects to combine, coloured filteres, small machines, hints and a clock. In English and French. Nothing to print, no account, no adverts, works without a connection.

| Case | Where |
|---|---|
| The midnight rendezvous | A manor cut off by snow, Normandy, 31 December 1911 |
| The train sapphire | A night train stuck in the mountains, February 1932 |
| The Larch Street office | A sealed office in the London fog, November 1895 |

For 1 to 6 players, from about 10 years old, 45 to 60 minutes each. A tablet or a computer is best with a group; a phone works.

> **No spoilers, please.** The solutions are in `src/stories/` and `tests/`. If you want to play, stop reading at the next heading.

## Play

Once GitHub Pages is switched on (Settings → Pages → Deploy from a branch → `main`, `/ (root)`), the game is at `https://aniasnotebook.github.io/escape-game/`.

To keep it on a phone or tablet like an app, open that page and choose *Add to Home Screen* (iPhone, iPad: Share button; Android: browser menu). After the first visit it also plays offline. The game remembers where you stopped, on that device.

On a computer without Pages:

```bash
python3 -m http.server 8000
```

then open `http://localhost:8000`.

## How the game is played

New players start with **Learn by playing** on the first screen: a five-minute practice case in which the game points at what to touch.

| To do this | Touch |
|---|---|
| Choose a game | its picture on the first screen, after choosing 60 minutes or no time limit |
| Open a card | the card on the table. The cross closes it |
| Go from card to card | the two arrows under an open card |
| Find a new card | a number in the picture, or **Deck** and then the number you worked out |
| Use an object | add its number (gold circle) to the number of a place (blue diamond), then take that card from the deck |
| Look closer | the small magnifier on the picture, then drag |
| See the back | **Turn over** |
| Use coloured filter | its button under the card, then drag the round glass over the picture |
| Open a code or a mechanism | **Machine**, on cards with a green cog |
| Get help | **Hint**: 1, then 2, then the solution |

## Make more stories

Open this repository in Claude Code and ask for a new case, for example "a new story in a theatre". The skill in `.claude/skills/escape-game-story/` holds the method: house rules, story format, puzzle ideas, how the pictures are drawn, and how each case is tested by players who do not know the answers.

| Folder | What |
|---|---|
| `src/` | the app, the look, and one file per story |
| `studio/` | draws the pictures: 3D scenes turned into inked, flat-coloured cards |
| `tests/` | checks each story on paper, plays it from start to finish, and runs play stations for testers |
| `build.py` | writes `index.html`, `game.js`, `style.css` and `sw.js` from `src/` |

After any change in `src/` or `img/`, run `python3 build.py`.

## Credits

3D models and textures: [Poly Haven](https://polyhaven.com), CC0. Fonts: Archivo, Bitter, Caveat, Special Elite (Open Font License / Apache). Stories, puzzles and pictures were made for this game.
