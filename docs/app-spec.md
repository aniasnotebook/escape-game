# Escapade: what the app must do

The reference for the app, on every device. If a screen and this page disagree, one of them is a bug.
The adventures have their own rules (`three-games.md`); the look is in `app-look.md`.

## 1. Who plays, and how

- A family, two to six people, **around one shared screen**: a tablet or a laptop on the table, or a phone passed around.
- One adventure lasts about an hour. It is often stopped (dinner, a call, bedtime) and taken up again, sometimes on another day.
- Somebody has always never played. Nobody reads a rule book.
- What they came for: looking at pictures together, arguing, and the moment when it clicks. The app must stay out of the way of that.

## 2. What we learned from other games

| Seen in | What happens | What we do |
|---|---|---|
| Unlock! reviews | The phone clears the app from memory and the whole game is lost | Everything is saved at every action; coming back lands on the pause screen of the same game |
| Unlock! reviews | A step does not register, and the game cannot be finished | Every adventure is played start to finish by the automatic test, on every screen shape, before release |
| Unlock! reviews | Wrong tries are punished hard, with no reason given | The clock shows what was lost, and the message says why. Slow or clumsy gestures never cost time |
| Unlock! reviews | Hints do not help | Three steps per card, from nudge to full solution. Hints never cost time |
| Unlock! app | A mode without a timer was added later, after requests | The time limit is a switch, and it can be changed in the middle of a game |
| Stacklands reviews | The board gets unwieldy; nothing can be pinned for reference | A discard pile, "Tidy up", and two cards side by side on big screens |
| Ticket to Ride, Wingspan | Praised because the board stays readable and the cards are the show | Cards take the screen; buttons keep to one edge |
| Card games known for their feel | Cards lift, follow the finger, land and turn like objects | One card is one object: it travels from the deck to the floor to the pile, and never just appears |
| Apple's guide for games | Play at once, teach through play, good defaults, text always legible, menus for every shape of screen | Sections 3, 7 and 8 |
| Google's guide for web games | Targets of 48, 8 apart; a clear pause with Resume; no scroll bars inside the game | Sections 4 and 7 |

## 3. The journey

1. **Home.** It says what Escapade is before anything else: a large logo, one title, one sentence. Then the posters, which are the only drawings and the only way in (no Play button: it would do what a poster already does). A family that has never played finds the practice case first. A started adventure says *Continue* and the time left. One settings button.
2. **The case.** Picture, title, a few lines, Play. If a game is under way: *Continue* first, *Start again* second, and starting again asks for a confirmation.
3. **Playing.** The floor, the clock, five buttons. The clock starts after the opening card has been read.
4. **The end.** The last scene, then time, hints used and stars, then the other posters.

From opening the app to the first card: two taps, less than ten seconds.

## 4. The floor and the cards

| Action | Touch | Mouse and keyboard |
|---|---|---|
| Look closely | Tap | Click, or Enter |
| Move | Drag | Drag, or arrow keys |
| Slide the floor | Drag an empty place | The same, or two fingers on a trackpad |
| Zoom the floor | Pinch | Wheel, the − and + buttons, or the − and + keys |
| Make a group | *Group*, tap the cards, *Group* | The same |
| Change a group | Drag a card into its frame or out of it; drag the frame to move it all; tap its name to open it | The same |
| Next / previous card, while looking | Swipe, or the arrows | Left and right arrows |
| Look even closer | Pinch, or double tap, then drag | Double click, then drag |
| Put away | Drag onto Discard, or the button on the large card | The same |
| Take back | Open Discard, tap the card | The same |
| Close | Swipe down, the cross, or tap beside it | The same, or Esc |
| Ask for a card | Deck, then the number | Type the number |

- **New cards** turn over in front of everybody, large, then go to the floor when closed.
- **Side by side** until somebody moves one. From then on every card keeps its place, also when the screen turns and when the game is reopened. A new card takes the nearest free place, on the screen if there is one.
- **An open floor** (asked for by the family after their first game, 29 December 2026: they felt cramped). It has no edges. *See all* comes back to everything; *Tidy up* lines everything up and keeps the groups together. A card held near the edge makes the floor slide.
- **Cards out of sight.** An arrow on that edge says how many cards are there, or names the group. A tap goes there.
- **The practice game starts with its guide, and ends without it.** There is one way to play it. The guide points at what to touch through the first, easy part, says so when it leaves, and never comes back. It shows the bag, the filter, the notebook, the groups, Compare and the hints. From then on, the hints are the only help, as in every other story.
- **The practice game** teaches all this just before the chest: slide, zoom, an arrow, *See all*, then group the letter and the chest, name the group and open it.
- **Groups** belong to the players: the app never makes one, never suggests one and never says whether it is right. A group has a frame, a colour and a name of their choice; opened, it shows its cards side by side, and the arrows of a large card stay inside the group.
- **A full floor.** As long as nobody has touched it, cards get smaller to stay side by side; below 96 px wide they overlap instead, in rows, with every number still showing.
- **Discard.** The game discards replaced cards by itself and says so. Players may also discard, always, without any warning or cost: a card put away by mistake can be taken back, and it still counts as found.
- **Two cards at once.** On tablets on their side and on computers, a second card opens beside the first, to compare.
- A card never leaves the screen by accident: let go outside, it comes back to the edge.
- The language switch changes everything at once, cards included, and keeps the game where it is.

### Rules of the board, the same in every story

They live in the shared code (`src/app.js`, `src/sac.js`, `ui/src/`), never in one story. A story only gives its words and its lists. `tests/regles.js` checks them in every story that has a bag.

- **A button says where it leads.** If something follows, it names it (*Read the note*, *Take the envelope*) and goes there. If nothing follows, it says *Back to the board* and goes there. *Go on* is only for going back to the step before.
- **A button always changes something on the screen.** A message never closes onto the same card with nothing new to do.
- **The cross** closes what is in front. On an object that has just been found, it puts it in the bag, and everybody sees it go.
- **A failed attempt** goes back to the step before, never to the board: the object to choose, the card to choose, the report to correct.
- **A used object** is marked as used at once, as soon as it has nothing left to give, and not before. It then offers to see again what it opened.
- **The discard pile.** A card that has finished leaves by itself. If a later riddle needs it, it comes back by itself (`rend`).
- **Compare, show, choose:** the board is shown whole, and the cards to choose from stand in the middle of it.
- **Help** is the Hint button, and nothing else.

## 5. The five buttons

Always in the same order: Machine, Hint, **Deck**, Notebook, Pause.

- **Machine**: codes and small mechanisms. A machine that is solved stops calling for attention. A wrong code says what is wrong whenever the story can.
- **Hint**: pick the card, then nudge, bigger nudge, solution. Cards in the discard pile can be chosen too. Free of charge; the number used shows at the end.
- **Deck**: a number pad. A number asked for twice costs nothing. A card that cannot be used yet says so and stays closed.
- **Notebook**: written by the game (codes found, machines opened) and by the players.
- **Pause**: stops the clock and hides nothing. Resume is the biggest button.

## 6. Time

- The clock stops during Pause, How to play, the ending, and whenever the app is not on screen.
- Losing time is always shown: the clock turns red and says how much.
- At zero the game does not end: it goes on in extra time, and the score says so.

## 7. Every screen

| Screen | Home | Playing |
|---|---|---|
| Phone, upright | Name and sentence, then the posters two by two | Buttons at the bottom, cards two by two |
| Phone, on its side | Name and sentence, posters side by side | Buttons down the right edge, clock on the left, cards the full height |
| Tablet, upright | Two by two | Bigger buttons at the bottom |
| Tablet, on its side; computer | Name and sentence, posters side by side, all on one screen | Bigger buttons, two cards to compare, keyboard |

- Turning the screen in the middle of anything keeps it open.
- Notches and round corners are kept clear. Pop-ups fit without scrolling whenever they can.
- Text: never under 15 px, normally 18 or more. The text of a card, seen large, at least 14 px on the smallest phone. Targets: 44 px or more.
- Light or dark follows the device.
- Shapes as well as colours tell card types apart. Movement is reduced when the device asks for it. Everything works with a keyboard.

## 8. Installing, leaving, coming back

- Works in the browser with nothing to install. *Install the app* in Settings: one button where the device allows it, two pictures on iPhone and iPad.
- iPhone and iPad keep the browser's games and the installed app's games apart, so the app suggests installing **before** the first adventure, never in the middle.
- Once opened, the whole app works without a connection. An update is applied at the next start, never during a game.
- The screen stays on while a game is running.
- The phone's back button closes what is open, then pauses. It never throws the family out of a game.

## 9. Smoothness, in numbers

- Something visible within 100 ms of every touch.
- Dragging stays at 50 pictures a second or more on a phone four times slower than the test computer.
- Movements last 150 to 450 ms, and never block the next touch.
- First screen within 3 seconds on an ordinary mobile connection; later cards are loaded before they are asked for.
- Sounds: paper, wood, clicks. No music, ever.

## 10. Left out on purpose

Accounts, scores against strangers, notifications, advertising, purchases, chat. Playing one game from several devices at once would need an online server: not now.

## 11. Before a release

1. Automatic play of every adventure, start to finish, both languages, on eight screen shapes.
2. The device checks: turn the screen, reload in the middle, 16 cards, discard and take back, compare, no connection.
3. The speed check of section 9.
4. Somebody who has never seen the app starts the practice case without being told anything.

## 12. Where we are (26 December 2026)

Built into the real app: sections 3 to 9. Screens in `ui/src/`, rules and machines in `src/`. The clickable version stays in `studio/looks/proto/` for reference.

| Check | What it proves |
|---|---|
| `tests/play.js` | every adventure from start to finish, in both languages, on phones, tablets and computers |
| `tests/devices.js` | eight kinds of screen, light and dark: nothing cut, nothing too small to touch |
| `tests/machs.js` | every machine on one kind of screen, on one picture |
| `tests/join.js` | an object dropped on a place opens the deck on their sum |
| `tests/floor.js` | the open floor and the groups, on five screens |
| `tests/touch.js` | fingers on a slowed phone: dragging, pinching, swiping, the back button |
| `tests/rules.js` | penalties, free answers, hints, moving, discarding, pausing, restarting |
| `tests/install.js` | installing, and playing without a connection |

Still to come: people who have never seen the app playing it on real phones and tablets.
