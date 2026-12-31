# Next games: La malle du grenier (p) and Les lampes Croft (l)
Material that is ready but not in the game yet. Nothing here changes the live game.

## texts/ (French only; the English is written after the French is settled)
- `texts.py`: card texts. `P` = La malle (settled), `L` = Croft (waiting for review), `BK` = card backs, `ORD` = order of play.
- `hints.py`: three hints a card. `off.py`: words outside the cards, card names, guide messages.
- `clean.py`: per card, what to remove / correct / keep in the picture; `MODEL` = objects that must look the same on every card.
- `cards.css`: look of titles, mission and narration in those texts; append it to `src/manor.css`.
- Preview: append `cards.css`, `python3 studio/next/texts/texts.py` writes `src/stories/9-prop.js` (puts the new French texts over the old ones), then `python3 build.py`, then `cards.js`. Do not commit `9-prop.js`: for the real thing, move the texts into `0-practice.js` / `3-lamps.js`.

## malle/
- `for-gemini/`: the prompt and its two pictures. Panel order, top row: p1, p10, p8, p3, p11, dp15 (card 15's paper). Bottom row: p20, p30, p70, pbag (bag), card back, floor.
- Gemini only gives 1344 x 756, so the twelve panels are asked for in four messages of three. `gemini-sheet-1-of-4.jpg` is the first answer. Three are still to come.
- Cutting a sheet: panels at x 0-443, 452-892, 901-1344, full height, then fitted to 1100 x 1842. The back is 800 x 1340 and keeps its border; the floor is 800 x 800 and must tile without a seam.
- `cards/`: p1, p10, p8, cut and fitted. On p1 the label says LIERDA: put p8's LISBOA label over it.
- `positions.json`: where the numbers sit on the new p10 and p11 (goes into `src/positions.json`).
- All twelve go into the game together, never mixed with the old drawings. The poster is p1.
- Gemini's pictures are never retouched: only cut, enlarged, and given numbers and texts. Reusing something Gemini drew on another card is fine.
