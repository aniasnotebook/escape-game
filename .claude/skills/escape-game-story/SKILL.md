---
name: escape-game-story
description: Build a new Unlock-style detective story (deck of numbered cards, puzzles, inked pictures, English and French) for the family escape game in this repository, from the first idea to a tested, playable case. Use when someone asks for a new story, case, episode or chapter, wants more puzzles or pictures for the game, or wants an existing story changed.
---

# Build a new story

The family plays around one screen: they search a deck of numbered cards, add numbers, look through coloured glasses, work small machines and name the culprit. A new story is one file in `src/stories/`, about 24 pictures in `img/`, and one list of moves in `tests/play.js`. The app in `src/app.js` already knows how to play it.

The bar: strangers would pay for it. A story that merely works is a draft.

## House rules

These come from the family. They are not up for debate inside a story.

- Investigations in the spirit of Agatha Christie, Arsène Lupin, Poirot or Sherlock. **Never a murder.** Thefts, vanishings, forgeries, sealed rooms, wagers, secret kindnesses.
- **No drawings of living things**: no animals, no plants as the subject, no faces. People are allowed when needed, always faceless: seen from behind, or in silhouette.
- Pictures must **not look AI-made**. The style is ink outline, flat colour, clear objects, true perspective. See `references/pictures.md`.
- The deck is visible in the app. **Nothing to print.**
- Sound effects yes, **music no**.
- English and French, both written as if they were the original.
- Never copy a published game's story or the way one of its puzzles works. Learn how good games are built, then invent.
- **Do not spoil.** The person asking will probably play. In chat, talk about setting, mood and look; keep solutions in the files. Say so when you hand over a file that contains them.

## The order of work

Do not start drawing before the paper version holds. Pictures take hours, sentences take minutes.

1. **Agree on the concept.** Offer three pitches of two or three sentences: place, period, what vanished, why it is impossible, what makes the look different from the earlier cases. No solution. Let the family choose.
2. **Write the truth first.** Who, how, when, why, in ten lines, before any puzzle. Then the lie the culprit tells, and the single detail that breaks it. The players must be able to prove it with two cards they hold.
3. **Draw the puzzle graph.** See `references/puzzles.md`. 20 to 26 cards, 3 or 4 machines, 3 traps, one reveal in the middle that changes what players believe.
4. **Write the story file** in both languages. See `references/story-format.md`.
5. **Run `node tests/logic.js <key>`.** It finds dead ends, unreachable cards, accidental sums and missing hints. Fix until it is clean.
6. **Show the style.** Draw one room and two objects, show them, and wait for a yes before drawing the rest.
7. **Draw everything.** Quick previews of all cards first, look at every one, then full quality. See `references/pictures.md`.
8. **Test.** Machine playthrough in both languages on a phone and a desktop size, then the rounds of blind players. See `references/testing.md`. This is the step that makes the game good. Do not skip it, and do not stop after one round.
9. **Hand over.** `python3 build.py`, commit, push. GitHub Pages serves the root of the repository.

## What makes a case good

- **The puzzles tell the story.** A lock is there because someone in the story needed it. A clue is where that person would have left it. If a puzzle could move to another story unchanged, it is filler.
- **One impossible thing, one simple explanation.** The room was sealed; the witness is certain; the diamond never left. The answer should make people say "of course".
- **Everyone has a motive, one person has the opportunity.** Each suspect gets one line that looks bad and one line that clears them.
- **The best clue is seen early and understood late.** Something on the first card should mean something else at the end.
- **Vary the gesture.** Never the same action twice in a row: look, count, turn over, combine, slide, decode, listen, compare, tilt the head.
- **Be kind at the end.** The culprit had a reason. The last text is warm, short, and ties up the smallest loose thread.

## Writing

Short sentences. Concrete nouns. One idea per card, 330 characters at most, because the text sits on a small card and is read aloud. A card text sets a scene, or makes players look at the picture; it never explains how a puzzle works. Dry humour is welcome, above all on the trap cards.

French is not a translation. Rewrite the sentence, use French typography (`«  »`, `l’`, a space before `? ! : ;`), and check that every puzzle still works: letters, clock habits (15:20), east and west (E and O), words that carry a double meaning.
