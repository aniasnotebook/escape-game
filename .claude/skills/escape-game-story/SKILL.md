---
name: escape-game-story
description: Build a new Unlock-style detective adventure (deck of numbered cards, puzzles, inked pictures, English and French) for the family escape game app in this repository, from the first idea to a tested, playable game. Use when someone asks for a new story, case, episode, chapter or adventure, wants more puzzles or pictures, or wants an existing story changed.
---

# Build a new adventure

The family plays around one screen: they search a deck of numbered cards, put clues together, work small machines and reach an ending. An adventure is one file in `src/stories/`, about 35 to 45 pictures in `img/`, one file of its own machines in `src/`, and one list of moves in `tests/play.js`. The app in `src/app.js` already knows how to play it.

The bar: strangers would pay for it. A story that merely works is a draft.

## House rules

They come from the family. They are never up for debate inside a story, in any language, word, label, sound or picture.

- Investigations in the spirit of Agatha Christie, Arsène Lupin, Poirot or Sherlock. **Never a murder.**
- **No magic, sorcery or occult, and nothing that looks like it.** Every surprise has an everyday cause. In pictures: no eyes, crosses (two ribbons on a box lid are a cross), faces, stars, circles of signs, glass balls, flasks, cauldrons, candles in a ring.
- **No music**, instrument, tune or bell, not even a shape that looks like one (a pan can look like a banjo).
- **No alcohol, tobacco, gambling or pork**, and nothing like them: no bottles that could be read as wine, no cards for play.
- **No romance.** Friendship, a best friend, family nobody knew of.
- **No drawings of living things**: no faces, no human-looking figures, no animals, no plants. A person is shown by their belongings only.
- **Halal does not mean childish.** The intrigue and the difficulty are for adults.
- Pictures look **drawn by hand**, never AI-made, never darkened, never cracked or worn. See `references/pictures.md`.
- The deck is visible in the app. **Nothing to print.**
- English and French, both written as if they were the original.
- Never copy a published game's story or the way one of its puzzles works.
- **Do not spoil, and be brief.** The person asking will play. In chat, talk about setting and look only; keep messages short; never show a picture that gives a clue.

## Every adventure is a different game

The family once said of three finished games: "I couldn't tell you which card is from which game." So:

- Choose **one way to play** that no other adventure has, before the story. Taken so far (`docs/three-games.md`): the manor is *words and logic* (question guests, catch two sentences that cannot both be true); the train is *movement and timing* (routes, disguises as keys, a clock that moves); London is *hands and eyes* (take things apart, gears, shadow, coloured light, a map).
- A tool, a lock, a kind of riddle or a kind of ending belongs to **one** adventure. `docs/riddles.md` lists every riddle in one line each. A new riddle that reads like one of those lines is not new.
- The poster line (`tagline`) sells the mystery, like the line on a film poster: short, a situation or a question, no spoiler. Never the kind of puzzle ("Words and logic" was turned down: it means nothing to a player).
- Its own look: wallpaper, floor, three colours, card back, table. Test: cover the number and ask which game the card is from.
- Its own feeling: defend someone, outwit everyone, find someone. Next ones could be: protect, repair, race, understand a place, keep a promise.
- No picture is used twice, unless the riddle is the difference between the two.

## The order of work

Write the plan in `docs/<name>-plan.md`, then follow it step by step. Do not jump between story, pictures and app.

1. **Concept.** Three pitches of two or three sentences: place, period, what is wrong, the way to play. No solution. Let the family choose.
2. **The truth first**, in ten lines: who, how, when, why, before any puzzle. Then a table of hour, weather, light and place for every person.
3. **The puzzle graph**, and one page in `docs/blueprints-spoilers.md`: the truth, each conclusion the players must reach, and at least three supports for it on different cards. `references/puzzles.md`, and `docs/research-design.md` for where these rules come from.
4. **The story file** in both languages, in `src/drafts/`, with placeholder pictures. `references/story-format.md`. Drafts replace the story with the same first number only when `DRAFT=1` is set, so the app stays playable meanwhile.
5. **`node tests/logic.js <key>`, `node tests/open.js` and `node tests/play.js`** until clean, in both languages. Then **two rounds of new players on these placeholder pictures**. Professional makers draw last, after the culprit, the clues and the locks have stopped moving; we once drew first, and paid for it by drawing three times.
6. **Show the look**: one room and two objects beside approved cards, and wait for a yes.
7. **Draw everything**, quick drafts first, each one looked at beside the approved chest (`img/p20.jpg`) and the cards of the other games.
8. **The eight checks** in `docs/checks.md`, results in `docs/checks-<name>.md`.
9. **New players**, at least two rounds. `references/testing.md`. This is the step that makes the game good.
10. **Hand over**: move the draft to `src/stories/`, `python3 build.py`, commit, push. The home page finds the new story by itself.

## What makes a case good

- **The puzzles tell the story.** A lock is there because someone needed it. If a puzzle could move to another story unchanged, it is filler.
- **Ask why the theft matters.** Nobody cares about a diamond; they care about the maid who is blamed for it.
- **The best clue is seen early and understood late.** The first card should mean something else at the end.
- **Everybody hides something, and only one of them hides this.** Innocent secrets come from pride, loyalty, shame, friendship.
- **Vary the gesture.** Never the same action twice in a row.
- **Be kind at the end.** The last text is warm, short, and ties up the smallest loose thread.

## Writing

Short sentences. Concrete nouns. One idea per card, about 330 characters at most: the text sits on a small card and is read aloud. A card sets a scene or makes players look at the picture; it never explains the puzzle. Dry humour is welcome, above all on trap cards.

French is not a translation. Rewrite the sentence, use French typography (`« »`, `l’`, a space before `? ! : ;`), and check that every puzzle still works in it: letters, clock habits, east and west, double meanings.

## The practice case

The app itself (posters, floor, pop-ups, buttons) is in `ui/src/`; `docs/app-spec.md` says how it must behave and `docs/app-look.md` how it looks. A new adventure changes nothing there. A new machine is checked on every kind of screen with `node tests/machs.js 360 640 fr`, `844 390` and `1366 768`: look at the picture it writes. Then `node tests/devices.js` and `node tests/touch.js`.

`src/stories/0-practice.js` teaches the app. Its `guide(s,V,D,g)` returns what to touch next and one short sentence. Something new in the app gets a step there too; `node tests/play.js en 390 844 p` touches whatever the guide points at.
