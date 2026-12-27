# Testing

## By machine

```bash
python3 build.py
node tests/logic.js x                    # the story on paper
node tests/rules.js                      # app rules, then text that does not fit, on every card
node tests/finish.js                     # finished cases, reload
node tests/play.js en 390 844 x          # start to finish, phone
node tests/play.js fr 360 780 x
node tests/play.js en 1200 800 x         # computer
```

Add the story's moves to `R` in `tests/play.js`. Then look at the pictures in `tests/shots/`: every card, both languages.

With a draft, build a copy first: `DRAFT=1 python3 build.py` in a copy of the folder, then the tests there with `DRAFT=1`. A plain build and a draft build in the same folder overwrite each other.

## By players who do not know the answers

The author cannot judge a puzzle. The brief that worked best is in `player-brief.md`; give each player a scratch folder of their own. Send agents that have **not** seen the files. Give each one:

- its own play station: `node tests/station.js 8801 en` opens the game and lets the player act with `tests/hand.sh 8801 tap X Y`, `drag X1 Y1 X2 Y2`, `scroll X Y DY`, `shot`. They only see screenshots, like a real player;
- a strict rule: do not open the repository, the page source or the saved game;
- the order to play honestly: think aloud, note the first idea at each card, use a hint only when truly stuck, and write down when and why;
- reference pictures of real games if you have them, to compare.

Ask for: solved or not, time, every hint used, wrong turns; per puzzle, fun from 1 to 10 and whether it felt fair; what was guessed instead of understood; story, visuals, writing and "would you pay for this?" from 1 to 10; the three worst things.

Give each round a frozen copy of the game, so that your repairs do not change it under the players' hands.

Run at least three rounds with **new** players each time. Mix the languages and the screen sizes. After each round fix the worst things first, run the machine tests again, then send the next players.

Stop when, in one round, every story is finished by every player without the solution button (one use at most), no puzzle scores under 7 for fun, no one found a second valid answer, and story, puzzles and visuals each average 8 or more. If you stop earlier, say so and say what is still weak.

**What agents cannot tell you.** They find dead ends, second answers, unreadable text and contradictions. They do not get bored, do not laugh, and do not argue about who holds the phone. Their scores compare one version with the next, nothing more. Before calling an adventure finished, let three or four people play it who have not seen it, say nothing, and note where they go quiet, where they laugh, and where they pick up another phone. Write every score in `docs/scores.md`.

**Read a stuck player's story backwards.** The usual cause is a refusal that sounds like "wrong idea" when it means "too early". The second is a text that says one thing and a picture that shows another.
