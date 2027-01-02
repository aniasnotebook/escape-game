# Clearwell: what to check when the branches are brought together

Shared files changed here (see `git diff origin/claude/objects-proto...claude/croft-objets -- <file>`):
- `src/app.js`: `goto` also lays the cards of `avec`; `acts2.pars` starts with or without the clock.
- `src/sac.js`: a story can look like the manor with its own plate (`ton`); `enig` respects `mach.after`.
- `src/lamps.js`: `blink` takes `m.trois` (a window says each thing three times), windows a little larger.
- `ui/src/main.tsx`: buttons of the large card come from `SAC.boutons(n)`; the mission card offers two starts in stories without a guide.
- `build.py`: `src/lampes.js` and `src/lampes.css`; `SEUL=l` builds one story alone.

To fit to the rules of the board (docs/app-spec.md, section 4, on claude/malle-objets) once the shared code is here:
- the crank has nothing left to give once the lantern is open: `servi[9]` in `src/lampes.js` is still always false;
- a message (`dit`) must not close onto an unchanged card: check the tray without the drawing (D3), the cellar doors without the report (C5), lamp one too early (A8);
- cards that come back from the discard pile (`rend`): the screws (A10) for E1 and E3, the 1884 drawing (D2) for D3, E3 and F3, the plan (A9) for D4;
- run `tests/regles.js` on this story.
