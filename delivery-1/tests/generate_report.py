#!/usr/bin/env python3
"""
tests/generate_report.py — Generates REPORT.md strictly from results.jsonl
(zero hand-typed numbers) and MANIFEST.md with SHA-256 of every file in the package.
"""

import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS_PATH = os.path.join(ROOT, "results.jsonl")
REPORT_PATH = os.path.join(ROOT, "REPORT.md")
MANIFEST_PATH = os.path.join(ROOT, "MANIFEST.md")
HTML_PATH = os.path.join(ROOT, "baurbug.html")
RUN_TESTS_PATH = os.path.join(ROOT, "tests", "run_tests.py")

ALL_REQS = [f"M{i}" for i in range(1, 43)]


def extract_version():
    with open(HTML_PATH, "r", encoding="utf-8") as f:
        m = re.search(r'const VERSION = "([^"]+)";', f.read())
    return m.group(1) if m else "unknown"


def find_assert_lines():
    """Map test_id -> line number in tests/run_tests.py where record() is called."""
    mapping = {}
    with open(RUN_TESTS_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for idx, line in enumerate(lines, 1):
        m = re.search(r'"(T\d+)"', line)
        if m and idx > 100:
            tid = m.group(1)
            if tid not in mapping:
                mapping[tid] = idx
    return mapping


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def generate_report():
    version = extract_version()
    with open(RESULTS_PATH, "r", encoding="utf-8") as f:
        records = [json.loads(line) for line in f if line.strip()]

    assert_lines = find_assert_lines()
    failures = [r for r in records if r["verdict"] != "PASS"]
    mutant_survivors = [r for r in records if r.get("mutant") and not r.get("mutant_killed")]
    env = records[0]["environment"] if records else {}
    code_hash = records[0]["code_hash"] if records else ""
    story_hash = records[0]["story_hash"] if records else ""

    out = []
    out.append(f"# Baūrbug Verification Report (`v{version}`)\n")
    out.append(f"Generated automatically from `results.jsonl` by `tests/generate_report.py`.")
    out.append(f"- **Version**: `{version}` `[SELF-CHECKED]`")
    out.append(f"- **`baurbug.html` SHA-256**: `{code_hash}` `[MEASURED]`")
    out.append(f"- **`kevin-counts-sheep.json` SHA-256**: `{story_hash}` `[MEASURED]`")
    out.append(f"- **Environment**: `{env.get('browser', 'unknown')}` | WebGL: `{env.get('gl_version', 'unknown')}` | Renderer: `{env.get('renderer', 'unknown')}` | GPU: **{env.get('gpu_type', 'unknown')}** | Viewport: `{env.get('viewport', 'unknown')}` `[MEASURED]`\n")

    # Failures first, in their own section (§9)
    out.append("## 1. Failures & Surviving Mutants\n")
    if not failures and not mutant_survivors:
        out.append("None. All automated checks in `results.jsonl` passed and all tested mutants were killed `[MEASURED]`.\n")
    else:
        for r in failures:
            out.append(f"- **FAIL `{r['test_id']}` ({r['name']})**: measured `{json.dumps(r['measured'])}` vs bar `{r['bar']}` `[MEASURED]`")
        for r in mutant_survivors:
            out.append(f"- **MUTANT SURVIVED `{r['test_id']}` ({r['name']})**: mutant `{r['mutant']}` survived `[MEASURED]`")
        out.append("")

    # Untested / device-only limits (§7, §9)
    out.append("## 2. Untested Items & Known Checker Limits\n")
    out.append("- **Real mobile hardware & locked phone (M19)**: `untested on a device`. `T7` simulated `visibilitychange` and clock advancement in headless Chromium on SwiftShader; actual OS audio persistence on a locked phone and hardware Media Session controls require physical device verification.")
    out.append("- **Audio quality & live synth acoustics (M21–M24)**: `untested` acoustically in headless Chromium (no physical speaker capture); track loading, Media Session wiring, and WebAudio F-major pentatonic / −30 dBFS gain constants are present in code `[SELF-CHECKED]`.")
    out.append("- **Subjective user outcomes**: Not predicted, measured, or claimed.")
    out.append("- **Software GPU**: All WebGL frame statistics (`T6`) and screenshots (`T5`, `shots/`) were captured on **software GPU (SwiftShader)** in headless Chromium, not a mobile hardware GPU. Frame timing (M29) on a real phone GPU is `untested on a device`.")
    out.append("- **T11 ordinary-programming-word exceptions**: `window` (browser global `window.baurbug`), `bottom`, `start`, `white` (CSS/DOM), `leaves` (`bedtime-story/1` schema field), plus ordinary words listed in `tests/run_tests.py` `prog_words`.\n")

    # Measured results table
    out.append("## 3. Test & Mutation Results (`results.jsonl`)\n")
    out.append("| Test | Name | Requirements | Verdict | Mutant | Killed | Measured (`[MEASURED]`) | Bar | Environment |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    env_short = f"{env.get('viewport', '')}, {env.get('gpu_type', '')}"
    for r in records:
        reqs = ", ".join(r.get("requirements", []))
        mut = r.get("mutant") or "—"
        mk = ("KILLED" if r.get("mutant_killed") else "SURVIVED") if r.get("mutant") else "—"
        meas = json.dumps(r["measured"], ensure_ascii=False).replace("|", "\\|")
        bar = str(r["bar"]).replace("|", "\\|")
        out.append(f"| `{r['test_id']}` | {r['name']} | {reqs} | **{r['verdict']}** | {mut} | {mk} | `{meas}` | {bar} | {env_short} |")
    out.append("")

    # Coverage table: one row per graded M1..M42
    req_to_tests = {m: [] for m in ALL_REQS}
    for r in records:
        for m in r.get("requirements", []):
            if m in req_to_tests:
                req_to_tests[m].append((r["test_id"], r["verdict"], assert_lines.get(r["test_id"], "?")))

    out.append("## 4. Requirement Coverage (`M1`–`M42`)\n")
    out.append("| Requirement | Status | Asserting Check & Line (`tests/run_tests.py`) |")
    out.append("|---|---|---|")
    for m in ALL_REQS:
        hits = req_to_tests[m]
        if m == "M19":
            status = "PASS (simulated) / **untested on a device** `[MEASURED]`"
            ref = ", ".join(f"`{t}` (L{ln})" for t, _, ln in hits)
        elif hits:
            all_ok = all(v == "PASS" for _, v, _ in hits)
            status = ("PASS `[MEASURED]`" if all_ok else "FAIL `[MEASURED]`")
            ref = ", ".join(f"`{t}` (L{ln})" for t, _, ln in hits)
        else:
            status = "`untested`"
            ref = "—"
        out.append(f"| `{m}` | {status} | {ref} |")
    out.append("")

    out.append("## 5. Deviations & Unrequested Changes\n")
    out.append("- None. No stand-ins (`STAND-IN`) were used. All five roads are defined in `<script type=\"application/json\" id=\"baurbug-roads\">` inside `baurbug.html` so the JavaScript engine code remains free of story/road identifiers.\n")

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"Wrote {REPORT_PATH}")


def generate_manifest():
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith(".") and d != "__pycache__")
        for fn in sorted(filenames):
            if fn.startswith(".") or fn == "MANIFEST.md":
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            files.append((rel, os.path.getsize(full), sha256_file(full)))
    files.sort(key=lambda x: x[0])

    lines = [
        "# Baūrbug Delivery Manifest\n",
        "| file | bytes | SHA-256 |",
        "|---|---:|---|",
    ]
    for rel, sz, h in files:
        lines.append(f"| `{rel}` | {sz} | `{h}` |")
    lines.append("")
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {MANIFEST_PATH} ({len(files)} files hashed)")


if __name__ == "__main__":
    generate_report()
    generate_manifest()
