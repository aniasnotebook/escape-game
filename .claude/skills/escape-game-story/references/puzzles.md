# Building the puzzles

## The shape

```
start ─ first room (4 to 6 things to look at)
          ├─ thread A ─┐
          ├─ thread B ─┼─ the reveal: what we believed is false ─ second room
          └─ thread C ─┘                      ├─ thread D ─┐
                                              └─ thread E ─┴─ the lost thing, found ─ the accusation
```

- Two or three threads are always open, so that several people have something to do. Never one single line of locks.
- 45 to 60 minutes for four people, about 12 to 15 real puzzles. Two easy ones first, to teach the gestures.
- New buttons (bag, machine, notebook) appear when the story needs them. The first use of each is easy.
- Object numbers and place numbers add up. Keep a table of all sums. Make three wrong sums tempting, and give each a funny trap card.
- Numbers come from the world: a shelf and a count, a clock's hands, a plate that swung round. Often the next number is not printed anywhere.

Measure it: `node tests/open.js` plays 300 random ways and says how often two or more things can be solved at once. Under 40 % means a queue, and a group with nothing to do.

- **Three supports for every conclusion**, on different trails. If one sentence gives the whole thing away, lock it until the others are in hand.
- **Being wrong for a good reason costs nothing.** Trying the right idea too early gets a line that says what is missing (`early`). Only blind guessing costs time, and only from the third try.
- **A false trail stays inside a puzzle** and ends with a reason or a laugh. No trap card that merely says no.
- **The ending cannot be guessed.** Ask for several things together, and proof by card numbers; say how many are wrong, never which.
- **Few hidden numbers** (three at most). Reviewers dislike them more than anything else in this kind of game.

## A good puzzle

Ask of each one:

1. **Is there a moment?** The second where it clicks. If players only carry out an instruction, it is a chore.
2. **Is it fair?** Everything needed is in play, and nothing outside knowledge is required. No spelling, no geography, no arithmetic beyond adding minutes.
3. **Is there exactly one answer?** Try to defend another one. If you can, change the puzzle or the wording.
4. **Do two cards have to meet?** The better puzzles need a detail from another card, or its back.
5. **Would the culprit have done this?**
6. **Is it told in the picture?** Prefer something seen to something read.

## What blind players punished

- **The culprit was known after five minutes.** Everyone must have been able to do it until late. The detail that settles it comes in the last quarter, and needs two cards.
- **A lock without a reason.** Say in the story why this code is this number: a rule of the house, a superstition, an habit.
- **A clue that contradicts another**: a car in a snowed-in yard, a register inside the sealed room, a morning seen through dark windows. Write the hour, the weather, the light and the place of every person in one table before writing any card.
- **Objects in the bag that do nothing.** Draw only what can be used.
- **One card, one step, one number.** Chains like that are errands. At least four puzzles must need two cards lying side by side.
- **A machine that solves itself**: snapping pieces, a single button. The player must be able to be wrong, and to see why.
- **Things to count that overlap in the picture.** Leave air around each one.

- **"I passed it by luck."** Trying four doors one by one is not a puzzle. Give the wrong doors a cost and the right one a reason.
- **A printed number that spoils the reasoning.** If the next number is written on the picture, nobody thinks. Let players compute it.
- **The same trick in two adventures.** See `docs/riddles.md`: read it before inventing, add your lines when done.

## Where a new way to play can come from

Take one, and build the whole adventure on it. Do not sprinkle a bit of each.

- **A clock that moves** when players act: they must be in the right place at the right minute. (train)
- **People who can be questioned** by showing them an object, and sentences that contradict each other. (manor)
- **An object to dismantle**, layer after layer, that remembers how it was done. (London)
- **A place that changes** between two visits: what moved, and who moved it.
- **Two halves of a conversation**: each half is on another card, or in another player's hands.
- **A building to understand**: which wall is thicker, which window has no room behind it.
- **A shop, a workshop, a kitchen to run**: orders, weights, the one parcel that was never ordered.
- **Repairing**: each mended thing opens the next room.
- **The deck itself**: order of the cards, backs that join, a card that must be turned upside down.

## Difficulty

Rate every puzzle 1 to 5 and look at the row: 1 2 2 3 2 4 3 3 4 2 5 3 is a good evening. After a hard one, a present. The last step before the accusation is short.
