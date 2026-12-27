# Drawing the cards

What the family approved: **a clean ink outline, flat colours in two or three tones, fine small details on every object, true perspective, bright rooms.** `img/p20.jpg`, the chest with the code, is the measure for objects and details. What was refused: glowing painterly pictures ("too AI"), loose scratchy strokes ("childish"), cracked or worn objects ("weird worn down stuff"), 3D-looking people, big heavy numbers.

## How it works

Each scene is built in 3D with Blender and then inked: outlines, flat tones, hatching. Perspective and shadows are always right, and the numbers know where they sit.

```bash
cd studio/ink && pip install bpy numpy opencv-python-headless OpenEXR
python3 ../fetch.py                               # free CC0 models and textures from Poly Haven, once
PV=45 SM=4 ./fin.sh lampes.py k21 k45          # quick drafts, some 20 seconds each
./fin.sh lampes.py k21 k45                     # full size, one to two minutes each
python3 side.py out.png 760 p20 k21_g k45_g    # side by side, to look at
python3 put.py k21 k45                         # into the game, with the places of the numbers
```

| file | holds |
|---|---|
| `props.py` | **the fixed set of objects**: suitcase, box, ladder, coat, letter, books, lamp, hatbox, saws, screws, stitches… `P.adopt(globals())` at the end of a scene file makes every scene use them |
| `rail.py`, `lucie.py`, `lampes.py` | the scenes of the train, the manor and London: one function per card |
| `setpapers.py`, `mpapers.py`, `lpapers.py` | papers, letters, tickets, notebooks |
| `guests.py` | people shown by their belongings |
| `inkbd.py`, `grade.py` | the inking and the colour of all cards. A change here changes every picture |

For a new adventure write one scene file and one paper file, with a new first letter for the card names.

## Why small details drift, and how they stopped

Pictures looked right from afar and wrong in the details, because each scene made its own keys, straps and screws. So:

- **An object is made once**, finely, in `props.py`, and used everywhere. A strap has its buckle, holes and stitches; a box has its corners, screws and planks.
- **An object that matters looks the same on every card**: same number of bars, same colour, same scale. Count them.
- If an object is not worth a detail, leave it out. Never fill a corner with a vague shape.
- **Never redraw a whole set at once.** One room and two objects, beside approved cards; look; ask; then the rest.

## Rules learnt the hard way

- **Angle the camera** 15 to 25 degrees; two walls and the floor. An object goes on a table that belongs to its story, with the wall behind.
- **Leave the bottom third quiet**: the text box covers it. The object sits in the upper half, whole, with air on both sides.
- **Never darken.** Night is blue and readable. The detail that matters is the clearest thing on the card.
- **Rooms must differ**: another wall, floor, window and lamp for each. Players notice the same carpet at once.
- Paper is cream, never grey. Small lettering smears: write it large, or let the app write it.
- Tag numbers in the scene (`tag('32', point)`), never by eye. A hidden number is findable on a phone by someone who looks, and missed by someone who does not.
- Never mirror a texture: mirrored blots look like faces.

- **No setting more than three times.** Before drawing, write a table: card, place, camera (close, from above, from low down, through something, wide), light. An object is drawn where the story found it: a kitchen range, a stair, a hall chair, a window seat. Not always on the same table.
- **Light flat things from almost straight above.** A raking light on a sheet of cloth inks long jagged shadows that look like claws.
- **Glints on glass are two thin slanted strokes**, never a white rectangle.
- Straps, strings and apron ties that stick out read as legs: tuck them in.
- A crane on a map read as a gallows. A heap of keys read as a knot: hang them apart.
- The background of a machine is drawn too. A flat box of colour looks cheap beside an inked card.

## Before a picture goes in

Look at each full-size picture alone and ask:

1. Would I know what this is without the title?
2. Beside the chest: same line, same fineness, same brightness?
3. With the number covered: which adventure is it from?
4. **Could any shape in it be taken for something on the forbidden list?** Real catches: a ribbon and its bow on a round lid (a cross), a flame seen through glass (an eye), a pan on a sign (a banjo), an oil lamp (a bell), two lanterns behind a window (bottles), a slit in paper (an eye), a hat on a shelf (a bird). If the answer is "perhaps", change the object.
5. Does it say the same as the text: how many, what colour, what hour, what weather?

## Lessons of the last rounds

- A square of loose letters reads as a talisman. Hide a message in **words**, handwritten.
- Bars or beams that cross in the middle read as a star or a cross. Make a cage: two one way, three the other.
- A handle bent in five straight pieces reads as a pentagon. Make it a true arc.
- What players have worked out goes on a slip of paper in handwriting (`.slip`), never on a typed panel.
- Small pictures for the table are made by `build.py` (`img/s/`). A phone cannot hold thirty full-size pictures at once.
