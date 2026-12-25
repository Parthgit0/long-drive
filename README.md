# Long Drive
A driver's-eye view on three roads, in the browser: Ladakh in the sun (`?place=ladakh`, the default) and the Western Ghats in the monsoon (`?place=ghats`), a wet forest (`?place=forest`). `npm install`, `npm run dev`, then http://localhost:5220. It drives itself; arrow keys take over, space hands back.

Rocks, firs, grass, ferns and surfaces are made from Poly Haven scans (CC0). The cabin, wheel, gloves, rain and road are drawn by code.

`python3 -I tools/fetch.py` fetches the scans, `node tools/bake.mjs trees|plants|rocks|tex` makes the light copies in `public/data`, `node tools/light.mjs` works out the cabin's light (again after every change to `src/cabin.js`). Checks: `tools/try.mjs`, `tools/speed.mjs`, `tools/cost.mjs`, pictures: `tools/see.mjs`.

V or the button changes the view: inside, behind, beside. The off-roader is `src/rover.js` (our own design); after changing it run `node tools/shade.mjs`. Its luggage comes from Poly Haven scans (CC0). `node tools/smooth.mjs [place]` checks that no camera jerks.

The sound is made in `src/sound.js` (M or the button turns it off). `node tools/loud.mjs [place]` records it to `work/<place>-<view>.wav`; aim for about -20 to -24 LUFS.

The page opens with a start screen (`?go=1` skips it). E gets out and in anywhere, on foot the arrows or W A S D walk, P takes a photo card. In the Ghats a button (or T) offers a stop at the tea stall, where you can take a glass and sip (space); `node tools/tea.mjs` plays all of this. The palms and bananas are grown in `tools/bake.html`; `src/ghats.js` holds the hills, water, cloud and stall.

The stall has a sleeping dog (`src/dog.js`) and a radio (`radio()` in `src/sound.js`, a tune of our own). On a phone the left thumb walks and the right one looks (`node tools/touch.mjs`). The picture gets smaller by itself until the machine keeps 60 pictures a second; measure with a sharp screen: `node tools/speed.mjs <place> <view> 2`.

Three vehicles, `?ride=rover|classic|bike`: `src/rover.js` (shared drawing and the off-roader), `src/classic.js`, `src/bike.js`, shapes in `src/build.js`. After changing one: `node tools/shade.mjs <ride>`, and for a cabin `node tools/light.mjs [classic]`. `node tools/turn.mjs <ride> [place]` photographs it from all sides; `node tools/hear.mjs` checks that sound starts in a strict browser.
