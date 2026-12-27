# Titanhatch

A 3D kaiju role-playing game for iPad that runs in Safari. Pick an egg, decide what is growing inside it, raise it from a baby to a full-sized titan, then follow the map scratched in its eggshell across twelve islands.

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
| `game.js` | Play, fights, levelling, gear, menus, the creature builder screens, the map |
| `tale.js` | Every island's missions and words, the small enemies, the big ones |
| `places.js` | The twelve islands: sky, ground, weather, what stands on them |
| `isle.js` | Sculpts rock, trees, bones, tents and machines, and lays an island out |
| `world.js` | The cities, breakable buildings, docks, water |
| `life.js` | Traffic, people, birds, boats, helicopters, news screens |
| `kai.js` | Builds any kaiju from a list of choices (first made for Kaiju Dominion) |
| `titan.js`, `traits.js` | How a built kaiju moves, grows up, and what each choice does |
| `anim.js`, `hero.js` | Nerokh, the skitters and the eggs |
| `jp.js` | Japanese poster lettering and shop signs |
| `fx.js` | Dust, sparks, rubble, breath |
| `eng.js` | Light, sky, air, ink lines and film colour |
| `sfx.js` | Sound effects |
| `make/` | The programs that made the ready-made models, surfaces, music and paper |

To change the story, edit `MS` in `game.js` for the city or `TALE` in `tale.js` for the islands. Each entry is one mission: `n` is its name, `g` the goal, `s` what Imani says, `d` her diary note.

## Credits

- [three.js](https://threejs.org) r128, MIT licence.
- Lettering: Dela Gothic One and Yusei Magic, SIL Open Font License 1.1.
- Models, surfaces, music, sound and words were made for this game.
