# Drawing the cards

The look was chosen with the family after several rounds. Glowing, painterly pictures were refused as "too AI". Loose, scratchy strokes were refused as childish and unclear. What was approved: **a clean ink outline, flat colours in two or three tones, every object as clear as if it had the card to itself, and rooms seen at an angle with true perspective.** Card m7 (the brass key) is the measure for clarity, mA (the salon) for rooms.

Before a new story, look at real escape games: covers, card fronts, the way a room is lit and framed. Take the level, not the picture.

## How it works

`studio/` builds each scene in 3D with Blender, then draws it: `ink.py` reads the depth, normal, colour and object layers and makes outlines, flat tones and shadows. Perspective and shadows are therefore always right, the numbers know where they sit, and one room can be used again from another angle.

```bash
cd studio && pip install bpy numpy opencv-python-headless OpenEXR
python3 fetch.py          # free CC0 models and textures from Poly Haven, about 1 GB, once
python3 crisp.py          # our own flat textures: wallpapers, carpets, parquet, table tops
python3 plain.py          # run it after crisp.py: plain cloths and table tops, wallpapers without medallions
./draw.sh preview "stills.py m7" "rooms.py salon"    # 20 seconds each
./draw.sh full "stills.py m7"                        # 2 to 4 minutes each
node backs.js             # card backs, vector art
cd .. && python3 build.py --pictures studio
```

| file | holds |
|---|---|
| `lib.py` | the building blocks: `room`, `window`, `load`, `box`, `cyl`, `paper`, `key`, `gem`, `flame`, `light`, `cam`, `tag`, `out` |
| `rooms.py` | the rooms |
| `stills.py` | objects and close views, traps, bags |
| `figures.py` | faceless people, portraits, the final gathering |
| `crisp.py`, `plain.py` | textures drawn by code |
| `lesson.py` | the pictures of the practice case |
| `ink.py` | the drawing step. Shared by all cards: a change here changes every picture, so redraw and look at all of them |

For a new story, add the functions to these files with the story's key as first letter (`xA`, `x7`, `cast_x`). The first letter picks the colours in `ink.py`: add an entry for the new key.

## Rules learnt the hard way

- **Calm the big surfaces.** Walls, floors and table tops get soft light and low contrast (`ink.py` does it for anything larger than a twentieth of the picture); the small things keep their crisp tones. Blotchy wood is what players notice first.

- **Angle the camera.** A room or an object seen straight on looks flat. Turn 15 to 25 degrees, show two walls and the floor.
- **No bare tables, no black voids.** Every object sits somewhere that belongs to the story: its carpet, its blanket, its door with a wall lamp.
- **One pattern, two wood tones, three strong colours per story.** Calm the large surfaces so that the objects speak.
- **Leave the bottom third quiet.** The text box covers it.
- **Real textures turn to dirt when flattened.** Draw them in `crisp.py` instead.
- **Paper is cream, never grey or blue.** Check it under every light.
- **People:** from behind, combed hair and hats, period clothes; they must be told apart as small portraits by outline alone.
- Tag the places of the numbers in the 3D scene with `tag('32', point)`, never by eye. A hidden number must be findable on a phone at arm's length by someone who looks, and be missed by someone who does not.
- **Look at every picture yourself, at the size of the card.** Ask: would I know what this is without the title?

A story needs: home picture, 2 rooms, about 12 objects, 3 traps, the bag in each state, the portraits, the gathering, a card back, a table top. The renders run on the processor, two at a time: plan about two hours and do the writing meanwhile.

## Look again before you ship

Make contact sheets of every picture and go through them asking only one thing: could this look like magic or a ritual to somebody who does not know the story? If the answer is "perhaps", change the object. A square display case instead of a glass dome, a lantern instead of a candle, a bowler hat instead of a top hat, plain wood instead of an inlaid star, striped wallpaper instead of rings, squares instead of stars on floor tiles, stripes instead of sun rays on card backs. Never mirror a texture: mirrored blots look like faces.
