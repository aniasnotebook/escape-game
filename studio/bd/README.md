# Comic-book pictures (new style, not used in the game yet)

`EXR=1 python3 salon.py salon` or `EXR=1 python3 pawns.py` builds the scene and saves its layers; `python3 ink2.py salon salon.jpg 1.05` inks it.

- `real.py`: materials with grain, wear and dirt; `floors.py`: parquet laid block by block, woven rug.
- `ink2.py`: outlines by importance, grain as pen lines, hatching that follows each surface. Objects marked `hero()` (the clues) stay bright, with no hatching.
- `pawns.py`: the guests as painted wooden pieces, never human, never with a face.
