#!/usr/bin/env python3
"""
add-story.py — Add or remove bedtime-story/1 files (with audio) in baurbug.html.
Standard library only. MIT Licence.

Usage:
  python3 add-story.py --html baurbug.html --add story.json [story2.json ...] [--audio-dir dir] [--output out.html]
  python3 add-story.py --html baurbug.html --remove story-id [story-id2 ...] [--output out.html]
"""

import argparse
import base64
import json
import os
import re
import sys

VALID_ROADS = {"kevin", "woods", "coast", "snow", "stars"}
VALID_WHATS = {"colour", "again", "do", "dim", "leave"}

STORIES_RE = re.compile(
    r'(<script\s+type="application/json"\s+id="baurbug-stories">)(.*?)(</script>)',
    re.DOTALL,
)
AUDIO_BLOCK_RE = re.compile(
    r'\n?<script\s+type="text/plain"\s+id="baurbug-audio-([^"]+)"\s+data-mime="([^"]+)">(.*?)</script>',
    re.DOTALL,
)
AUDIO_MARKER = "<!-- BAURBUG_AUDIO_END -->"


def validate_story(story, story_dir, audio_dir=None, existing_ids=None):
    """Validate a bedtime-story/1 object. Returns (ok: bool, reason: str|None)."""
    if not isinstance(story, dict):
        return False, "Story file must contain a JSON object."

    if story.get("format") != "bedtime-story/1":
        return False, f"Story '{story.get('id', '?')}' has unsupported format '{story.get('format')}'."

    sid = story.get("id")
    if not isinstance(sid, str) or not sid.strip():
        return False, "Story is missing a valid string 'id'."

    if existing_ids is not None and sid in existing_ids:
        return False, f"Story id '{sid}' is repeated and was skipped."

    road = story.get("road")
    if road not in VALID_ROADS:
        return False, f"Story '{sid}' uses unknown road '{road}'."

    if not isinstance(story.get("place"), int) or story["place"] < 1:
        return False, f"Story '{sid}' must have a positive integer 'place'."

    length = story.get("length")
    if not isinstance(length, (int, float)) or length <= 0:
        return False, f"Story '{sid}' must have a positive numeric 'length'."

    things = story.get("things")
    if not isinstance(things, list):
        return False, f"Story '{sid}' is missing its 'things' list."

    thing_ids = set()
    for t in things:
        if not isinstance(t, dict) or not isinstance(t.get("id"), str) or not t["id"]:
            return False, f"Story '{sid}' has a thing without a valid 'id'."
        if t["id"] in thing_ids:
            return False, f"Story '{sid}' has a repeated thing id '{t['id']}'."
        thing_ids.add(t["id"])

    scene = story.get("scene")
    if not isinstance(scene, dict):
        return False, f"Story '{sid}' is missing a 'scene' object."

    scene_things = scene.get("things", {})
    if not isinstance(scene_things, dict):
        return False, f"Story '{sid}' has an invalid 'scene.things' object."

    actions = scene.get("actions", {})
    if not isinstance(actions, dict):
        return False, f"Story '{sid}' has an invalid 'scene.actions' object."

    lines = story.get("lines")
    if not isinstance(lines, list) or len(lines) == 0:
        return False, f"Story '{sid}' has no lines."

    prev_at = -1.0
    for idx, line in enumerate(lines):
        if not isinstance(line, dict):
            return False, f"Story '{sid}' has a non-object entry at line {idx}."
        at = line.get("at")
        until = line.get("until")
        if not isinstance(at, (int, float)) or not isinstance(until, (int, float)):
            return False, f"Story '{sid}' line {idx} is missing numeric 'at'/'until' times."
        if at < prev_at:
            return False, f"Story '{sid}' has lines out of order at line {line.get('n', idx)} ({at}s before {prev_at}s)."
        if until < at:
            return False, f"Story '{sid}' line {line.get('n', idx)} ends before it begins ({until}s < {at}s)."
        prev_at = at

        if "thing" in line and line["thing"] is not None:
            tid = line["thing"]
            if tid not in thing_ids:
                return False, f"Story '{sid}' references unknown thing '{tid}' at line {line.get('n', idx)}."
            what = line.get("what")
            if what not in VALID_WHATS:
                return False, f"Story '{sid}' uses unknown 'what' action '{what}' at line {line.get('n', idx)}."
            if what == "do":
                do_name = line.get("do")
                if not isinstance(do_name, str) or do_name not in actions:
                    return False, f"Story '{sid}' references unknown do '{do_name}' at line {line.get('n', idx)}."

    # Check audio files exist if specified
    for track in ("voice", "bed"):
        fname = story.get(track)
        if fname is not None:
            if not isinstance(fname, str) or not fname.strip():
                return False, f"Story '{sid}' has an invalid '{track}' filename."
            resolved = resolve_audio_path(fname, story_dir, audio_dir)
            if resolved is None:
                return False, f"Story '{sid}' is missing sound file '{fname}'."

    return True, None


def resolve_audio_path(fname, story_dir, audio_dir=None):
    candidates = []
    if os.path.isabs(fname):
        candidates.append(fname)
    if audio_dir:
        candidates.append(os.path.join(audio_dir, fname))
    if story_dir:
        candidates.append(os.path.join(story_dir, fname))
    candidates.append(fname)
    for c in candidates:
        if os.path.isfile(c):
            return c
    return None


def parse_html_store(html_text):
    m = STORIES_RE.search(html_text)
    if not m:
        raise ValueError("Could not locate <script id=\"baurbug-stories\"> in HTML.")
    raw = m.group(2).strip()
    stories = json.loads(raw) if raw else []
    audio_map = {}
    for am in AUDIO_BLOCK_RE.finditer(html_text):
        key = am.group(1)
        mime = am.group(2)
        b64 = am.group(3).strip()
        audio_map[key] = (mime, b64)
    return stories, audio_map


def write_html_store(html_text, stories, audio_map):
    # Sort stories deterministically by (road, place, id)
    stories_sorted = sorted(
        stories,
        key=lambda s: (str(s.get("road", "")), int(s.get("place", 0)), str(s.get("id", ""))),
    )
    stories_json = json.dumps(stories_sorted, ensure_ascii=False, separators=(",", ":"))
    # Escape </script> defensively
    stories_json = stories_json.replace("</script>", "<\\/script>")

    def repl_stories(match):
        return match.group(1) + stories_json + match.group(3)

    out = STORIES_RE.sub(repl_stories, html_text, count=1)

    # Strip existing audio script blocks and surrounding blank lines before marker
    out = AUDIO_BLOCK_RE.sub("", out)
    out = re.sub(r'\n+(' + re.escape(AUDIO_MARKER) + r')', r'\n\1', out)

    # Build deterministic audio blocks
    audio_blocks = []
    for key in sorted(audio_map.keys()):
        mime, b64 = audio_map[key]
        audio_blocks.append(
            f'<script type="text/plain" id="baurbug-audio-{key}" data-mime="{mime}">{b64}</script>'
        )
    audio_str = ("\n".join(audio_blocks) + "\n") if audio_blocks else ""

    if AUDIO_MARKER in out:
        out = out.replace(AUDIO_MARKER, audio_str + AUDIO_MARKER, 1)
    else:
        out = out.replace("</body>", audio_str + "\n" + AUDIO_MARKER + "\n</body>", 1)

    return out


def main():
    parser = argparse.ArgumentParser(description="Add or remove Baūrbug stories in baurbug.html")
    parser.add_argument("--html", required=True, help="Path to baurbug.html")
    parser.add_argument("--output", help="Optional output path (defaults to --html)")
    parser.add_argument("--add", nargs="*", default=[], help="Story JSON file(s) to add/update")
    parser.add_argument("--remove", nargs="*", default=[], help="Story id(s) to remove")
    parser.add_argument("--audio-dir", help="Optional directory to search for audio files")
    args = parser.parse_args()

    with open(args.html, "r", encoding="utf-8") as f:
        html_text = f.read()

    stories, audio_map = parse_html_store(html_text)
    by_id = {s["id"]: s for s in stories if isinstance(s, dict) and "id" in s}

    # Remove requested ids
    for rid in args.remove:
        if rid in by_id:
            del by_id[rid]
            audio_map.pop(f"{rid}-voice", None)
            audio_map.pop(f"{rid}-bed", None)
            print(f"Removed story '{rid}'.")
        else:
            print(f"Story '{rid}' was not present in {args.html}.", file=sys.stderr)

    # Add requested story files
    seen_in_batch = set()
    had_errors = False
    for path in args.add:
        story_dir = os.path.dirname(os.path.abspath(path))
        try:
            with open(path, "r", encoding="utf-8") as sf:
                story = json.load(sf)
        except Exception as e:
            print(f"Skipped '{path}': could not parse JSON ({e}).", file=sys.stderr)
            had_errors = True
            continue

        ok, reason = validate_story(story, story_dir, args.audio_dir, existing_ids=seen_in_batch)
        if not ok:
            print(reason, file=sys.stderr)
            had_errors = True
            continue

        sid = story["id"]
        seen_in_batch.add(sid)
        by_id[sid] = story

        # Embed audio tracks if present, remove stale ones if null
        for track in ("voice", "bed"):
            key = f"{sid}-{track}"
            fname = story.get(track)
            if fname is None:
                audio_map.pop(key, None)
            else:
                apath = resolve_audio_path(fname, story_dir, args.audio_dir)
                with open(apath, "rb") as af:
                    b64 = base64.b64encode(af.read()).decode("ascii")
                mime = "audio/mpeg" if fname.lower().endswith(".mp3") else "audio/ogg"
                audio_map[key] = (mime, b64)

        print(f"Added story '{sid}' from {path}.")

    new_html = write_html_store(html_text, list(by_id.values()), audio_map)
    out_path = args.output or args.html
    if out_path == args.html and new_html == html_text:
        print("No changes needed.")
    else:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(new_html)
        print(f"Wrote {out_path} ({len(new_html.encode('utf-8')):,} bytes).")

    return 0


if __name__ == "__main__":
    sys.exit(main())
