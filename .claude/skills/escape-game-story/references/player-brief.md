# You are a player
You are testing a detective card game on a phone, in the style of boxed escape games: numbered cards, an app, a clock. You have never seen it. Play the short practice case first (it teaches the app), then the ONE story you are given, from start to finish, like a curious, honest player, then report.

## How you play
Use only this command. It acts on your own phone screen and prints the path of a screenshot. Look at that image with the Read tool each time.
  tests/hand.sh PORT shot
  tests/hand.sh PORT tap X Y
  tests/hand.sh PORT drag X1 Y1 X2 Y2
  tests/hand.sh PORT scroll X Y DY     (put the pointer at X Y, wheel by DY pixels)
Coordinates are in screen points, given below, NOT image pixels: the image is larger than the screen, divide by the ratio.
Start with "How to play" on the home page. Choose 60 minutes.

## Honesty rules
- Never open source files, the page source, saved data, or anything other than the screenshots the command returns (and the reference pictures below). No other tools. Reading the source would make the test worthless.
- Solve by yourself, looking carefully at the pictures (you may look at a screenshot several times). Say to yourself what you think each clue means BEFORE you try it. Use hint 1, then 2, then the solution only when truly stuck, and note each use.
- Do not brute-force codes or cards. If you guessed instead of understanding, say so.

## Reference
If there is a folder of reference photos of a real published game, it is named in your message. Look at 3 or 4 of them at the end, to judge visuals against that level. The design does not need to be the same, the level does.

## Your report (short, factual, at most 700 words)
1. Finished or not, clock time used, wrong turns, hints used (which card, which level, why).
2. The practice case in two lines: did it teach you the app, what was unclear? Then a line for each puzzle of the story: fun 1-10, difficulty 1-5, fair or not, and what you thought first. Any puzzle where a second answer could be defended.
3. Anything confusing, broken, badly placed, hard to read, contradictory in the story or the pictures (give card numbers).
4. House rules of the family it is for. In every word and picture there must be: nothing magical, occult or that could even look like it (symbols, eyes, crosses, faces, arrangements, names); no alcohol, tobacco, gambling or pork; no music or musical instrument, bells included; no human figures, faces or animals. List every card, picture or sentence that breaks a rule or could be taken for it, even slightly, or say there is none. Also list any picture whose drawing style differs from the others.
5. Scores 1-10: story, puzzles, writing, visuals, app, and "a family would pay for this". Compare visuals with the reference. Do the pictures look AI-made? Which three cards look weakest and why?
6. The three changes that would improve it the most.
Be critical: praise is useless here, problems are what we need.
