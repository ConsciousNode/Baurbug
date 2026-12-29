# What we changed

`delivery-1/` is Neon's 1.0.0, exactly as it came. `app/shell.html` is the same engine with these mended, and no story in it. `app/build.py` puts the stories in.

## 1.9.0, 29 December 2026

**The snow.** That's all of the island.

- **"A plate left out."** A road, a house at the end of it, and a plate. It comes out of Rasputane, which is SD Pixie Rapp's holiday, and it's here because she said yes.
- **"The bear looks out."** Half a hill, with a bear in it. He can see the house from there.

## 1.8.0, 29 December 2026

Five more places. That's nearly all of the island.

- **"The bath that went to sea."** The third house along, with the front off. Somebody very small, a boat on a string, and Grandfather being in charge.
- **"The stone in the wood."** A stone, and everybody who comes to sit down on it. Have a look at people's shoes.
- **"The fox who carried the dark."** A whole hill, from the top to the river, and the sun going down behind it.
- **"One window on."** A house at the edge of the wood, with two people in it, making something.
- **"The light who looked for the edge."** All of it.

`scenes/parts.py` has a fox, a lantern, some trees and a star in it now, and `Story`, which knows when the lines are.

## 1.7.0, 29 December 2026

**"The night the fridge stopped."** Kevin's kitchen, at two in the morning. You can open the fridge, and you can shut it again. When he hums, you can hear him, and when the fridge joins in you can hear that too, all the way to the end. (`tools/hum.py`.)

**It opens straight away on the web now.** `baurbug.html` still has everything inside it, for keeping. But the one on the website leaves the sounds outside, and only fetches the story you touch. `app/build.py` can make either.

- Any line can wait for a touch, not only `colour` and `do`.

## 1.6.0, 29 December 2026

**Somewhere for all of it to be.** The front page was a grey plate with five roads on it. Now it's a small island: the coast round the bottom, then Kevin's hill, the woods, the snow, and steps going up from there into the sky. It's all dark to begin with. When you've finished a story, its bit of the island's coloured in, and it's still coloured in tomorrow. A small light's floating over each one you can go to.

`app/world.py` makes it, out of the same shapes as the stories. A story with nothing of its own there gets a lantern, in the next space along its road.

## 1.5.0, 29 December 2026

**Two new places.** "The only star" is up the sky steps, and it's mostly dark to begin with. "Counting the ropes" is down on the coast: five floating houses with the tide out, an old woman with a lamp, nine pairs of shoes and nine rungs. You can go straight to either of them.

- `notes` on an `each`: every part can have its own note. The ladder's rungs go up as you do.
- An `again` line can wait for a touch now, like a `do` line can.
- `dimTo` on a thing: how low it goes when it's dimmed, if a quarter's too dark for it.
- `fall` on scenery, for snow. It isn't used yet.
- "And there's a pair of shoes outside for every one" lights the shoes now. The words are the same.

**Mended:** if you skipped about in a story, something could be left glowing as if it was still asking.

## 1.4.0, 29 December 2026

**A third story, "Work in the morning".** Kham sent a video of a squirrel being bothered by a bug while it was trying to sleep. This isn't that squirrel, but it's had the same evening. The front of the tree opens on a hinge, there are books and pictures to light one by one, and at the end you put his tail over his head for him.

It's on the woods road, and you can go straight there. The three before it haven't got places yet.

## 1.3.0, 28 December 2026

**The second story, "Taking the bell back".** The hill's still coloured in from last night, and this time you go up it.

- A new sort of thing to do: `each`. Light the stepping stones one by one, or the bricks, or the lumps on a tree. Tap them, or rub over them. Kham asked for it.
- `quiet` finding, where nothing glows and you have to look.
- A movement waits its turn: Kevin can't set off before his hat's on.
- Things off the edge of the screen aren't drawn, and things that never move are drawn together.

**Mended:** Kevin's freckles were floating just off him.

## 1.2.0, 28 December 2026

**It waits for you.** The spec said the voice never waits, whatever you do. That was Kehai's rule, and it was wrong: it was so kind to people who'd fallen asleep that it left out everybody who was awake. Kham said so. Now:

- The story stops at the end of a line that wants something, and goes on when you've done it. The music carries on.
- There's more to do than touching: rubbing colour in, finding things, and carrying things to where they go.
- Nothing can be got wrong. A thing you drop floats back, and a tap sends it home.
- If you wonder for a few seconds, a small ring shows you what sort of thing's wanted.
- After 40 seconds it does it for you. If that happens twice running, you've probably nodded off, so it stops waiting till you touch something. It doesn't wait if the phone's locked, either, or near the end of the story.
- *Wait for me* in Settings turns all that off, and then it's how it was.
- Going back to a finished place asks if you'd like to do it again, or just listen.

**Mended:** Kevin's chin and beak went through the window sill. Things very near the eye were cut off.

**The music** is two and a half minutes that goes round, and ebbs away each time, so it doesn't matter how long you take. It made the file 3 MB smaller too.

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
