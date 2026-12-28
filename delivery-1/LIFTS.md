# Lifts and Embedded Assets (`LIFTS.md`)

All engine code (WebGL2/WebGL1 renderer, geometry generators, matrix math, WebAudio synth, timeline evaluator, UI, `add-story.py`, and test suite) was written from scratch for this project with **zero third-party libraries**.

The following assets from the ConsciousNode SoftWorks send package are embedded in `baurbug.html`:

| Asset | Embedded location in `baurbug.html` | Source / Owner | Original SHA-256 |
|---|---|---|---|
| `baurbug-name.svg` | `<div class="brand" id="brand"><svg ...>` | ConsciousNode SoftWorks (attached send package) | `ef1b919a79ccea123a036cdddfd197302d539132b479b9829b16ba7289346ff6` |
| `kevin-counts-sheep.json` (words, times, things, metadata) | `<script type="application/json" id="baurbug-stories">` (with authored `scene` added) | ConsciousNode SoftWorks (attached send package) | `297f05e704bbc40cd9c25b017904312b31dc718dd6138747e671530522e3c30e` |
| `kevin-counts-sheep-voice.mp3` | `<script type="text/plain" id="baurbug-audio-kevin-counts-sheep-voice">` (base64) | ConsciousNode SoftWorks (Kokoro-82M Apache 2.0, reshaped by ConsciousNode SoftWorks) | `e3b0ebf2884cf2482607a0479826599c9828dcb94f94a7554f9c3d6d70ecc6f4` |
| `kevin-counts-sheep-bed.mp3` | `<script type="text/plain" id="baurbug-audio-kevin-counts-sheep-bed">` (base64) | ConsciousNode SoftWorks (synthesised) | `7bd2051e9382c1aaf9dd1ed454175f80901a8822d854467de68cbb36869c5c8d` |
