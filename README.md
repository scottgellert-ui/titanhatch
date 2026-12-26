# Titanhatch

A 3D kaiju role-playing game for iPad that runs in Safari. Hatch an egg, finish missions, grow from a baby to a full-sized titan, and take the harbour city apart on the way.

## Play it

It is plain HTML and JavaScript, with nothing to build. The game loads its own files, so open it from a web address and not by double-clicking `index.html`.

- **GitHub Pages:** Settings, Pages, Deploy from a branch, `main`, `/ (root)`. The game is then at `https://<your-name>.github.io/titanhatch/`.
- **On a computer:** run `python3 -m http.server` in this folder and open `http://localhost:8000`.

## Controls

| | Touch | Keyboard |
|---|---|---|
| Move | Drag on the left side | WASD or arrows |
| Look | Drag on the right side | Drag the mouse, Q and E |
| Powers | The photo stickers | 1 to 6, Space to claw |
| Pick a target | Tap it | Tab |
| Imani's notes | Tap your photo, top left | C |

The game saves after every mission, on that device only.

## What is where

| File | What it does |
|---|---|
| `game.js` | Missions, fights, levelling, gear, menus, all the words |
| `anim.js` | How the titans and skitters move |
| `world.js` | The city, breakable buildings, docks, water |
| `fx.js` | Dust, sparks, rubble, breath |
| `eng.js` | Picture quality, light, sky, colour |
| `hero.js` | Loads the monsters and puts on teeth, claws and eyes |
| `sfx.js` | Sound effects |
| `make/` | The programs that sculpted the monsters, painted the surfaces and drew the paper |

To change the story, edit `MS` in `game.js`. Each entry is one mission: `n` is its name, `g` the goal, `s` what Imani says, `d` her diary note.

## Credits

Monsters, city, music and sounds were made for this game. It uses [three.js](https://threejs.org) r128 (MIT) and three Open Font License fonts: Covered By Your Grace, Nanum Pen Script and Share Tech Mono.
