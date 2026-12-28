# Baūrbug

A single-file, offline WebGL bedtime story app (`baurbug.html`, version `1.0.0`) with zero external dependencies and zero network requests.

## Opening and using

Open `baurbug.html` directly from `file://` or any static web host. No build step, server, account, or internet connection is required.

- Tap a glowing place in the world to start its story.
- Tap an invited (glowing) thing to spread colour from your finger, or do nothing and let colour arrive on its own.
- Drag horizontally to look around up to 35° to either side.
- Press `Space` on a keyboard to touch the currently invited thing.
- Open Settings (top-right) to toggle Music or Words, or to forget saved places.

## Adding or removing stories (`add-story.py`)

`add-story.py` uses Python 3 standard library only and is idempotent (running it twice with the same story produces byte-identical output):

```bash
python3 add-story.py --html baurbug.html --add kevin-counts-sheep.json --audio-dir path/to/audio
python3 add-story.py --html baurbug.html --remove kevin-counts-sheep
```

See `SCENES.md` for the `scene-format/1` specification and worked examples.

## Test-facing contract (`window.baurbug`)

`window.baurbug` is a frozen, read-only object on `window`:

- `state()` → `{ screen: "world"|"story"|"end", story: id|null, line: n|null, invited: thingId|null, resting: bool, position: seconds|null, playing: bool, version }`
- `things()` → `[{ id, state: "unlit"|"invited"|"colouring"|"coloured"|"dimmed", amount: 0..1, x, y }]`
- `world()` → `[{ road, place, story, state: "finished"|"next"|"not-yet", x, y }]`
- `drawn()` → `{ calls, triangles, biggestCall, buffers, textures, pixelRatio }`

The voice `<audio id="voice">` element is the single story clock; tests may set `voice.currentTime` directly to step through a story.

## Queues and pools

- **Touch audio voice pool (`MAX_TOUCH_VOICES = 4`)**: At most 4 simultaneous WebAudio touch tones play at once; any additional touch while 4 voices are active is silently dropped.
- **Instanced batch cap (`maxBatchTriangles <= 18000`)**: `copies` primitives are automatically split into instanced draw batches so no single draw call exceeds 20,000 triangles.

## Running the tests and report generator

```bash
python3 tests/run_tests.py
python3 tests/generate_report.py
```

## Licence

- Engine code (`baurbug.html`, `add-story.py`, `tests/`, documentation): **MIT Licence**.
- Attached story text, voice, music, and `baurbug-name.svg`: **ConsciousNode SoftWorks** (see `LIFTS.md`).
