# The look of the app (not of the adventures)

Made with the refero-design method: real products studied first, then one direction locked.

- **Leading direction**: Handsome Frank (an illustration agency). Artwork leads; each piece of work gets a whole flat colour stage; no shadows, no rounded cards, no pills.
- **Borrowed**: Counterprint and Cards Against Humanity, for blunt black type on white and very plain controls; Loóna, for titles that live with the cover.
- **Ours**: the adventures stand side by side like doors in a corridor, edge to edge. The door of the logo is the only violet thing in the app.
- **Type**: Dela Gothic One for names and titles only. Manrope for everything else.
- **Colour**: white page, black ink. Colour comes from the adventures: `poster:[stage, ink]` in each story, taken from its cover, different from the other stages.
- **Never again**: thick outlines with hard shadows, violet buttons, pastel boxes, chips, dashed empty cards, a grid of identical rounded cards.

## Round 2 (the user chose "between Posters and Night"; Index is out)

Looked at for the buttons and menus: the Unlock! app, 80 Days, Monument Valley 2, Tiny Room Stories, Apple Games, Loóna, Drops.

What they share: the game fills the screen; buttons are few, solid, with filled icons; one settings button in a corner and nothing stacked; a pause screen where Resume is by far the biggest; the tutorial is simply the first title on the list.

Rules for every direction: an adventure is chosen by its poster or cover; one settings button on the home page; sound and language live behind it; light or dark follows the device.
Three directions in `studio/looks/round2`: A film posters, B printed posters, C books. Waiting for the choice.

## Chosen (26 December 2026)

- Base: the printed posters, with their pop-up windows, large condensed titles and flat colours.
- Buttons: from the film posters. Round, soft shadow, in this order: Machine, Hint, Deck (in the middle, bigger), Notebook, Pause.
- Books: out.
- Clickable version: `studio/looks/proto/`; picture: `studio/looks/chosen.png`. The three versions compared are in `studio/looks/proto/three/`.

## Built (26 December 2026)

Each story gives its poster: `poster:{bg,ink,at}` (paper colour, letter colour, which part of the cover shows). The screens live in `ui/src/main.tsx` and `ui/src/index.css`; class names there end with a dash so that they never touch the inside of a card.

## Landing page (28 December 2026)

The home page now introduces the app. Compared first with Golden Idol, inkle, Monument Valley, Obra Dinn, Exploding Kittens, Board Game Arena and the Unlock! app: one idea on top, very few words, then the games.

- One block: logo, title, sentence. Centred on wide screens and tablets, left-aligned on a phone like the page of a case.
- The posters are the only drawings. A second drawing above them clashed and was turned down; so was a Play button.
- Letters: Anton for the title and Barlow Condensed for the sentence, as on the posters. The logo alone keeps its own letters. Purple, the accent, stays on the door of the logo.
- The posters share their rows (CSS subgrid), so titles and lines are level in both languages. The manor and the train have the same night sky, so another poster stands between them (`ORDER` in `main.tsx`).
