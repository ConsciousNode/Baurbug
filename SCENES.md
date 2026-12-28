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

The easy way to write one is in Python: `scenes/parts.py` has shapes, a Kevin and a sheep in it, and `scenes/kevin-1.py` is a whole place made with them. Then `python3 app/build.py kevin-counts-sheep`, and `python3 tests/look.py baurbug.html kevin-counts-sheep look.png 5 40 120 300` takes its picture at those seconds.

**A phone's tall and thin.** Put things above and below each other, not side by side. At ten steps away you can only see about two and a half steps to either side.
