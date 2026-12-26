# Plan: from 6 to 8 out of 10
No spoilers here. Second version, rebuilt on `research-design.md` (how the professionals work). The card-by-card work list is in `plan-scores-spoilers.md`: do not open it if you want to play.

## Who it is for
Brothers, sisters and cousins, young adults, three to five around one screen for an evening. They have done escape rooms or know somebody who has. They get jokes, spot a lazy clue, and are bored by anything explained twice. Not children, not grandparents.

## Where we are, and where we must get
Scores from the last players. They played before the latest changes; the tests in step 3 measure again.

| | Manor | Train | London | Goal, each game |
|---|---|---|---|---|
| Story | 8 | 7 | 7 to 8 | 8 |
| Puzzles | 6 | 7 | 6 to 7 | 8 on average, none under 7 |
| Writing | 8 | 8 | 7 to 8 | 8 |
| Pictures | 6 | 6 | 6 | 8 |
| App | 7 | 7 | 7 | 8 |
| Would pay | 6 | 6 | 6 | 8 |

**Reached** means: two rounds in a row, with new players each time, and nobody giving "would pay" less than 7.

## What holds the scores down

| Cause | What I found | Moves |
|---|---|---|
| 1. The same picture again and again | Manor: 15 of 36 pictures are an object on the same wooden table. London: 18 of 36 are an object on the same bench with a cloth. Train: 14 of 38 have the same red carpet | Pictures, would pay |
| 2. The same view, the same light | Nearly every card is seen from the same height, evenly lit. In the real game each card has its own angle, its own light and one strong colour | Pictures |
| 3. Nothing is happening | Tidy rooms, objects lying still. The real game shows action. We draw no people, so the objects must tell what just happened | Pictures, story |
| 4. Puzzles solved in one look | Players marked 5 in the manor, 4 on the train and 2 in London as the easiest level | Puzzles, would pay |
| 5. Texts that give the answer | The sentence says what to think, so nobody has the pleasure of finding it | Puzzles, writing |
| 6. One person plays, the others watch | Measured: two or more things to solve at once in 81% of the manor, 15% of London and **never on the train** | Fun, would pay |
| 7. We drew before the puzzles were proven | Professionals test an ugly paper version first and draw last. Unlock! tested one adventure 27 times and even changed the culprit | Everything |
| 8. The machines look like another game | Flat icons beside inked cards | Pictures, app |

## The work

### A. Pictures: 6 to 8 (the biggest job)
1. **One place, one card.** Every object moves to where the story puts it: a stair, a window sill, a coat pocket, the snow, an open drawer. No setting more than three times in a game.
2. **Five kinds of view**, shared out in each game: very close, from above, from low down, through something (a door ajar, a window), and a wide room. Never the same twice in a row.
3. **One light and one strong colour for each card**: fire, moon on snow, a lamp in a corridor, grey morning. Always bright enough to see every detail.
4. **Something just happened**: a chair knocked back, steam on a cup, wet footprints, a curtain still moving.
5. **The machines are drawn like the cards**, and match the card they come from.
6. **Same standard as before**: the approved chest. Same make of objects, fine details, nothing worn or cracked. Each card is compared with it, one by one, and with the number hidden you must still know which game it is.
7. **You see samples first**: three cards for each game, beside the approved ones. The rest waits for your yes.

### B. Puzzles: 6 to 8
1. **At most two warm-ups in each game**, at the start. Everything else needs two steps: find something, then use it with something else.
2. **At least three "aha" moments in each game**: a card you have had for twenty minutes suddenly means something else. Reviewers praise this most in the real games.
3. **Hard, never unfair.** Everything needed is on the table. The usual complaint about the real games is a jump that no clue prepares. So each puzzle has a clue that proves the answer, and one tempting wrong answer that a careful player can rule out.
4. **Three acts, and two or three trails at once in each.** Each trail is a short chain of puzzles; the trails meet in a bigger puzzle that opens the next act. So three people can each follow one. `tests/open.js` counts it: at least two things to solve in 60% of the steps.
5. **No kind of puzzle twice**, in one game or between games.
6. **A true finale**: it uses what you learnt all along, and cannot be passed by guessing.
7. **Length**: 45 to 60 minutes for a group playing for the first time. No puzzle takes over five minutes once it is understood.
8. **Ask why.** Each puzzle is there because somebody in the story made it or caused it. If it could sit in another game, it goes.
9. **You know you are right before you try.** The answer proves itself.
10. **Three clues for each conclusion that matters**, in three different places.
11. **Endings that cannot be guessed**: no short list of answers to try one by one. What is right is confirmed all together, never piece by piece.
12. **Kinder with mistakes**: a reasonable try costs nothing, only trying at random costs time. Each false trail ends with a reason or a laugh, never with just "no".

### C. Story and writing: keep 8, lift the rest
1. Cut every sentence that explains a clue or announces a feeling.
2. Each character speaks in a way you would recognise with the name hidden, and at least one line in each scene makes you smile.
3. A wrong try gets an answer worth reading, not a flat "no".
4. In the middle, something changes what you thought you were doing.
5. The ending answers every question, and shows what your group did well.
6. French and English are each written to be read aloud, not translated.

### D. App: 7 to 8
1. Help bubbles never cover what they point at. Close buttons never cover text.
2. Zooming stays sharp, and numbers can be tapped while zoomed.
3. The notebook keeps everything found, codes included.
4. Each poster shows how hard it is, how long, and for how many players.
5. The practice case explains traps and lost time.
Part of this came with the new app; the players will say what is left.

## How the games are tested

### Six players, each with a character
| | Who | What they catch |
|---|---|---|
| 1 | **The regular**, 28. Thirty escape rooms, owns several boxes | Too easy, seen before, unfair |
| 2 | **The mystery reader**, 25. Names the culprit before you do | Holes in the story, endings guessed too early |
| 3 | **The impatient one**, 21, on a phone. Skims, taps everything, hates long text | Boredom, wordy cards, shortcuts |
| 4 | **The one with the eye**, 29, works in design | Weak or repeated pictures, AI look, details that do not match |
| 5 | **The first-timer**, 23. Came for the evening | Unclear rules, being stuck, feeling useless |
| 6 | **The one who brought the game**, 31. Reads aloud, shares things out | Is everyone busy? Would they bring it again? |

They play in French and in English, on phone, tablet and computer.

### Rules for a fair test
- New players every time. They never see the plan, the answers, the notes or earlier scores.
- They write what they think **before** they try it, so a lucky guess is seen as one.
- Afterwards they tell the story in two sentences. If they cannot, the story is not clear.
- For each puzzle: fun, difficulty, tries, hints, and "did I find it or was I told?"
- **At one table**: once in each round, three of them share one game. Each gives their idea, and we note who had nothing to do.
- **A common scale**: each player also scores cards from the real game mixed with ours, without being told which is which. If the real ones get 8, then 8 means something.
- Every score goes in `docs/scores.md`, good or bad, the lowest included.

### What this cannot tell
These players are AI. They find mistakes, holes, easy puzzles and repeated pictures well. They read faster than people and cannot truly say whether an evening was fun. The last word belongs to your family. One cousin who agrees to play first and say nothing to the others would teach us more than ten of these rounds.

## In order
The change: **the pictures now come last**, once the game is good without them.

| Step | What | Done when |
|---|---|---|
| 1 | **The blueprint** of each game on one page: the truth, what players must work out, three clues for each, the trails and where they meet, one "aha" in each act | The program finds two trails or more in 60% of the steps, and no two games share a kind of puzzle |
| 2 | **Paper version of the manor**: the new puzzles and texts in the app, with today's pictures as placeholders and plain cards for the new ones | It can be played from start to finish |
| 3 | **Tests, as many as it takes.** Two or three players each time, fix, new players, again. Small and often, instead of one big round | Puzzles, story and "would pay" at the goal, before any new picture |
| 4 | **Picture samples**: a storyboard of the whole game in rough sketches, then three finished cards | **You say yes** |
| 5 | All the manor's pictures, each checked beside the approved ones, then two full rounds | Two rounds in a row at the goal |
| 6 | Train, then London: steps 2 to 5 again. The train needs the most rebuilding, because it is one single line | The same |
| 7 | All three in one go, by one group of players: do they feel like three different games? | They sort the puzzles by game without help |
| 8 | What we learnt goes into the guide for new adventures. Then GitHub, and installing the app | You can play on your phone |

One game is finished before the next one starts. If a game misses the goal after a round, I fix what the players named and bring in new ones. If a score stops moving after three rounds, I tell you, with the reason, instead of going round in circles.

**The hardest goal is 8 for pictures.** The real game leans on people in action, and we draw none. I believe variety, light and objects that tell a story can get us there, but the samples in step 4 are the real test of that.
