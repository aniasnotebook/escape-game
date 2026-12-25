# Comic-book pictures (new style, not used in the game yet)

`EXR=1 python3 salon.py salon` or `EXR=1 python3 pawns.py` builds the scene and saves its layers; `python3 ink2.py salon salon.jpg 1.05` inks it.

- `real.py`: materials with grain, wear and dirt; `floors.py`: parquet laid block by block, woven rug.
- `ink2.py`: outlines by importance, grain as pen lines, hatching that follows each surface. Objects marked `hero()` (the clues) stay bright, with no hatching.
- `things.py`: each character as their belongings only (`EXR=1 python3 things.py major`), never a figure and never a face; `pawns.py` holds its helpers.
