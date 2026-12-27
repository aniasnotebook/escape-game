# The same checks for every game
A game is not shown before every line is ticked, for that game, in both languages. Results go in docs/checks-<game>.md.
1. House rules: words (tests/words.js) and every picture looked at by eye, one by one. No magic, music, alcohol, tobacco, gambling, pork, romance, murder; no faces, figures, animals; nothing that looks like an eye, a cross, a face, a symbol.
2. Pictures: each card compared with the approved drawings (side by side), and "which game is this?" with the number covered.
3. No picture used twice, unless the riddle is about the difference.
4. Riddles: tests/logic.js; one line per riddle in docs/riddles.md, no two of the three games alike; each machine solved by a program, one answer only.
5. Story: times, places and who knows what agree from first card to last; the ending explains everything.
6. The machines: tests/play.js start to finish, French and English, phone and tablet; rules.js; finish.js; family.js.
7. Text fits on every card at 360 px (tests/lens.js, looked at).
8. New players, who have never seen the game, start to finish, each playing one of the six young adults of the player brief: two rounds in a row at the goal of docs/plan-scores.md. No riddle under 7 for fun, average 8.
