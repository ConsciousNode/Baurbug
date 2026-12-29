# Baūrbug Scene Format (`scene-format/1`)

Every story in Baūrbug is a plain JSON file (`bedtime-story/1`). The engine contains no story-specific geometry, identifiers, or movement rules; everything visual lives in the story's `scene` object.

---

## Top-level `scene` object

```json
{
  "format": "scene-format/1",
  "sky": "#15121c",
  "fog": { "color": "#191522", "near": 16.0, "far": 42.0 },
  "light": { "dir": [0.35, 0.85, 0.42], "color": "#e8c46a", "ambient": "#30283a" },
  "camera": {
    "keyframes": [
      { "at": 0.0, "dur": 0.0, "pos": [0, 2.5, 9.0], "target": [0, 1.2, 0], "fov": 48 }
    ]
  },
  "things": { "<thingId>": { "...": "..." } },
  "actions": { "<doName>": { "...": "..." } },
  "keepsakes": { "<keepsakeId>": { "...": "..." } }
}
```

### Thing properties (`scene.things[id]`)

- `center`: `[x, y, z]` world-space centre used for self-colouring spread and screen projection.
- `parts`: array of building-block primitives (see below).
- `attachTo`: optional `thingId` to follow (e.g. a crown on a head or a bell at a neck).
- `attachOffset`: `[x, y, z]` local offset when `attachTo` is set.
- `revealOnInvite`: boolean (default `false`); when `true`, the thing stays hidden until its `colour`/`do`/`leave` line arrives.
- `keepsake`: boolean (default `false`); marks the object left by `what: "leave"`.
- `idle`: optional subtle motion once coloured: `{ "type": "sway"|"bob"|"breathe"|"shimmer"|"glow"|"hum", "amp": 0.03, "speed": 0.8 }`.
- `touch`: optional gentle response when touched after colouring: `{ "type": "nod"|"hop"|"pulse"|"sway", "amp": 0.1, "dur": 1.1 }`.
- `sound`: optional live WebAudio sound override: `{ "kind": "chime"|"soft", "cooldown": 4.0, "freq": 1046.5 }`.

---

## Building blocks (with worked examples)

Each JSON snippet below is a valid `parts` entry loaded by the test suite.

### 1. `ground` — deformed terrain heightfield

```json
{
  "example": "ground",
  "part": {
    "type": "ground",
    "size": [14.0, 14.0],
    "segments": [16, 16],
    "pos": [0, 0, -4],
    "hills": [
      { "x": 0.0, "z": -5.0, "r": 5.0, "h": 1.2 }
    ],
    "color": "#58785e",
    "unlitColor": "#1d202c"
  }
}
```

### 2. `box` — rectangular prism

```json
{
  "example": "box",
  "part": {
    "type": "box",
    "size": [1.2, 0.8, 0.9],
    "pos": [0.0, 0.4, 0.0],
    "rot": [0.0, 0.25, 0.0],
    "color": "#8a7165"
  }
}
```

### 3. `ball` — sphere or ellipsoid

```json
{
  "example": "ball",
  "part": {
    "type": "ball",
    "size": [0.45, 0.35, 0.40],
    "seg": 10,
    "pos": [0.0, 0.5, 0.0],
    "color": "#e8c46a",
    "emissive": 0.4
  }
}
```

### 4. `cone` — cone, cylinder, or tapered frustum

```json
{
  "example": "cone",
  "part": {
    "type": "cone",
    "rTop": 0.02,
    "rBot": 0.6,
    "h": 1.4,
    "seg": 10,
    "pos": [0.0, 0.7, 0.0],
    "color": "#5d8064"
  }
}
```

### 5. `lathe` — turned rotational shape from a 2D `[radius, y]` profile

```json
{
  "example": "lathe",
  "part": {
    "type": "lathe",
    "seg": 12,
    "pos": [0.0, 0.0, 0.0],
    "points": [
      [0.01, 0.0],
      [0.24, 0.12],
      [0.18, 0.42],
      [0.01, 0.55]
    ],
    "color": "#d98aa8"
  }
}
```

### 6. `path` — extruded ribbon/beam along a 3D polyline

```json
{
  "example": "path",
  "part": {
    "type": "path",
    "width": 0.28,
    "height": 0.40,
    "points": [
      [-2.0, 0.2, -1.0],
      [0.0, 0.3, -0.8],
      [2.0, 0.2, -1.1]
    ],
    "color": "#7b767c"
  }
}
```

### 7. `group` — named hierarchical container (targetable by `actions`)

```json
{
  "example": "group",
  "part": {
    "type": "group",
    "name": "lantern-body",
    "pos": [0.0, 0.5, 0.0],
    "rot": [0.0, 0.0, 0.0],
    "scale": [1.0, 1.0, 1.0],
    "children": [
      { "type": "box", "size": [0.4, 0.6, 0.4], "pos": [0, 0.3, 0], "color": "#8a7165" },
      { "type": "ball", "size": [0.15, 0.15, 0.15], "seg": 8, "pos": [0, 0.7, 0], "color": "#e8c46a", "emissive": 0.5 }
    ]
  }
}
```

### 8. `copies` — batched instanced array (explicit `instances` or deterministic `scatter`)

The renderer splits `copies` into instanced batches so no single draw call exceeds `maxBatchTriangles` (hard-capped below 20,000 triangles).

```json
{
  "example": "copies",
  "part": {
    "type": "copies",
    "maxBatchTriangles": 12000,
    "template": [
      { "type": "cone", "rTop": 0.02, "rBot": 0.25, "h": 0.7, "seg": 6, "pos": [0, 0.35, 0], "color": "#58785e" }
    ],
    "scatter": {
      "count": 24,
      "seed": 1001,
      "bounds": [-4.0, 4.0, -6.0, -1.0],
      "hills": [],
      "avoid": [{ "x": 0.0, "z": -3.0, "r": 1.0 }],
      "scaleRange": [0.85, 1.2],
      "yawRange": [-3.14, 3.14]
    }
  }
}
```

---

## Movements (`scene.actions`)

Each `do` name referenced by a story line maps to a declarative transition evaluated purely from `(audio.currentTime - line.at) / dur` so seeking or returning from background produces the exact pose with no catching-up rush:

```json
{
  "example": "action",
  "actions": {
    "lean": {
      "dur": 2.4,
      "targets": [
        { "part": "lantern-body", "pos": [0.2, 0.5, 0.0], "rot": [0.0, 0.0, 0.18], "scale": [1.0, 1.0, 1.0] }
      ]
    }
  }
}
```

When multiple things share the same `do` name with different destination poses, use `"byThing": { "<thingId>": [ ...targets ] }`. Setting `"part": null` and `"idleScale": 0.08` damps a thing's idle movement.

---

## What we added in 1.1.0

The format above is Neon's and still works as it was. These are extra:

- `scene.cues`: movements that happen *between* the lines, without colouring anything in. `{ "at": 34.3, "thing": "kevin", "do": "go-to-window" }`. The `do` has to be one of the scene's `actions`.
- `scene.scenery`: things nobody mentions, like stars and grass. `{ "parts": [...], "dim": 0.8 }`. Add `"with": "hill"` and it's coloured in, and dimmed, along with the hill.
- `glow` on a thing, 0 to 1: how hard it glows when it's its turn. Big things want less (a whole house is about 0.3).
- `attachPart`: with `attachTo`, which named group to follow. A hat wants the head.
- `idle` of `glow` and `shimmer` now do something.

### Things to do (1.2.0)

The story waits at every `colour` line for a touch. `scene.play` says when something else is wanted, by the line's number:

```json
"play": {
  "5":  false,
  "7":  { "type": "touch", "do": "open-shutters" },
  "8":  { "type": "paint", "size": 1.5, "dabs": 7 },
  "26": { "type": "carry", "pieces": [ { "part": "stone-0", "home": [-0.9, 2.0, -10.9], "rot": [0, 0.1, 0] } ] },
  "35": { "type": "find", "parts": ["frog-one", "frog-two"], "size": 0.45 },
  "45": { "type": "carry", "pieces": [ { "part": "hat-one-in", "from": [0.24, 0.86], "big": 1.7 } ] }
},
"waitsUntil": 280
```

- `false`: don't wait here.
- `touch`: the ordinary one. On a `do` line, the movement starts when it's touched. `do` makes a `colour` line move something too.
- `paint`: rub it with a finger. `size` is how big each dab is, and `dabs` is how many before the rest fills in.
- `find`: touch each of these named groups.
- `carry`: drag each named group to where it goes. With `from`, it starts at that part of the screen (across, down, 0 to 1) and goes home to wherever the scene has it. With `home`, it starts wherever the scene has it, and `home` is where it goes. The groups have to be at the top of the thing, not inside another group.
- `each`: light these named groups one by one, by touching them or rubbing over them. Nice for bricks, leaves, stepping stones. Any that are off the edge of the screen follow by themselves when the others are done.
- `waitsUntil`: after this many seconds, it never waits again. Put the doing in the first half, and leave the second half for falling asleep in.

More, from 1.3.0:

- `"quiet": true` on a `find`: nothing glows, and the ring waits a good while. For when finding it is the point.
- `also`, on an action: `{ "gate": [ ...targets ] }` moves another thing at the same time. `hop`: how many little steps to take on the way.
- `litWith`, on a thing: it's coloured in when that other thing is.
- `crowd`, on a thing: a list of its groups. Touch one, and only that one stirs.
- `notes`, on an `each`: a list of pitches, 200 to 1500, one for each part. A ladder can go up.
- `dimTo`, on a thing: how bright it stays when a line dims it. It's 0.22 if you don't say.
- `fall`, on scenery: `{ "height": 8, "speed": 0.34, "drift": 0.2 }`. It comes down that far and starts again, so make everything in it twice, the second lot `height` above the first.
- `play` can go on an `again` line as well.
- `"fixed": true` on a group that never moves: it's baked in with its neighbours, so the phone has less to draw.

`python3 tests/play.py baurbug.html <story>` plays it through with a mouse, and says if there's anything it couldn't do.

The easy way to write one is in Python: `scenes/parts.py` has shapes, a Kevin and a sheep in it, and `scenes/kevin-1.py` is a whole place made with them. Then `python3 app/build.py kevin-counts-sheep`, and `python3 tests/look.py baurbug.html kevin-counts-sheep look.png 5 40 120 300` takes its picture at those seconds.

**A phone's tall and thin.** Put things above and below each other, not side by side. At ten steps away you can only see about two and a half steps to either side.
