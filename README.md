# Long Drive

**Play: https://parthgit0.github.io/long-drive/**

![A glass of chai, a parked motorbike, waterfalls in the mist](public/cover.jpg)

A slow road through India, in the browser. It drives itself; take the wheel, look around, get out and walk, stop for a chai. Three places (Western Ghats, Ladakh, a wet forest), three vehicles (off-roader, old saloon, motorbike). Nothing to win.

Arrow keys drive, Space hands back, V changes the view, E gets out and in, P takes a photo card, M is the sound. On a phone the left thumb walks and the right one looks.

## Working on it
`npm install`, `npm run dev`, then http://localhost:5220. `?place=ghats|ladakh|forest&ride=rover|classic|bike&go=1` skips the start screen.

- `src/world.js` road, banks, plants, rocks; `src/ladakh.js` and `src/ghats.js` the big land and what is built there; `src/dog.js` the dog
- `src/cabin.js` what the driver sees; `src/rover.js`, `src/classic.js`, `src/bike.js` the vehicles from outside, shapes in `src/build.js`
- `src/walk.js` walking and the chai; `src/sound.js` every sound, made by calculation, the radio's tune too; `src/main.js` the rest
- After changing a vehicle: `node tools/shade.mjs <ride>`; after changing a cabin: `node tools/light.mjs [classic]`
- Checks: `tools/try.mjs`, `tools/tea.mjs`, `tools/touch.mjs`, `tools/hear.mjs`, `tools/smooth.mjs`, `tools/speed.mjs <place> <view> 2 <ride>`; pictures: `tools/see.mjs`, `tools/turn.mjs`
- Film: `node tools/film.mjs film`, `node tools/film.mjs tape`, `python3 tools/film_music.py`

## Credits
`tools/chrome.mjs` comes from [boris-bikes](https://github.com/terminum-labs/boris-bikes) (MIT). Rocks, trees, grass, ferns, surfaces, suitcases, jerrycans, bench, stool, lantern and teapot are made from scans by [Poly Haven](https://polyhaven.com) (CC0): `python3 -I tools/fetch.py` fetches them, `node tools/bake.mjs` makes the light copies. jacaranda_tree, island_tree_02 and tree_small_02 are needed in `work/raw` too. Drawn with [three.js](https://threejs.org) (MIT). Palms, bananas, vehicles, signs and music are made here. The places are imagined after the real ones.
