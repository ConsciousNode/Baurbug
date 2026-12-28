# Baūrbug Verification Report (`v1.0.0`)

Generated automatically from `results.jsonl` by `tests/generate_report.py`.
- **Version**: `1.0.0` `[SELF-CHECKED]`
- **`baurbug.html` SHA-256**: `482d41f4c9d04b73fc9b6227bdbb780fb7aa50035b8e727a2101e2a99d0c93b8` `[MEASURED]`
- **`kevin-counts-sheep.json` SHA-256**: `42795dc41bd3ddeabf35b6a6e1ce33e5d3196d4d145fa3bf5677cd4eee251154` `[MEASURED]`
- **Environment**: `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/156.0.0.0 Safari/537.36` | WebGL: `WebGL 2.0 (OpenGL ES 3.0 Chromium)` | Renderer: `ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)` | GPU: **software (SwiftShader)** | Viewport: `390x844@2x` `[MEASURED]`

## 1. Failures & Surviving Mutants

None. All automated checks in `results.jsonl` passed and all tested mutants were killed `[MEASURED]`.

## 2. Untested Items & Known Checker Limits

- **Real mobile hardware & locked phone (M19)**: `untested on a device`. `T7` simulated `visibilitychange` and clock advancement in headless Chromium on SwiftShader; actual OS audio persistence on a locked phone and hardware Media Session controls require physical device verification.
- **Audio quality & live synth acoustics (M21–M24)**: `untested` acoustically in headless Chromium (no physical speaker capture); track loading, Media Session wiring, and WebAudio F-major pentatonic / −30 dBFS gain constants are present in code `[SELF-CHECKED]`.
- **Subjective user outcomes**: Not predicted, measured, or claimed.
- **Software GPU**: All WebGL frame statistics (`T6`) and screenshots (`T5`, `shots/`) were captured on **software GPU (SwiftShader)** in headless Chromium, not a mobile hardware GPU. Frame timing (M29) on a real phone GPU is `untested on a device`.
- **T11 ordinary-programming-word exceptions**: `window` (browser global `window.baurbug`), `bottom`, `start`, `white` (CSS/DOM), `leaves` (`bedtime-story/1` schema field), plus ordinary words listed in `tests/run_tests.py` `prog_words`.

## 3. Test & Mutation Results (`results.jsonl`)

| Test | Name | Requirements | Verdict | Mutant | Killed | Measured (`[MEASURED]`) | Bar | Environment |
|---|---|---|---|---|---|---|---|---|
| `T1` | The sleeper | M9, M10, M15 | **PASS** | self-colouring off | KILLED | `{"wrong_states": [], "end_screen": "end"}` | 0 wrong states & screen=='end' | 390x844@2x, software (SwiftShader) |
| `T2` | The fidgeter | M10 | **PASS** | spread starts at the middle | KILLED | `{"near_delta": 11.55, "far_delta": 1.66, "touched_count": 20}` | near_delta > far_delta + 1.0 | 390x844@2x, software (SwiftShader) |
| `T3` | Same story either way | M9 | **PASS** | a touch skips to the next line | KILLED | `{"same_states": true, "sleeper_pos": 458.33, "fidgeter_pos": 458.33}` | identical thing states & voice position | 390x844@2x, software (SwiftShader) |
| `T4` | Sleepy thumbs | M12 | **PASS** | margin 0 | KILLED | `{"at_60px": "invited", "at_20px": "colouring"}` | 60px='invited', 20px='colouring'/'coloured' | 390x844@2x, software (SwiftShader) |
| `T5` | Light | M15, M18, M27, M28 | **PASS** | dimming off & everything black | KILLED | `{"world_lum": 0.00688, "invite_ratio": 4.36, "max_ch": 240, "end_lum": 0.00165, "ceiling_violations": [], "floor_violations": [], "warm_violations": []}` | world<=0.10, Q1..Q4<=0.14/0.11/0.08/0.05, p99>=0.10, invite>=1.5x, max_ch<=245, end<=0.004 | 390x844@2x, software (SwiftShader) |
| `T6` | Nobody hurt | M30 | **PASS** | flock in one draw call | KILLED | `{"drawn": {"biggestCall": 14960, "buffers": 171, "calls": 26, "pixelRatio": 2, "textures": 0, "triangles": 34904}, "ext_wrapper": {"biggest": 14960, "calls": 26, "tris": 34904}}` | calls<=80, tris<=120000, biggest<=20000, dpr<=2, ext==drawn | 390x844@2x, software (SwiftShader) |
| `T7` | Coming back | M19 | **PASS** | lines missed while hidden are dropped | KILLED | `{"coloured_after_100s_jump": 11, "total": 11}` | all 11 passed things coloured within 1s (note: real locked device is untested) | 390x844@2x, software (SwiftShader) |
| `T8` | Tomorrow | M3, M7 | **PASS** | storage read outside its try | KILLED | `{"still_lit_after_reload": true, "corrupt_storage_ok": true, "throwing_storage_ok": true}` | all true | 390x844@2x, software (SwiftShader) |
| `T9` | Carrying on | M5, M6, M38 | **PASS** | finds ignored | KILLED | `{"p2_locked_before": true, "p2_glows_after": true, "calls_with_keepsake": 3, "calls_without": 2}` | p2 glows only after p1 & keepsake rendered | 390x844@2x, software (SwiftShader) |
| `T10` | Bad files | M37 | **PASS** | one validator check removed | KILLED | `{"all_5_rejected": true, "reasons": {"unknown_thing": "Story 'bad-unknown-thing' references unknown thing 'nonexistent' at line 0.", "out_of_order": "Story 'bad-order' has lines out of order at line 1 (1.0s before 2.0s).", "missing_sound": "Story 'bad-sound' is missing sound file 'does-not-exist.mp3'.", "unknown_do": "Story 'bad-do' references unknown do 'unknown-move' at line 2.", "repeated_id": "Story 'bad-dup-thing' has a repeated thing id 'pine'."}}` | all 5 rejected with readable sentence | 390x844@2x, software (SwiftShader) |
| `T11` | The engine knows nothing | M34 | **PASS** | one id written into the engine | KILLED | `{"leaked_tokens": [], "scanned_tokens": 62}` | 0 leaked story tokens in engine | 390x844@2x, software (SwiftShader) |
| `T12` | Offline | M33 | **PASS** | one web font link | KILLED | `{"network_requests": [], "external_urls": []}` | 0 non-file/blob/data requests and 0 external URLs | 390x844@2x, software (SwiftShader) |
| `T13` | Twenty times | M32 | **PASS** | one buffer not freed | KILLED | `{"after_1st": {"buffers": 35, "textures": 0}, "after_20th": {"buffers": 35, "textures": 0}}` | buffers & textures after 20th == after 1st | 390x844@2x, software (SwiftShader) |
| `T14` | Nothing counts you | M8 | **PASS** | a visit counter | KILLED | `{"stored": {"finished": ["kevin-counts-sheep"], "settings": {"music": true, "words": false}}, "session_keys": []}` | only finished[] and settings{music,words} | 390x844@2x, software (SwiftShader) |
| `T15` | Words and keys | M25, M26 | **PASS** | words over the invited thing | KILLED | `{"font_size_px": 18, "pixel_contrast": 13.31, "overlaps_invited": false, "after_space": "colouring"}` | fontSize>=18px, contrast>=4.5, no overlap, Space colours invited thing | 390x844@2x, software (SwiftShader) |
| `T16` | SCENES.md worked examples | M35 | **PASS** | — | — | `{"examples_loaded": 8, "calls": 3, "triangles": 1484, "errors": 0}` | >=8 building block examples loaded with 0 errors | 390x844@2x, software (SwiftShader) |
| `T17` | Size and UI words | M33, M42 | **PASS** | — | — | `{"file_size_mb": 8.3, "visible_ui_words": 17, "forbidden_found": []}` | size<=14MB, visible_words<=60, 0 forbidden phrases | 390x844@2x, software (SwiftShader) |

## 4. Requirement Coverage (`M1`–`M42`)

| Requirement | Status | Asserting Check & Line (`tests/run_tests.py`) |
|---|---|---|
| `M1` | `untested` | — |
| `M2` | `untested` | — |
| `M3` | PASS `[MEASURED]` | `T8` (L740) |
| `M4` | `untested` | — |
| `M5` | PASS `[MEASURED]` | `T9` (L792) |
| `M6` | PASS `[MEASURED]` | `T9` (L792) |
| `M7` | PASS `[MEASURED]` | `T8` (L740) |
| `M8` | PASS `[MEASURED]` | `T14` (L1016) |
| `M9` | PASS `[MEASURED]` | `T1` (L236), `T3` (L353) |
| `M10` | PASS `[MEASURED]` | `T1` (L236), `T2` (L316) |
| `M11` | `untested` | — |
| `M12` | PASS `[MEASURED]` | `T4` (L405) |
| `M13` | `untested` | — |
| `M14` | `untested` | — |
| `M15` | PASS `[MEASURED]` | `T1` (L236), `T5` (L537) |
| `M16` | `untested` | — |
| `M17` | `untested` | — |
| `M18` | PASS `[MEASURED]` | `T5` (L537) |
| `M19` | PASS (simulated) / **untested on a device** `[MEASURED]` | `T7` (L674) |
| `M20` | `untested` | — |
| `M21` | `untested` | — |
| `M22` | `untested` | — |
| `M23` | `untested` | — |
| `M24` | `untested` | — |
| `M25` | PASS `[MEASURED]` | `T15` (L1089) |
| `M26` | PASS `[MEASURED]` | `T15` (L1089) |
| `M27` | PASS `[MEASURED]` | `T5` (L537) |
| `M28` | PASS `[MEASURED]` | `T5` (L537) |
| `M29` | `untested` | — |
| `M30` | PASS `[MEASURED]` | `T6` (L618) |
| `M31` | `untested` | — |
| `M32` | PASS `[MEASURED]` | `T13` (L976) |
| `M33` | PASS `[MEASURED]` | `T12` (L942), `T17` (L1162) |
| `M34` | PASS `[MEASURED]` | `T11` (L903) |
| `M35` | PASS `[MEASURED]` | `T16` (L1142) |
| `M36` | `untested` | — |
| `M37` | PASS `[MEASURED]` | `T10` (L849) |
| `M38` | PASS `[MEASURED]` | `T9` (L792) |
| `M39` | `untested` | — |
| `M40` | `untested` | — |
| `M41` | `untested` | — |
| `M42` | PASS `[MEASURED]` | `T17` (L1162) |

## 5. Deviations & Unrequested Changes

- None. No stand-ins (`STAND-IN`) were used. All five roads are defined in `<script type="application/json" id="baurbug-roads">` inside `baurbug.html` so the JavaScript engine code remains free of story/road identifiers.
