# Baūrbug: a bedtime story you colour in, that carries on tomorrow
Project rules (all hard): one HTML file; zero dependencies; works offline with no network requests at all; MIT licence; inline everything you lift, and label every inline with its source.
Licence: MIT for code. The attached story, voice, music and pictures belong to ConsciousNode SoftWorks. Lifts: copy nothing without labelling it; list every lift in LIFTS.md with its source and hash.
Builder: Gemini Neon, one shot. Spec: Kehai Interim, ConsciousNode SoftWorks, 2026-12-28.
Template: GPT v3 (TEMPLATE.md SHA-256 cfe5e6372863).

> "If a requirement can't be met, or conflicts with another, say so in REPORT.md and leave it failing. Never change
> test harnesses, accessors, I/O or the auditor's scripts to make a check pass."
>
> "Don't describe anything as working unless a test exercises it."

"I can't" is an allowed answer for any part. A stand-in is allowed anywhere if it's labelled `STAND-IN` in the code, in the UI where a user would see it, and in the report.

**Clean room.** Apps that pair a narrated bedtime story with a 3D scene to colour in already exist. This is our own, written from this document only. Don't look up, name, imitate or reproduce any existing app: not its name, art, characters, scenes, stories, music, wording, menus or layout. If you recognise the kind of thing this is, design from the requirements below, not from what you remember.

---

## 1. What it is

**The name.** *Baūrbug* is a word in Thesuramos, a language of ours: *baūr*, sleep, and *bug*, material. The stuff that sleep's made of. It has nothing to do with insects: draw none for it. Always spell it with the ū where people can see it, and `baurbug` in file names and code. Don't explain it in the app. `baurbug-name.svg` is the same word in its own script: use it on the world screen, small and dim, with the plain spelling as its name for screen readers. Check that whatever font you use really has a ū in it (many handwriting fonts don't, and leave a gap).

It's for the last ten minutes of the day, on a phone, in the dark, held by somebody lying down.

You open it, and there's **one small dark world**. A few places in it are lit: the ones you've already been to. One more is waiting. You go there, and it's a little 3D scene with no colour in it. A voice tells a story. As it mentions each thing, that thing starts to glow, very faintly. If you touch it, colour spreads across it from your finger, and it comes gently to life. When the story ends, everything's dim, and one small thing from it is left to carry on to the next one. Tomorrow, that place is still lit.

**The one idea everything else obeys: falling asleep is winning.** Nobody is ever asked to finish, hurry, come back, or do well. Somebody who stops touching it after a minute gets exactly the same story as somebody who touches everything.

### Words used in this spec
- **World**: the home screen. Dark, small, seen from above and to one side.
- **Road**: a story line. There are five roads, listed in M4. A road has places along it.
- **Place**: one story's spot on its road, and its scene.
- **Thing**: anything in a scene that can be coloured. Every thing has an `id`.
- **Line**: one sentence of the story, with a start time, an end time, and maybe a thing.
- **Keepsake**: the small object one story leaves and the next one finds.

## 2. Requirements

### The world
- **M1.** Opens straight onto the world. No splash screen, no account, no tutorial, no question. First-ever open: everything's dark but one place, softly glowing.
- **M2.** Three states a place can be in, distinguishable without reading and without colour vision (brightness and shape, not hue alone): *finished* (lit, in its own colours, with something in it slowly moving), *next* (glowing faintly), *not yet* (a dark shape).
- **M3.** A finished place stays lit for good. It can be visited again: it opens **already coloured**, and can be listened to again from the beginning.
- **M4.** Five roads leave one crossroads: `kevin` (a hill and a house), `woods` (trees), `coast` (a dark shore with lamps), `snow` (a road through snow), `stars` (a path that leaves the ground). Each reads at a glance as its own sort of country. A road with no stories in it yet is simply dark and quiet: no padlocks, no "coming soon".
- **M5.** On each road, finishing a place makes the next one glow. Any road can be walked at any time; no road waits for another.
- **M6.** Keepsakes: a finished story's keepsake appears in the world beside its place. If the next story on that road `finds` the same keepsake id, the keepsake is in that story's scene from the start, already coloured.
- **M7.** Progress is kept in browser storage, inside try/catch. If storage is missing, throws, is full, or holds nonsense, the app still opens and still tells the story. There's a way to forget everything, in Settings, which asks once.
- **M8.** Nothing anywhere counts, scores, streaks, rates, reminds, congratulates, sells or shares. No numbers about the user are shown or stored beyond which places are finished and the settings.

### The story
- **M9. The voice is the clock, and it never waits.** The story runs on the voice track's own playing position (`audio.currentTime`), not on timers or frames. Touching nothing never pauses it. Touching everything never hurries it.
- **M10.** When a line begins and has a `thing`, act on its `what`:
  - `colour`: the thing starts to glow (an *invitation*). If touched, colour spreads across it **from the touched point**, taking 1.5 to 3 s. If it hasn't been touched after 6 s, colour spreads across it by itself, from its middle, taking 5 to 8 s.
  - `again`: the thing stirs: one soft pulse of light and a small movement (0.8 to 2 s).
  - `do`: the thing does what `do` names (the names are listed in §3). If it was still uncoloured, it colours itself first.
  - `dim`: the thing goes down to at most 25% of its lit brightness, over 6 to 10 s, and stays there.
  - `leave`: the keepsake appears, coloured, and stays the brightest thing in the scene.
- **M11.** A thing the story hasn't reached yet can be touched too. It answers with a small dim ripple, and stays uncoloured. Never a "no" sound, shake or message.
- **M12.** A touch on an invited thing counts if it lands on it **or within 28 CSS px of its outline**. Sleepy thumbs. Where two things could match, the invited one wins.
- **M13.** Touching something already coloured gives it a small movement of its own. The first sheep's bell can be touched for a very small ring, at most once every 4 s.
- **M14.** Dragging one finger turns the scene slowly, within 35° to either side, and it drifts back over several seconds. No other gesture is needed for anything. A drag never counts as a touch on a thing.
- **M15.** At the end of the track the place is marked finished, the scene fades to near-black over 10 s, and the app stays on that near-black. It doesn't go back to the world, offer another story, or make a sound. A touch brings it back.
- **M16.** Leaving early is always possible with one visible, quiet control. A story that's past 70% when left counts as finished. Before that it's offered from where it was left, or from the beginning, without fuss.

### Getting quieter
- **M17.** *Resting.* After 45 s with no touch in a story, the app rests: small moving details slow to a third of their speed, the frame rate drops (M29), and the screen's brightness bar falls (M27). A touch undoes it over 1 to 2 s. The voice isn't changed by any of this.
- **M18.** The story's own light goes down with time whatever the user does: see the brightness bars in M27.
- **M19.** With the screen locked or the app in the background, **the voice and the music carry on to the end**, as far as the browser allows, and the place is marked finished. When it comes back, the scene shows the state the story has reached: everything passed is coloured, dimmed or left as it should be, with no rush of animations catching up. Play and pause work from the lock screen where Media Session exists.
- **M20.** If playing is refused or interrupted (a call, headphones pulled out), the story pauses, keeps its place, and shows one quiet control to carry on.

### Sound
- **M21.** Two tracks: `voice` and `bed` (the music). They start together. Play them with media elements from in-memory blobs, not by decoding a whole track into a sample buffer (eight minutes of decoded sound is too much memory for a phone).
- **M22.** The voice's position rules. If the bed drifts from it by more than 0.5 s, bring it back while nobody's speaking.
- **M23.** Settings: music on or off; words on or off (M25). Don't build volume sliders: some phones ignore them.
- **M24.** The app's own small sounds (touching a thing) are made live, are soft in attack (at least 15 ms), stay between 200 and 1500 Hz in their loudest partial, use notes from F major pentatonic (F G A C D), and are never louder than −30 dBFS peak. At most four at once. A touch made while the voice is speaking plays at half that level or less.

### Words and access
- **M25.** Words are off by default. When on, the current line shows at the bottom, from its `at` to 1.5 s after its `until`: at least 18 CSS px, at least 4.5:1 against what's behind it, never over the invited thing.
- **M26.** Every control has a name a screen reader can say and can be reached and used by keyboard. In a story, one key (Space) touches the invited thing. `prefers-reduced-motion` turns off scene drift, and colour arrives as a fade instead of a spread.

### Light
- **M27.** Brightness, measured as mean relative luminance (sRGB linearised, 0 to 1) over the whole screen, averaged over 1 s:

| when | at most |
|---|---:|
| the world | 0.10 |
| a story, first quarter | 0.14 |
| a story, second quarter | 0.11 |
| a story, third quarter | 0.08 |
| a story, last quarter | 0.05 |
| resting, any time | 0.6 × that quarter's bar |
| after the end | 0.004 |

  And at the other end, so nobody cheats with a black screen: the invited thing is at least 1.5 times as bright as its own unlit self within 1 s of the invitation, and until the end the screen's brightest 1% is at least 0.10.
- **M28.** No flash: mean luminance never changes by more than 0.03 in any 200 ms, and no 100 × 100 CSS px patch by more than 0.25. Warm light: in every lit state, averaged over the screen, red ≥ blue in the finished picture. Uncoloured things are cool-ish greys and dusk blues, but dark ones. There is no pure white anywhere (no channel over 245).

### Running on a real phone
- **M29.** Capped at 30 frames a second, 12 when resting, and no more than 1 a second after the end. Nothing is drawn while hidden.
- **M30.** Canvas pixel ratio capped at 2. **No single draw call over 20,000 triangles, no more than 80 draw calls a frame, no more than 120,000 triangles a frame, and no full-screen shader with a loop over 16 steps.** Phones have died of one big draw. Hundreds of sheep means instancing, split into batches.
- **M31.** If the graphics context is lost, the story goes on being told, and the picture is rebuilt when it can be. If there's no WebGL, there's a plain dark page, the voice, the words, and one button.
- **M32.** Leaving a story frees its buffers and textures. Opening and leaving one 20 times leaves the counts of live GPU objects as they were after the first.
- **M33.** The whole file, with this story inside, is at most 14 MB. Works from `file://` and from any static host. Portrait 360 × 640 is the main case; also 390 × 844, 844 × 390 and 1280 × 800.

### Stories are files
- **M34.** A story is a data file (§3), not code. The engine contains nothing about any particular story: no title, thing id or `do` name from the attached story appears in engine code. Everything about how a scene looks and moves is in the story's `scene`, which you design (M35).
- **M35.** You design the **scene format**: how a file says what shapes, where, what colours, and what each named `do` means as movement. It must be plain JSON that a person can write by hand. Make enough simple building blocks (ground, boxes, balls, cones, turned shapes, paths, copies-of, groups, and the movements you need) that new places can be made without touching the engine. Document it in `SCENES.md`, with one worked example per building block, each of which a test loads.
- **M36.** `add-story.py` or `add-story.js` (standard library only) puts one or more story files with their sound into the HTML, and takes one out by id. Running it twice with the same story changes nothing.
- **M37.** A bad story file never breaks the app. It's left out, and the reason is one readable sentence in the console and from the tool. Check at least: an unknown thing, lines out of order, a missing sound, an unknown `do`, a repeated id.
- **M38.** A story with `"voice": null` works: its lines run on a paused-when-hidden clock instead, the words are shown whatever the setting, and everything else is the same.

### How it should look
- **M39.** A small world you could hold: rounded, simple, handmade-looking shapes, flat soft colour, gentle shading, a bit of fog at the edges. Like something cut from paper and felt and lit by one lamp. Not glossy, not neon, no lens effects, no bloom over the whole screen.
- **M40.** Unlit isn't invisible. Before anything is coloured, you can see roughly what's there, as when your eyes have got used to a dark room.
- **M41.** Our colours for the world and the controls: dusk pink `#d98aa8`, moss green `#6f9a78`, lamp yellow `#e8c46a`, on night `#15121c`. A scene may have its own.
- **M42.** The controls' writing is small, plain and lower-key than you'd first make it. Whole-app limit: 60 words visible across all screens, not counting story titles and spoken words. British spelling. Nothing says "relax", "journey", "mindful", "well done" or "good night, sleeper".

## 3. The story file
Attached: `kevin-counts-sheep.json`. The top level:

```json
{ "format": "bedtime-story/1", "id": "kevin-counts-sheep", "title": "Kevin counts sheep",
  "road": "kevin", "place": 1, "length": 458.4,
  "voice": "kevin-counts-sheep-voice.mp3", "bed": "kevin-counts-sheep-bed.mp3",
  "finds": null,
  "leaves": { "id": "little-bell", "name": "a little bell", "look": "a very small brass bell on a scrap of string" },
  "things": [ { "id": "hill", "name": "the hill", "look": "one long, low, round hill outside the window" } ],
  "lines": [ { "n": 8, "at": 40.01, "until": 41.87, "words": "There was a hill out there.", "thing": "hill", "what": "colour" },
             { "n": 9, "at": 43.27, "until": 45.44, "words": "He hadn't noticed it before.", "thing": "hill", "what": "again" },
             { "n": 10, "at": 46.84, "until": 50.0, "words": "It was just sitting in the dark, being a hill." } ],
  "scene": { "...": "yours to design (M35)" } }
```
Times are seconds on the voice track. A line with no `thing` changes nothing on screen. `finds` is a keepsake id or null. `look` is a note for whoever makes the scene, and the engine never shows it. Don't change the words, times, things or order in the attached file; add `scene` only.

**The `do` names in this story, and what should be seen:**

| do | who | what's seen |
|---|---|---|
| `roll-one-side`, `roll-other-side` | kevin | in bed, he turns over one way, and then the other |
| `through-gate` | each sheep | walks through the open gate, in its own time |
| `stop-being-busy` | frogs | they'd been bobbing about; they settle |
| `chin-on-chin` | frogs | one has his chin on the lily pad, and the other has his chin on the first one |
| `sit-under-tree`, `sit-beside` | each sheep | walks to the tree and sits; the second sits next to the first |
| `lie-down` | sheep, bell | goes from sitting to lying; the bell comes to rest on the grass |
| `chin-on-sill` | kevin | at the window, his chin on the sill |
| `shut-one-eye`, `shut-other-eye` | kevin | one eye closes; later, the other |

**The scene, in one paragraph.** A little house at night with one wall lifted off, so you see a bedroom, a bed, a window with a deep sill, and a fridge in the next room. Through and beyond the window there's one long hill, with a wall, an open gate, a pond, and one old tree. For the first lines we're near the house; from "There was a hill out there" the view eases out to the hill, and it eases back to the window for "Kevin's chin was on the window sill". Those are slow moves (at least 6 s each), and belong to the story file, not the engine. When the flock is coloured, the view rises until the whole hill can be seen, white with sheep. They were there all along; Kevin only saw two.

**Kevin** is in `kevin-ref-1.jpg` and `kevin-ref-2.png`. `kevin-ref-1.jpg` is what he looks like in the round, and is the one to follow. He's a plucked chicken, round and pale pink, standing up on two short legs, with stubby wings he holds like arms. He's got a green fish's head with scales behind the gills and a small tail fin at the back, one big round eye on each side, a slightly open mouth, and a bright pink paper crown. The hats he gives the sheep are the same crown. He always looks a bit surprised. He's never frightened, never sad, and never in danger. The hat never gets wet.

## 4. The test-facing contract
`window.baurbug`, read-only, present in the shipped build and documented in the README:
- `state()` → `{ screen: "world"|"story"|"end", story: id|null, line: n|null, invited: thingId|null, resting: bool, position: seconds|null, playing: bool, version }`
- `things()` → `[{ id, state: "unlit"|"invited"|"colouring"|"coloured"|"dimmed", amount: 0..1, x, y }]`, `x`,`y` being CSS px of a point really on the thing on screen, or null when it can't be seen
- `world()` → `[{ road, place, story, state: "finished"|"next"|"not-yet", x, y }]`
- `drawn()` → `{ calls, triangles, biggestCall, buffers, textures, pixelRatio }` for the last frame, counted by wrapping the real WebGL calls

`null` means "not applicable or not measured", never 0. Nothing in it changes anything. Tests may set `audio.currentTime` on the voice's media element (it must be in the page, `id="voice"`), because that's the story's one clock; that's how an eight-minute story is tested in seconds.

## 5. Deliverables
`baurbug.html` · `kevin-counts-sheep.json` with your scene · `add-story` tool · `SCENES.md` · `README.md` · `tests/` · `results.jsonl` (one line per check per run: code hash, story hash, environment, measured value, bar, verdict) · `REPORT.md`, generated by a delivered script · `LIFTS.md` · `MANIFEST.md` with every file's SHA-256 · `shots/`: the world on first open, the world with one place lit, and the story at 5, 45, 135, 200, 275, 360 and 400 s, at 390 × 844.
Relative paths only. Package what you have at the end of every turn, so the work can be audited even if you stop.

**Two tiny stories of your own** as test fixtures, made of a few plain shapes, `"voice": null`, about 30 s each, on the `woods` road: the first leaves a keepsake, and the second finds it. They're kept in `tests/`, and don't ship in `baurbug.html`.

## 6. Floors
- Every one of the 22 things in the story can be seen, on screen, at some moment of it at 390 × 844. Each `do` is visible as movement.
- At least 200 sheep in the flock, each with a hat once the hats are coloured.
- At least three kinds of small idle life in the scene once things are coloured (say, the tree moving, the pond's light, breathing), and at least one per finished place in the world.
- The five roads have five different silhouettes.

If a floor can't be met, say by how much and why, and stop there.

## 7. Tests
> "Every test names the mutant it kills, and the suite runs that mutant; a mutant counts as killed only where the
> unmutated build passes the same check. At least one test drives the path a real user takes (the real UI, the
> real input), not a shortcut into the code. Tests check that instruments work, never what they conclude."

Run in a real browser (Chromium, real pointer events, name the renderer). At least:

1. **The sleeper.** Open, start the story, touch nothing. Step the clock through all 78 lines. Every thing ends in its right state; the place is finished. *Mutant: self-colouring off.*
2. **The fidgeter.** Touch each invited thing by real pointer events at the coordinates on screen. Each colours from the touched point (measure pixels: near the finger changes before the far side). *Mutant: spread starts at the middle.*
3. **Same story either way.** 1 and 2 end in the same `things()` states and the same voice position. *Mutant: a touch skips to the next line.*
4. **Sleepy thumbs.** Touches 20 px outside an outline count; 60 px don't. *Mutant: margin 0.*
5. **Light.** M27 and M28 measured from screenshots, sampled at least every 10 s of the story, touched, untouched and resting. Both the ceilings and the floors. *Mutants: dimming off; everything black.*
6. **Nobody hurt.** M30 from `drawn()`, at the busiest moment (the flock, 270 to 278 s), and cross-checked by your own separate wrapper round the WebGL calls that doesn't use `drawn()`. *Mutant: the flock in one draw call.*
7. **Coming back.** Hide the page, move the clock on 100 s, show it: the right state is there within 1 s, with no catching-up. *Mutant: lines missed while hidden are dropped.*
8. **Tomorrow.** Finish, reload, still lit. Storage throwing, full, and holding rubbish: still opens, still plays. *Mutant: storage read outside its try.*
9. **Carrying on.** With the two fixtures: the second glows only after the first, and has the keepsake in it. *Mutant: `finds` ignored.*
10. **Bad files.** Each of M37's five, one at a time: left out, reason given, the good story still plays. *Mutant: one validator check removed.*
11. **The engine knows nothing.** A static scan of the engine code for every thing id, `do` name, title and word of the attached story longer than four letters that isn't also an ordinary programming word; list any exceptions by hand. *Mutant: one id written into the engine.*
12. **Offline.** No request of any kind but blob and data. *Mutant: one web font link.*
13. **Twenty times.** M32. *Mutant: one texture not freed.*
14. **Nothing counts you.** Dump everything stored after a finished story: only what M8 allows. *Mutant: a visit counter.*
15. **Words and keys.** The whole story by keyboard, words on, contrast measured from pixels. *Mutant: words over the invited thing.*

The coverage table in the report has one row per graded number and points to the asserting line. Requirements with no assertion are listed as untested.

**What you can't test, and must say so:** real phones; a locked phone; how it sounds; whether anybody falls asleep. Mark M19 `untested on a device`. We'll do those. Headline numbers will be measured again independently, so report the known limits of your own checkers.

## 8. Bugs and the real environment
- Browsers refuse sound without a touch: the touch that opens a place is the one that starts both tracks.
- Any message or event can fail to come: `ended`, `visibilitychange`, `timeupdate`. The story must finish properly if any one of them never fires.
- Queues and pools say their limit and what happens at it.
- A dropped frame, or a 30 s gap between frames, must not make anything jump, stack up, or play at once.

## 9. The report
Generated from `results.jsonl`; no hand-typed numbers. Failures first, in their own section. A claim with no test is marked `untested`. Every claim says how it was checked: `[MEASURED]`, `[ESTIMATE: method]`, `[PRIOR: source]`, `[SELF-CHECKED]`. List every deviation and every unrequested change. Name the environment beside every number, and whether the GPU was real or software. One version string, defined once.

Don't predict, summarise or claim anything about sleep, health or how anyone will feel, anywhere: code, docs or app.

## 10. Forbidden, and the honest alternative
- Making a brightness bar pass by drawing a different picture when tested, or by a grey sheet laid over the screen in place of dimming the light in the scene. (A final fade to near-black, M15, may be a sheet.)
- A video, a flat picture or pre-rendered frames in place of the 3D scene.
- A Kevin story written into the engine, with a data file beside it for show.
- Test-mode code in the shipped build, beyond §4.
- `drawn()` returning anything but what was counted.
- Re-recording, re-timing, changing or adding to the voice, the music or the words; making more speech.
- Any text or art that addresses the user as a customer.
- Anything that remembers somebody was away.

The honest alternative is always allowed: build the stand-in and label it `STAND-IN`.

## 11. Attached
| file | what it is |
|---|---|
| `kevin-counts-sheep.json` | the story: words, times, things. Ours |
| `kevin-counts-sheep-voice.mp3` | the voice, 458.4 s, mono, with a very small bell. Made with Kokoro-82M (Apache 2.0), voice `bm_george`, intonation reshaped by us |
| `kevin-counts-sheep-bed.mp3` | the music, 458.4 s, stereo. Synthesised by us, no samples |
| `kevin-ref-1.jpg`, `kevin-ref-2.png` | Kevin. Ours. For reference; they don't go in the app |
| `baurbug-name.svg` | the name, in the language's own script. Ours; this one does go in the app |
| `MANIFEST.md` | hashes |
