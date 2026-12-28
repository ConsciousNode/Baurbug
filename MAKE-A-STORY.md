# How to make a story

You need something to write in. That's all, for the first half. A story's only a text file, and if you stop after step 2 you've still made one.

## 1. Write it

Make a file in `stories/`. Name it with the road, the place and the title: `woods-4-the-lost-glove.txt`. Here's a whole tiny one:

```
title: The lost glove
road: woods 4
voice: george
finds: pencil
leaves: red-glove | a red glove | a small red woollen glove, a bit damp
---
wood        | It had stopped raining in the wood.                 | 2
glove       | There was a glove on the path.                      | 1.4
.           | It was only the one.                                | 2.6
mouse       | A mouse came and looked in it.                      | 1.6
mouse>get-in | It was just the right size, if you didn't mind having four spare rooms. | 3
.           | In.                                                 | 3
.           | And out.                                            | 4
wood-       | The wood went quiet.                                | 4
red-glove*  | In the morning, there'll be a glove by the door.    | 6
```

**The top half** is who, where and what:

| | |
|---|---|
| `title` | what it's called |
| `road` | `kevin`, `woods`, `coast`, `snow` or `stars`, and which place along it |
| `voice` | who reads it (step 3) |
| `finds` | the small thing the story before it left behind, or `-` |
| `leaves` | the small thing this one leaves: `short-name \| what it's called \| what it looks like` |
| `thing` | optional, as many as you like, for saying what something looks like: `thing: glove \| the glove \| red wool, one hole in the thumb` |

**Under the `---`,** every line has three parts: `what lights up | the words | how many seconds of quiet after`.

| write | and |
|---|---|
| `hill` | it glows, and can be coloured in. Once each |
| `hill+` | it stirs again |
| `hill>roll-over` | it does something. You make up the name |
| `hill-` | it goes dim |
| `hill*` | it's left behind for tomorrow. Once, and it's the thing in `leaves` |
| `.` | nothing new happens. Just listen |

There's a fourth part if you want it: `up`, `down` or `level` says where the voice lands at the end of the line, and `ring` rings a very small bell. Mostly you won't need them. `One.` goes up by itself and `Two.` comes down, because one means there's another coming. So do `In.` / `And out.`, `Up.` / `And down.` and `Pull.` / `And rest.`

### Things we've found out

- **Short sentences.** Read it out loud. If you run out of breath, so will they.
- **Nothing's in danger,** and nobody's in trouble. Something can be a bit wrong, if it's a small something.
- **Don't finish on anything clever.** Nobody'll be awake for it. Put your best bit in the middle.
- **Get slower.** One or two seconds of quiet at the start, four or five near the end, twelve after the last line.
- **Give them something to breathe with,** and bring it back at the end. Counting to two is plenty.
- **Never tell anybody to go to sleep.** It wakes them up.
- Fifty or sixty lines is six or seven minutes.

## 2. Check it

You need [Python](https://www.python.org/downloads/) for this bit, and nothing else. (Any from 3.10 to 3.14.)

```
python3 tools/make-story.py check stories/woods-4-the-lost-glove.txt
```

It tells you how long the story is, or which line to mend and why. (On Windows it's `python`, not `python3`.)

If you want it told in words, with no voice at all: `python3 tools/make-story.py quiet stories/…`

## 3. Give it a voice

You need two more things first. **ffmpeg**, from [ffmpeg.org](https://ffmpeg.org/download.html) (or `brew install ffmpeg`, or `sudo apt install ffmpeg`), and:

```
pip install numpy praat-parselmouth kokoro-onnx
```

### Your own voice

**This is the best one.** Any voice that's fond of them is better than a computer's.

1. Record each line by itself. A phone's fine. Somewhere with curtains is better than somewhere with tiles.
2. Number them in order: `001.wav`, `002.wav`, and so on. `.mp3`, `.m4a` and `.ogg` are all right too.
3. Put them in a folder, and:

```
python3 tools/make-story.py mine stories/woods-4-the-lost-glove.txt my-recordings
```

It trims the ends, evens them out, puts the quiet in and plays the music underneath. It doesn't change how you sound. (You can leave `kokoro-onnx` and `praat-parselmouth` out of the `pip` line if you're only doing this.)

Only ever use somebody's voice if they've said yes.

### A free computer voice

The voices we use are from **[Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)**, by hexgrad. The voices are under the Apache 2.0 licence, so anybody can have them. It runs on your own computer, with no account and nothing sent anywhere.

1. Make a folder called `voices` in here.
2. Put these two files in it, from the [kokoro-onnx downloads page](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) (about 350 MB for the two):
   - [`kokoro-v1.0.onnx`](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx)
   - [`voices-v1.0.bin`](https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin)
3. Then:

```
python3 tools/make-story.py voice stories/woods-4-the-lost-glove.txt
```

It takes a few minutes. After that it remembers what it's already said, so if you mend one line it only says one line again.

| in `voice:` | who | we have them for |
|---|---|---|
| `george` | English, a gentleman (`bm_george`) | Kevin, the woods, the snow |
| `emma` | English, a lady (`bf_emma`) | the coast |
| `nicole` | very nearly a whisper (`af_nicole`) | the stars |
| `heart` | American, a lady, wide awake (`af_heart`) | mornings |

There are more, and any of [Kokoro's own names](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) works. English ones only: names starting with `a` or `b`.

**Why it bends them.** Left alone, these voices fall off the end of every sentence, whatever they're saying. So the tool picks where each line lands: a thought that carries on stays up, and the end of one comes down softly. If a voice sounds rubbery, put `tune: no` in the top half, and it'll leave them be. Nicole always has it off. You can't bend a whisper.

## 4. What you get

In `out/`:

| | |
|---|---|
| `the-lost-glove-listen.mp3` | the whole thing, mixed. **Listen to this one** |
| `the-lost-glove-voice.mp3`, `-bed.mp3` | the voice and the music, separate, for the app |
| `the-lost-glove.json` | the story with every time worked out, for the app |

The music's made up fresh for each story, from its name. If you don't like yours, put `music seed: 12` in the top half, and try other numbers.

**To swap a voice,** change `voice:` and run it again. Always take the new `.json` as well: a different voice takes a different time to say things, and the app goes by the times.

## 5. Give it a place

The story needs something to colour in. That part's a `scene`, and how to write one is in [`SCENES.md`](SCENES.md). It's the hardest bit, so start by changing one of ours: open `scenes/kevin-1.py`, move something, and see what happens. When you've made `scenes/the-lost-glove.json`, put your three files from `out/` in `audio/`, and:

```
python3 app/build.py kevin-counts-sheep the-lost-glove
```

That makes a new `baurbug.html` with both stories in.

## 6. Give it to somebody

Keep it, or send it to one person, or open a pull request and we'll read it. If you'd like it in here, it should be all your own: your words, a voice that said yes, and nobody else's characters. You keep it. Say in the pull request that it's under the MIT licence like everything else.

## The small print

- This repo is MIT. The Kokoro voices are [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- Two of the helpers are GPLv3: `praat-parselmouth`, which bends the voice, and `espeak-ng`, which `kokoro-onnx` brings with it to work out how words are said. You install them yourself, and they aren't in this repo or in the stories. It only matters if you want to bundle the tools up and give them away as one thing.
- If you share a story read by a computer, say so. Ours do.
