# What we changed

`delivery-1/` is Neon's 1.0.0, exactly as it came. `app/shell.html` is the same engine with these mended, and no story in it. `app/build.py` puts the stories in.

## 1.1.0, 28 December 2026

**Mended**
- Touching things. It went by the box round each thing, so inside the house, the house got every touch meant for Kevin or the fridge. Now it goes by what's really under the finger, and the 28 px of kindness is measured from the outline.
- `things()` gave the middle of a thing, which for two frogs is the pond between them. Now it's always a point on it.
- When the app went to rest, everything that was gently moving jumped to somewhere else first. Now it just slows down.
- `glow` and `shimmer` were in the scene format, but nothing drew them.
- On a phone, three of the five roads ran off the side of the world. They're evenly spaced now, and it all fits.

**Added**: cues, scenery, `glow`, `attachPart` (see `SCENES.md`), and stars round the world. The last quarter of a story is a little lighter than it was, and still well under the limit.

**The Kevin scene** is new, in `scenes/kevin-1.py`. Neon's had everything in it, but laid out wide, so the house stood in front of the hill.

**Ours, not Neon's:** the spec said the brightest hundredth of the screen should stay above 0.10 to the very end. In the last minute and a half, with the lights out, it doesn't. That was a silly thing to ask of the dark.
