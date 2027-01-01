# Shared files changed on this branch (for the day the branches are brought together)
The rules of the board (docs/app-spec.md, section 4, on claude/malle-objets) win wherever both touch the same line.
- `src/app.js`: `goto` also lays the cards that come along; `acts2.pars` starts a story with or without the clock. Both taken from claude/croft-objets.
- `src/sac.js`: `enig` respects `mach.after` (from claude/croft-objets); `ou` lets a story give its own next step (`sac.ou`); the trial keeps stories p, m and t.
- `ui/src/main.tsx`: `sac.boutons`, start buttons without a guide, `LIEUX` only for the manor (all from claude/croft-objets); `sac.porte`: an object that is worn or carried, never shown, has no button of its own.
- `build.py`: adds src/train.js and src/train.css; the trial page carries stories 0, 1 and 2.
- `src/affaires.js`: the words of the train, written by studio/train/jeu.mjs.
- Still to fit when the shared code arrives: the « Continuer » that follows a solved riddle with nothing after it becomes « Retour au tableau ».
- `sac.rend` is already filled in src/train.js.
