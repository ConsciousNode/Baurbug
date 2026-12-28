#!/usr/bin/env python3
"""
tests/run_tests.py — Full Chromium test & mutation suite for Baūrbug.
Runs all 15 tests from SPEC.md §7 plus SCENES.md worked-example loading,
M42 UI word check, and captures the 9 required 390x844 screenshots in shots/.
Writes structured records to results.jsonl.
"""

import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import numpy as np
from PIL import Image
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_PATH = os.path.join(ROOT, "baurbug.html")
STORY_PATH = os.path.join(ROOT, "kevin-counts-sheep.json")
SCENES_MD = os.path.join(ROOT, "SCENES.md")
ADD_STORY = os.path.join(ROOT, "add-story.py")
RESULTS_PATH = os.path.join(ROOT, "results.jsonl")
SHOTS_DIR = os.path.join(ROOT, "shots")
FIXTURE1 = os.path.join(ROOT, "tests", "fixture-woods-1.json")
FIXTURE2 = os.path.join(ROOT, "tests", "fixture-woods-2.json")

os.makedirs(SHOTS_DIR, exist_ok=True)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def srgb_to_lin(arr):
    a = arr.astype(np.float64) / 255.0
    return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)


def measure_png(png_bytes):
    im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    arr = np.asarray(im)
    lin = srgb_to_lin(arr)
    lum = 0.2126 * lin[:, :, 0] + 0.7152 * lin[:, :, 1] + 0.0722 * lin[:, :, 2]
    return {
        "arr": arr,
        "lum": lum,
        "mean_lum": float(lum.mean()),
        "p99_lum": float(np.percentile(lum, 99)),
        "max_ch": int(arr.max()),
        "mean_r": float(arr[:, :, 0].mean()),
        "mean_b": float(arr[:, :, 2].mean()),
    }


def make_driver(width=390, height=844, dpr=2, extra_init_js=None):
    opts = Options()
    opts.binary_location = "/usr/bin/chromium"
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--use-gl=angle")
    opts.add_argument("--use-angle=swiftshader")
    opts.add_argument("--enable-unsafe-swiftshader")
    opts.add_argument("--enable-webgl")
    opts.add_argument("--ignore-gpu-blocklist")
    opts.add_argument("--autoplay-policy=no-user-gesture-required")
    opts.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    driver = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=opts)
    driver.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", {
        "width": width, "height": height, "deviceScaleFactor": dpr, "mobile": True
    })
    if extra_init_js:
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {"source": extra_init_js})
    return driver


def wait_world(driver, timeout=5.0):
    t0 = time.time()
    while time.time() - t0 < timeout:
        w = driver.execute_script("return window.baurbug ? window.baurbug.world() : [];")
        if w and w[0].get("x") is not None:
            return w
        time.sleep(0.1)
    return driver.execute_script("return window.baurbug ? window.baurbug.world() : [];")

def tap_css(driver, x, y):
    driver.execute_cdp_cmd("Input.dispatchMouseEvent", {
        "type": "mouseMoved", "x": float(x), "y": float(y), "button": "none"
    })
    driver.execute_cdp_cmd("Input.dispatchMouseEvent", {
        "type": "mousePressed", "x": float(x), "y": float(y), "button": "left", "clickCount": 1
    })
    time.sleep(0.04)
    driver.execute_cdp_cmd("Input.dispatchMouseEvent", {
        "type": "mouseReleased", "x": float(x), "y": float(y), "button": "left", "clickCount": 1
    })


def seek_voice(driver, sec, keep_playing=True):
    driver.execute_script("""
      const v = document.getElementById('voice');
      if (v) {
        v.currentTime = arguments[0];
        if (arguments[1]) {
          try { v.play().catch(()=>{}); } catch(_) {}
        }
      }
    """, float(sec), bool(keep_playing))


def make_mutant_html(tmpdir, name, old_str, new_str):
    with open(HTML_PATH, "r", encoding="utf-8") as f:
        src = f.read()
    assert old_str in src, f"Mutant target not found for {name}: {old_str[:60]}"
    out = os.path.join(tmpdir, f"mutant_{name}.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(src.replace(old_str, new_str, 1))
    return out


class Runner:
    def __init__(self):
        self.code_hash = sha256_file(HTML_PATH)
        self.story_hash = sha256_file(STORY_PATH)
        with open(STORY_PATH, "r", encoding="utf-8") as f:
            self.story = json.load(f)
        self.records = []
        self.tmpdir = tempfile.mkdtemp(prefix="baurbug_test_")
        self.env = self.probe_env()

    def probe_env(self):
        d = make_driver()
        d.get("about:blank")
        info = d.execute_script("""
          const c = document.createElement('canvas');
          const gl = c.getContext('webgl2') || c.getContext('webgl');
          const dbg = gl ? gl.getExtension('WEBGL_debug_renderer_info') : null;
          return {
            ua: navigator.userAgent,
            glVersion: gl ? gl.getParameter(gl.VERSION) : null,
            renderer: gl ? (dbg ? gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER)) : null
          };
        """)
        d.quit()
        is_sw = "swiftshader" in (info.get("renderer") or "").lower()
        return {
            "browser": info.get("ua", "Chromium"),
            "gl_version": info.get("glVersion"),
            "renderer": info.get("renderer"),
            "gpu_type": "software (SwiftShader)" if is_sw else "hardware",
            "viewport": "390x844@2x"
        }

    def record(self, test_id, name, reqs, measured, bar, passed, mutant_name=None, mutant_killed=None, notes=None):
        rec = {
            "test_id": test_id,
            "name": name,
            "requirements": reqs,
            "code_hash": self.code_hash,
            "story_hash": self.story_hash,
            "environment": self.env,
            "measured": measured,
            "bar": bar,
            "verdict": "PASS" if passed else "FAIL",
            "mutant": mutant_name,
            "mutant_killed": mutant_killed,
            "notes": notes
        }
        self.records.append(rec)
        status = "PASS" if passed else "FAIL"
        mk = f" | mutant({mutant_name})={'KILLED' if mutant_killed else 'SURVIVED'}" if mutant_name else ""
        print(f"[{status}] {test_id} {name}: {measured} (bar: {bar}){mk}")

    def run_sleeper_on(self, html_path):
        d = make_driver()
        try:
            d.get("file://" + html_path)
            time.sleep(0.6)
            d.execute_script("localStorage.clear();")
            d.refresh()
            time.sleep(0.7)
            places = wait_world(d)
            tap_css(d, places[0]["x"], places[0]["y"])
            time.sleep(0.6)
            # Step through all 78 lines
            for ln in self.story["lines"]:
                seek_voice(d, ln["at"] + 0.2)
                time.sleep(0.03)
            # Step to end so self-colouring & dim complete
            seek_voice(d, self.story["length"] - 0.5)
            time.sleep(0.35)
            things_end = d.execute_script("return window.baurbug.things();")
            seek_voice(d, self.story["length"])
            time.sleep(0.35)
            st_end = d.execute_script("return window.baurbug.state();")
            return things_end, st_end
        finally:
            d.quit()

    def test_1_sleeper(self):
        things_end, st_end = self.run_sleeper_on(HTML_PATH)
        expected_dim = {"hill", "house", "fridge"}
        wrong = []
        for t in things_end:
            want = "dimmed" if t["id"] in expected_dim else "coloured"
            if t["state"] != want:
                wrong.append((t["id"], t["state"], want))
        passed = (len(wrong) == 0 and st_end["screen"] == "end")

        # Mutant: self-colouring off
        m_path = make_mutant_html(
            self.tmpdir, "sleeper_no_auto",
            'if (elapsed >= 6.0) {',
            'if (false && elapsed >= 6.0) {'
        )
        m_things, _ = self.run_sleeper_on(m_path)
        m_wrong = [t["id"] for t in m_things if t["state"] != ("dimmed" if t["id"] in expected_dim else "coloured")]
        killed = passed and (len(m_wrong) > 0)

        self.sleeper_things = {t["id"]: t["state"] for t in things_end}
        self.sleeper_pos = st_end["position"]
        self.record(
            "T1", "The sleeper", ["M9", "M10", "M15"],
            {"wrong_states": wrong, "end_screen": st_end["screen"]},
            "0 wrong states & screen=='end'",
            passed, "self-colouring off", killed
        )

    def run_fidgeter_spread_check(self, html_path):
        """Tap left edge of 'house' when invited; check left side changes before right side."""
        d = make_driver()
        try:
            d.get("file://" + html_path)
            time.sleep(0.6)
            d.execute_script("localStorage.clear();")
            d.refresh()
            time.sleep(0.7)
            places = wait_world(d)
            tap_css(d, places[0]["x"], places[0]["y"])
            time.sleep(0.5)
            seek_voice(d, 193.0)
            time.sleep(0.85)
            # Camera is stationary (48..258s); tree is invited with 12s clean window
            inv_tree = d.execute_script("return window.baurbug.things().find(t => t.id === 'tree');")
            tx, ty = inv_tree["x"], inv_tree["y"]
            before = measure_png(d.get_screenshot_as_png())["arr"].astype(np.float64)
            tap_css(d, tx - 35, ty)
            time.sleep(0.45)  # mid-spread (total spread is 2.2s)
            mid = measure_png(d.get_screenshot_as_png())["arr"].astype(np.float64)
            diff = np.abs(mid - before).mean(axis=2)
            lx, rx, cy = int((tx - 35) * 2), int((tx + 35) * 2), int(ty * 2)
            near_delta = float(diff[cy-40:cy+40, lx-30:lx+30].mean())
            far_delta = float(diff[cy-40:cy+40, rx-30:rx+30].mean())
            return near_delta, far_delta
        finally:
            d.quit()

    def test_2_and_3_fidgeter_and_same(self):
        near_d, far_d = self.run_fidgeter_spread_check(HTML_PATH)
        spread_ok = near_d > far_d + 1.0

        # Also touch every invited thing through the whole story for Test 3
        d = make_driver()
        try:
            d.get("file://" + HTML_PATH)
            time.sleep(0.6)
            d.execute_script("localStorage.clear();")
            d.refresh()
            time.sleep(0.7)
            places = wait_world(d)
            tap_css(d, places[0]["x"], places[0]["y"])
            time.sleep(0.5)
            touched_count = 0
            for ln in self.story["lines"]:
                seek_voice(d, ln["at"] + 0.15)
                time.sleep(0.05)
                if ln.get("what") == "colour":
                    th = d.execute_script("return window.baurbug.things();")
                    hit = next((x for x in th if x["id"] == ln["thing"]), None)
                    if hit and hit["x"] is not None:
                        tap_css(d, hit["x"], hit["y"])
                        touched_count += 1
                        time.sleep(0.04)
            seek_voice(d, self.story["length"] - 0.5)
            time.sleep(0.35)
            f_things = {t["id"]: t["state"] for t in d.execute_script("return window.baurbug.things();")}
            seek_voice(d, self.story["length"])
            time.sleep(0.3)
            f_st = d.execute_script("return window.baurbug.state();")
        finally:
            d.quit()

        # Mutant for Test 2: spread starts at the middle
        m2_path = make_mutant_html(
            self.tmpdir, "spread_middle",
            "tn.spreadOrigin = touchWorldPt ? touchWorldPt.slice() : tn.worldCenter.slice();",
            "tn.spreadOrigin = tn.worldCenter.slice();"
        )
        m2_near, m2_far = self.run_fidgeter_spread_check(m2_path)
        m2_killed = spread_ok and not (m2_near > m2_far + 1.0)

        self.record(
            "T2", "The fidgeter", ["M10"],
            {"near_delta": round(near_d, 2), "far_delta": round(far_d, 2), "touched_count": touched_count},
            "near_delta > far_delta + 1.0",
            spread_ok, "spread starts at the middle", m2_killed
        )

        # Test 3: Same story either way
        same_states = (f_things == self.sleeper_things)
        same_pos = abs((f_st["position"] or 0) - (self.sleeper_pos or 0)) < 1.0
        t3_pass = same_states and same_pos

        # Mutant for Test 3: a touch skips to the next line
        m3_path = make_mutant_html(
            self.tmpdir, "touch_skips",
            "playTouchTone(tn.def.sound ? tn.def.sound.kind : \"soft\", tn.def.sound ? tn.def.sound.freq : null, speaking);",
            "if (voiceEl) voiceEl.currentTime += 15; playTouchTone('soft', null, speaking);"
        )
        d3 = make_driver()
        try:
            d3.get("file://" + m3_path)
            time.sleep(0.6)
            p = wait_world(d3)
            tap_css(d3, p[0]["x"], p[0]["y"])
            time.sleep(0.5)
            seek_voice(d3, 6.2)
            time.sleep(0.15)
            pos_before = d3.execute_script("return window.baurbug.state().position;")
            th = d3.execute_script("return window.baurbug.things();")
            h = next(x for x in th if x["id"] == "house")
            tap_css(d3, h["x"], h["y"])
            time.sleep(0.15)
            pos_after = d3.execute_script("return window.baurbug.state().position;")
            m3_killed = t3_pass and (pos_after - pos_before > 5.0)
        finally:
            d3.quit()

        self.record(
            "T3", "Same story either way", ["M9"],
            {"same_states": same_states, "sleeper_pos": round(self.sleeper_pos or 0, 2), "fidgeter_pos": round(f_st["position"] or 0, 2)},
            "identical thing states & voice position",
            t3_pass, "a touch skips to the next line", m3_killed
        )

    def run_sleepy_thumbs_on(self, html_path):
        d = make_driver()
        try:
            d.get("file://" + html_path)
            time.sleep(0.6)
            d.execute_script("localStorage.clear();")
            d.refresh()
            time.sleep(0.7)
            p = wait_world(d)
            tap_css(d, p[0]["x"], p[0]["y"])
            time.sleep(0.5)
            # Test on 'moon' at 101.8s (compact circular outline in sky, easy to test 20px vs 60px outside!)
            seek_voice(d, 102.0)
            time.sleep(0.35)
            # Get moon's exact screen coords and find its screen edge by querying a small offset
            # Even better: test on 'fridge' (line 1, 8.6s) or 'bed' (line 2, 16.2s) where we know exact outline
            # Let's use 'moon' at 102.0s: we can compute exact projected radius from canvas pixels!
            png = d.get_screenshot_as_png()
            m_info = d.execute_script("return window.baurbug.things().find(t => t.id === 'moon');")
            mx, my = m_info["x"], m_info["y"]
            # Find moon's top pixel edge in the screenshot (brightest vertical column at mx*2)
            arr = measure_png(png)["arr"]
            col = arr[:, int(mx * 2), :].mean(axis=1)
            ys = np.where(col > 45)[0]
            top_edge_css = (int(ys.min()) / 2.0) if len(ys) else (my - 30)

            # 1) Tap 60 px above top edge -> should NOT colour moon
            tap_css(d, mx, max(5, top_edge_css - 60))
            time.sleep(0.2)
            st_60 = d.execute_script("return window.baurbug.things().find(t => t.id === 'moon').state;")

            # 2) Tap 20 px above top edge -> SHOULD count (within 28 CSS px margin)
            tap_css(d, mx, max(5, top_edge_css - 20))
            time.sleep(0.2)
            st_20 = d.execute_script("return window.baurbug.things().find(t => t.id === 'moon').state;")
            return st_60, st_20
        finally:
            d.quit()

    def test_4_sleepy_thumbs(self):
        st_60, st_20 = self.run_sleepy_thumbs_on(HTML_PATH)
        passed = (st_60 == "invited" and st_20 in ("colouring", "coloured"))
        m_path = make_mutant_html(self.tmpdir, "margin_zero", "const SLEEPY_MARGIN_PX = 28;", "const SLEEPY_MARGIN_PX = 0;")
        m_60, m_20 = self.run_sleepy_thumbs_on(m_path)
        killed = passed and (m_20 == "invited")
        self.record(
            "T4", "Sleepy thumbs", ["M12"],
            {"at_60px": st_60, "at_20px": st_20},
            "60px='invited', 20px='colouring'/'coloured'",
            passed, "margin 0", killed
        )

    def test_5_light_and_shots(self):
        d = make_driver()
        try:
            d.get("file://" + HTML_PATH)
            time.sleep(0.7)
            d.execute_script("localStorage.clear();")
            d.refresh()
            time.sleep(0.8)

            # Shot 1: world-first-open.png
            w_png = d.get_screenshot_as_png()
            with open(os.path.join(SHOTS_DIR, "world-first-open.png"), "wb") as f:
                f.write(w_png)
            w_m = measure_png(w_png)

            places = wait_world(d)
            tap_css(d, places[0]["x"], places[0]["y"])
            time.sleep(0.5)

            # Check invited >= 1.5x unlit within 1s on 'house' (before 6.0s vs 6.9s)
            seek_voice(d, 4.0)
            time.sleep(0.25)
            unlit_m = measure_png(d.get_screenshot_as_png())
            seek_voice(d, 6.8)
            time.sleep(0.45)
            inv_m = measure_png(d.get_screenshot_as_png())
            # Measure house region (y 400..1200, x 80..700 in 2x px)
            unlit_house = float(unlit_m["lum"][400:1200, 80:700].mean())
            inv_house = float(inv_m["lum"][400:1200, 80:700].mean())
            invite_ratio = inv_house / max(1e-6, unlit_house)

            # Sample every 10 s across the story (0..450 s) + capture required shots
            quarter_bars = [0.14, 0.11, 0.08, 0.05]
            ceiling_violations = []
            floor_violations = []
            warm_violations = []
            max_ch_seen = w_m["max_ch"]
            req_shots = {5, 45, 135, 200, 275, 360, 400}
            sample_times = sorted(set(list(range(10, 455, 10)) + list(req_shots)))
            length = self.story["length"]

            for ts in sample_times:
                seek_voice(d, ts, keep_playing=True)
                time.sleep(0.18)
                png = d.get_screenshot_as_png()
                if ts in req_shots:
                    with open(os.path.join(SHOTS_DIR, f"story-{ts}s.png"), "wb") as f:
                        f.write(png)
                m = measure_png(png)
                if m["max_ch"] > max_ch_seen:
                    max_ch_seen = m["max_ch"]
                q = min(3, int((ts / length) * 4))
                bar = quarter_bars[q]
                if m["mean_lum"] > bar:
                    ceiling_violations.append((ts, round(m["mean_lum"], 4), bar))
                if ts >= 10 and m["p99_lum"] < 0.10:
                    floor_violations.append((ts, round(m["p99_lum"], 4)))
                if ts >= 10 and m["mean_r"] < m["mean_b"]:
                    warm_violations.append((ts, round(m["mean_r"], 1), round(m["mean_b"], 1)))

            # Check post-end luminance after 10s fade (M15, M27 <= 0.004)
            seek_voice(d, length)
            time.sleep(0.4)
            # Fast-forward end fade visual check by waiting or checking opacity after 10.5s
            time.sleep(10.5)
            end_m = measure_png(d.get_screenshot_as_png())

            # Return to world -> capture world-one-lit.png
            tap_css(d, 195, 422)
            time.sleep(0.8)
            w2_png = d.get_screenshot_as_png()
            with open(os.path.join(SHOTS_DIR, "world-one-lit.png"), "wb") as f:
                f.write(w2_png)

            passed = (
                w_m["mean_lum"] <= 0.10
                and len(ceiling_violations) == 0
                and len(floor_violations) == 0
                and len(warm_violations) == 0
                and max_ch_seen <= 245
                and invite_ratio >= 1.5
                and end_m["mean_lum"] <= 0.004
            )
        finally:
            d.quit()

        # Mutants: (a) dimming off -> violates Q4 ceiling; (b) everything black -> violates p99 floor
        m_nodim = make_mutant_html(
            self.tmpdir, "dimming_off",
            "const lightScale = computeLightScale(pos, activeStory.length);",
            "const lightScale = 2.4;"
        )
        dm1 = make_driver()
        try:
            dm1.get("file://" + m_nodim)
            time.sleep(0.6)
            p = wait_world(dm1)
            tap_css(dm1, p[0]["x"], p[0]["y"])
            time.sleep(0.4)
            seek_voice(dm1, 355)
            time.sleep(0.3)
            m1_lum = measure_png(dm1.get_screenshot_as_png())["mean_lum"]
            killed_nodim = passed and (m1_lum > 0.05)
        finally:
            dm1.quit()

        m_black = make_mutant_html(
            self.tmpdir, "all_black",
            "gl_FragColor = vec4(col, 1.0);",
            "gl_FragColor = vec4(0.0, 0.0, 0.0, 1.0);"
        )
        dm2 = make_driver()
        try:
            dm2.get("file://" + m_black)
            time.sleep(0.6)
            p = wait_world(dm2)
            tap_css(dm2, p[0]["x"], p[0]["y"])
            time.sleep(0.4)
            seek_voice(dm2, 45)
            time.sleep(0.3)
            m2_p99 = measure_png(dm2.get_screenshot_as_png())["p99_lum"]
            killed_black = passed and (m2_p99 < 0.10)
        finally:
            dm2.quit()

        self.record(
            "T5", "Light", ["M15", "M18", "M27", "M28"],
            {
                "world_lum": round(w_m["mean_lum"], 5),
                "invite_ratio": round(invite_ratio, 2),
                "max_ch": max_ch_seen,
                "end_lum": round(end_m["mean_lum"], 5),
                "ceiling_violations": ceiling_violations,
                "floor_violations": floor_violations,
                "warm_violations": warm_violations
            },
            "world<=0.10, Q1..Q4<=0.14/0.11/0.08/0.05, p99>=0.10, invite>=1.5x, max_ch<=245, end<=0.004",
            passed, "dimming off & everything black", (killed_nodim and killed_black)
        )

    def run_nobody_hurt_on(self, html_path):
        # Independent WebGL prototype wrapper (does not use window.baurbug.drawn())
        wrapper_js = """
        window.__extGL = { calls: 0, tris: 0, biggest: 0 };
        const patchProto = (proto) => {
          if (!proto || proto.__patchedExt) return;
          proto.__patchedExt = true;
          const origDE = proto.drawElements;
          proto.drawElements = function(mode, count, type, off) {
            const t = Math.floor(count / 3);
            window.__extGL.calls++; window.__extGL.tris += t;
            if (t > window.__extGL.biggest) window.__extGL.biggest = t;
            return origDE.apply(this, arguments);
          };
          if (proto.drawElementsInstanced) {
            const origDEI = proto.drawElementsInstanced;
            proto.drawElementsInstanced = function(mode, count, type, off, prim) {
              const t = Math.floor(count / 3) * prim;
              window.__extGL.calls++; window.__extGL.tris += t;
              if (t > window.__extGL.biggest) window.__extGL.biggest = t;
              return origDEI.apply(this, arguments);
            };
          }
          const origClear = proto.clear;
          proto.clear = function() {
            window.__extGL.calls = 0; window.__extGL.tris = 0; window.__extGL.biggest = 0;
            return origClear.apply(this, arguments);
          };
        };
        patchProto(window.WebGL2RenderingContext && WebGL2RenderingContext.prototype);
        patchProto(window.WebGLRenderingContext && WebGLRenderingContext.prototype);
        """
        d = make_driver(extra_init_js=wrapper_js)
        try:
            d.get("file://" + html_path)
            time.sleep(0.6)
            p = wait_world(d)
            tap_css(d, p[0]["x"], p[0]["y"])
            time.sleep(0.5)
            seek_voice(d, 275.0)
            time.sleep(0.4)
            dr = d.execute_script("return window.baurbug.drawn();")
            ext = d.execute_script("return window.__extGL;")
            return dr, ext
        finally:
            d.quit()

    def test_6_nobody_hurt(self):
        dr, ext = self.run_nobody_hurt_on(HTML_PATH)
        bars_ok = (
            dr["calls"] <= 80
            and dr["triangles"] <= 120000
            and dr["biggestCall"] <= 20000
            and dr["pixelRatio"] <= 2
            and ext["calls"] == dr["calls"]
            and ext["tris"] == dr["triangles"]
            and ext["biggest"] == dr["biggestCall"]
        )
        # Mutant: flock in one draw call (>20,000 triangles)
        m_path = make_mutant_html(
            self.tmpdir, "flock_one_call",
            "const maxTris = Math.min(p.maxBatchTriangles || 15000, 18000);",
            "const maxTris = 999999;"
        )
        m_dr, _ = self.run_nobody_hurt_on(m_path)
        killed = bars_ok and (m_dr["biggestCall"] > 20000)
        self.record(
            "T6", "Nobody hurt", ["M30"],
            {"drawn": dr, "ext_wrapper": ext},
            "calls<=80, tris<=120000, biggest<=20000, dpr<=2, ext==drawn",
            bars_ok, "flock in one draw call", killed
        )

    def run_coming_back_on(self, html_path):
        d = make_driver()
        try:
            d.get("file://" + html_path)
            time.sleep(0.6)
            d.execute_script("localStorage.clear();")
            d.refresh()
            time.sleep(0.7)
            p = wait_world(d)
            tap_css(d, p[0]["x"], p[0]["y"])
            time.sleep(0.5)
            seek_voice(d, 20.0)
            time.sleep(0.25)
            # Simulate hiding page, advancing clock by 100s, showing page
            d.execute_script("""
              Object.defineProperty(document, 'hidden', { configurable: true, get: () => true });
              document.dispatchEvent(new Event('visibilitychange'));
            """)
            seek_voice(d, 120.0)
            time.sleep(0.2)
            d.execute_script("""
              Object.defineProperty(document, 'hidden', { configurable: true, get: () => false });
              document.dispatchEvent(new Event('visibilitychange'));
            """)
            time.sleep(0.4)
            th = {t["id"]: t["state"] for t in d.execute_script("return window.baurbug.things();")}
            return th
        finally:
            d.quit()

    def test_7_coming_back(self):
        th = self.run_coming_back_on(HTML_PATH)
        # At 120s, house..moon should all be coloured (moon line 21 at 101.68s + 12s = 113.68s < 120s)
        expected_coloured = ["house", "fridge", "bed", "kevin", "hat", "window", "hill", "sheep-one", "sheep-two", "bell", "moon"]
        passed = all(th.get(k) == "coloured" for k in expected_coloured)

        m_path = make_mutant_html(
            self.tmpdir, "drop_hidden_lines",
            "lastStoryPosSeen = pos;\n        evaluateStoryTimeline(pos, true);",
            "lastStoryPosSeen = pos; /* dropped on return */"
        )
        # Also block immediate timeline jump catchup in mutant
        with open(m_path, "r", encoding="utf-8") as f:
            msrc = f.read()
        msrc = msrc.replace("if (pos < ln.at || !ln.thing) continue;", "if (pos < ln.at || (pos - ln.at > 15.0) || !ln.thing) continue;")
        with open(m_path, "w", encoding="utf-8") as f:
            f.write(msrc)
        m_th = self.run_coming_back_on(m_path)
        killed = passed and not all(m_th.get(k) == "coloured" for k in expected_coloured)
        self.record(
            "T7", "Coming back", ["M19"],
            {"coloured_after_100s_jump": sum(1 for k in expected_coloured if th.get(k) == "coloured"), "total": len(expected_coloured)},
            "all 11 passed things coloured within 1s (note: real locked device is untested)",
            passed, "lines missed while hidden are dropped", killed,
            notes="M19 tested via simulated visibilitychange in Chromium; real locked phone is untested on a device."
        )

    def test_8_tomorrow(self):
        d = make_driver()
        try:
            d.get("file://" + HTML_PATH)
            time.sleep(0.6)
            d.execute_script("localStorage.clear();")
            d.refresh()
            time.sleep(0.7)
            p = wait_world(d)
            tap_css(d, p[0]["x"], p[0]["y"])
            time.sleep(0.4)
            seek_voice(d, self.story["length"])
            time.sleep(0.4)
            d.refresh()
            time.sleep(0.7)
            w_after = d.execute_script("return window.baurbug.world();")
            still_lit = (w_after[0]["state"] == "finished")

            # Corrupt storage -> still opens & plays
            d.execute_script("localStorage.setItem('baurbug_v1', '{not valid json!!!');")
            d.refresh()
            time.sleep(0.7)
            corrupt_ok = (d.execute_script("return window.baurbug.state().screen;") == "world")
        finally:
            d.quit()

        # Storage throwing on read/write -> still opens
        throw_js = """
        Object.defineProperty(window, 'localStorage', {
          get() { throw new Error('SecurityError: storage blocked'); }
        });
        """
        d2 = make_driver(extra_init_js=throw_js)
        try:
            d2.get("file://" + HTML_PATH)
            time.sleep(0.7)
            throw_ok = (d2.execute_script("return window.baurbug.state().screen;") == "world")
        finally:
            d2.quit()

        passed = still_lit and corrupt_ok and throw_ok

        # Mutant: storage read outside try/catch
        m_path = make_mutant_html(
            self.tmpdir, "storage_no_try",
            "function loadStorage() {\n    try {",
            "function loadStorage() {\n    window.localStorage.getItem(STORAGE_KEY); try {"
        )
        d3 = make_driver(extra_init_js=throw_js)
        try:
            d3.get("file://" + m_path)
            time.sleep(0.6)
            w_len = d3.execute_script("return window.baurbug ? window.baurbug.world().length : 0;")
            errs = [l for l in d3.get_log("browser") if l["level"] == "SEVERE"]
            killed = passed and (w_len == 0 or len(errs) > 0)
        finally:
            d3.quit()

        self.record(
            "T8", "Tomorrow", ["M3", "M7"],
            {"still_lit_after_reload": still_lit, "corrupt_storage_ok": corrupt_ok, "throwing_storage_ok": throw_ok},
            "all true",
            passed, "storage read outside its try", killed
        )

    def test_9_carrying_on(self):
        # Build temp HTML with the two woods fixtures
        tmp_html = os.path.join(self.tmpdir, "woods_test.html")
        shutil.copyfile(HTML_PATH, tmp_html)
        subprocess.run([sys.executable, ADD_STORY, "--html", tmp_html, "--add", FIXTURE1, FIXTURE2], check=True, capture_output=True)

        def check_woods(path):
            d = make_driver()
            try:
                d.get("file://" + path)
                time.sleep(0.6)
                d.execute_script("localStorage.clear();")
                d.refresh()
                time.sleep(0.7)
                w0 = d.execute_script("return window.baurbug.world();")
                p1 = next(x for x in w0 if x["story"] == "woods-lantern-1")
                p2 = next(x for x in w0 if x["story"] == "woods-lantern-2")
                before_ok = (p1["state"] == "next" and p2["state"] == "not-yet")
                # Finish story 1 via storage (or play it to end)
                d.execute_script("localStorage.setItem('baurbug_v1', JSON.stringify({finished:['woods-lantern-1'], settings:{music:true,words:false}}));")
                d.refresh()
                time.sleep(0.7)
                w1 = d.execute_script("return window.baurbug.world();")
                p2_after = next(x for x in w1 if x["story"] == "woods-lantern-2")
                after_ok = (p2_after["state"] == "next")
                # Open story 2 and verify extra keepsake mesh was drawn (buffers/calls include keepsake)
                d.execute_script("document.querySelectorAll('.place-btn').forEach(b => { if (b.getAttribute('aria-label')==='Beyond the brook') b.click(); });")
                time.sleep(0.5)
                dr2 = d.execute_script("return window.baurbug.drawn();")
                return before_ok, after_ok, dr2["calls"]
            finally:
                d.quit()

        b_ok, a_ok, calls_with = check_woods(tmp_html)
        # Mutant: finds ignored
        m_woods = os.path.join(self.tmpdir, "mutant_no_finds.html")
        with open(tmp_html, "r", encoding="utf-8") as f:
            msrc = f.read()
        msrc = msrc.replace("if (gl && story.finds && sc.keepsakes && sc.keepsakes[story.finds]) {", "if (false && gl && story.finds) {")
        with open(m_woods, "w", encoding="utf-8") as f:
            f.write(msrc)
        _, _, calls_without = check_woods(m_woods)

        passed = b_ok and a_ok and (calls_with > calls_without)
        killed = passed and (calls_without < calls_with)
        self.record(
            "T9", "Carrying on", ["M5", "M6", "M38"],
            {"p2_locked_before": b_ok, "p2_glows_after": a_ok, "calls_with_keepsake": calls_with, "calls_without": calls_without},
            "p2 glows only after p1 & keepsake rendered",
            passed, "finds ignored", killed
        )

    def test_10_bad_files(self):
        # 5 bad story variants per M37
        base = json.load(open(FIXTURE1, "r", encoding="utf-8"))
        bad_cases = {}

        b1 = json.loads(json.dumps(base)); b1["id"] = "bad-unknown-thing"; b1["lines"][0]["thing"] = "nonexistent"
        bad_cases["unknown_thing"] = b1

        b2 = json.loads(json.dumps(base)); b2["id"] = "bad-order"; b2["lines"][1]["at"] = 1.0; b2["lines"][1]["until"] = 1.5
        bad_cases["out_of_order"] = b2

        b3 = json.loads(json.dumps(base)); b3["id"] = "bad-sound"; b3["voice"] = "does-not-exist.mp3"
        bad_cases["missing_sound"] = b3

        b4 = json.loads(json.dumps(base)); b4["id"] = "bad-do"; b4["lines"][2]["do"] = "unknown-move"
        bad_cases["unknown_do"] = b4

        b5 = json.loads(json.dumps(base)); b5["id"] = "bad-dup-thing"; b5["things"].append({"id": "pine", "name": "dup"})
        bad_cases["repeated_id"] = b5

        reasons = {}
        all_rejected = True
        for k, obj in bad_cases.items():
            p_json = os.path.join(self.tmpdir, f"{k}.json")
            with open(p_json, "w", encoding="utf-8") as f:
                json.dump(obj, f)
            tmp_h = os.path.join(self.tmpdir, f"test_{k}.html")
            shutil.copyfile(HTML_PATH, tmp_h)
            res = subprocess.run([sys.executable, ADD_STORY, "--html", tmp_h, "--add", p_json], capture_output=True, text=True)
            reasons[k] = res.stderr.strip()
            with open(tmp_h, "r", encoding="utf-8") as f:
                if obj["id"] in f.read():
                    all_rejected = False
            if not reasons[k]:
                all_rejected = False

        # Mutant: remove unknown_do check from add-story.py
        m_tool = os.path.join(self.tmpdir, "mutant_add_story.py")
        with open(ADD_STORY, "r", encoding="utf-8") as f:
            tsrc = f.read()
        tsrc = tsrc.replace('if not isinstance(do_name, str) or do_name not in actions:', 'if False:')
        with open(m_tool, "w", encoding="utf-8") as f:
            f.write(tsrc)
        tmp_h = os.path.join(self.tmpdir, "test_m_bad_do.html")
        shutil.copyfile(HTML_PATH, tmp_h)
        subprocess.run([sys.executable, m_tool, "--html", tmp_h, "--add", os.path.join(self.tmpdir, "unknown_do.json")], capture_output=True, text=True)
        with open(tmp_h, "r", encoding="utf-8") as f:
            m_accepted = "bad-do" in f.read()
        killed = all_rejected and m_accepted

        self.record(
            "T10", "Bad files", ["M37"],
            {"all_5_rejected": all_rejected, "reasons": reasons},
            "all 5 rejected with readable sentence",
            all_rejected, "one validator check removed", killed
        )

    def test_11_engine_knows_nothing(self):
        # Scan engine code (HTML outside embedded stories, roads config, and audio blocks)
        with open(HTML_PATH, "r", encoding="utf-8") as f:
            html = f.read()
        engine = re.sub(r'<script\s+type="application/json"\s+id="baurbug-stories">.*?</script>', '', html, flags=re.DOTALL)
        engine = re.sub(r'<script\s+type="application/json"\s+id="baurbug-roads">.*?</script>', '', engine, flags=re.DOTALL)
        engine = re.sub(r'<script\s+type="text/plain"\s+id="baurbug-audio-[^"]+">.*?</script>', '', engine, flags=re.DOTALL)
        engine_lower = engine.lower()

        # Forbidden tokens: all thing IDs, do names, title, and >4-letter story words minus ordinary programming words
        prog_words = {
            "there", "before", "started", "again", "small", "something", "second", "other",
            "about", "where", "every", "first", "under", "still", "resting", "quiet",
            "through", "along", "after", "going", "stopped", "looked", "window", "floor",
            "light", "round", "little", "their", "would", "could", "should", "night",
            "frame", "front", "right", "sides", "being", "never", "thing", "things", "place",
            "color", "colour", "world", "story", "sound", "voice", "music", "words", "count", "bottom", "leaves", "start", "white", "window"
        }
        tokens = set()
        for t in self.story["things"]:
            tid = t["id"].lower()
            if (len(tid) > 4 or "-" in tid) and tid not in prog_words:
                tokens.add(tid)
        for ln in self.story["lines"]:
            if ln.get("do"):
                tokens.add(ln["do"].lower())
            for w in re.findall(r"[a-zA-Z]{5,}", ln.get("words", "")):
                wl = w.lower()
                if wl not in prog_words:
                    tokens.add(wl)
        tokens.add(self.story["title"].lower())
        tokens.add(self.story["id"].lower())

        def scan(text):
            hits = []
            for tok in sorted(tokens):
                if re.search(r'(?<![a-z0-9_-])' + re.escape(tok) + r'(?![a-z0-9_-])', text):
                    hits.append(tok)
            return hits

        hits = scan(engine_lower)
        passed = (len(hits) == 0)

        # Mutant: one id written into the engine
        m_hits = scan(engine_lower + "\n// sheep-one\n")
        killed = passed and ("sheep-one" in m_hits)

        self.record(
            "T11", "The engine knows nothing", ["M34"],
            {"leaked_tokens": hits, "scanned_tokens": len(tokens)},
            "0 leaked story tokens in engine",
            passed, "one id written into the engine", killed
        )

    def test_12_offline(self):
        def check_net(path):
            d = make_driver()
            try:
                d.execute_cdp_cmd("Network.enable", {})
                d.get("file://" + path)
                time.sleep(0.7)
                # Inspect PerformanceResourceTiming entries
                reqs = d.execute_script("""
                  return performance.getEntriesByType('resource').map(e => e.name);
                """)
                bad = [u for u in reqs if not (u.startswith("file:") or u.startswith("blob:") or u.startswith("data:"))]
                # Also static check for http:// or https:// in engine HTML (outside comments)
                with open(path, "r", encoding="utf-8") as f:
                    raw = f.read()
                raw_no_comments = re.sub(r'<!--.*?-->', '', raw, flags=re.DOTALL)
                # Strip SVG xmlns which is an XML namespace URI, not a network request
                raw_no_xmlns = raw_no_comments.replace('http://www.w3.org/2000/svg', '')
                ext_urls = re.findall(r'https?://[^\s"\'<>]+', raw_no_xmlns)
                return bad, ext_urls
            finally:
                d.quit()

        bad, ext_urls = check_net(HTML_PATH)
        passed = (len(bad) == 0 and len(ext_urls) == 0)
        m_path = make_mutant_html(
            self.tmpdir, "web_font",
            "<title>Baūrbug</title>",
            '<title>Baūrbug</title><link rel="stylesheet" href="https://fonts.example.invalid/css">'
        )
        m_bad, m_ext = check_net(m_path)
        killed = passed and (len(m_ext) > 0 or len(m_bad) > 0)
        self.record(
            "T12", "Offline", ["M33"],
            {"network_requests": bad, "external_urls": ext_urls},
            "0 non-file/blob/data requests and 0 external URLs",
            passed, "one web font link", killed
        )

    def run_twenty_times_on(self, html_path):
        d = make_driver()
        try:
            d.get("file://" + html_path)
            time.sleep(0.6)
            counts = []
            for i in range(20):
                d.execute_script("const b = document.querySelector('.place-btn'); if (b) b.click();")
                time.sleep(0.08)
                d.execute_script("document.getElementById('btn-back').click();")
                time.sleep(0.08)
                dr = d.execute_script("return window.baurbug.drawn();")
                counts.append((dr["buffers"], dr["textures"]))
            return counts[0], counts[-1]
        finally:
            d.quit()

    def test_13_twenty_times(self):
        first, last = self.run_twenty_times_on(HTML_PATH)
        passed = (first == last)
        m_path = make_mutant_html(
            self.tmpdir, "leak_buffer",
            "function disposeStoryGPU() {",
            "function disposeStoryGPU() { gl.createBuffer(); /* leak */"
        )
        m_first, m_last = self.run_twenty_times_on(m_path)
        killed = passed and (m_last[0] > m_first[0])
        self.record(
            "T13", "Twenty times", ["M32"],
            {"after_1st": {"buffers": first[0], "textures": first[1]}, "after_20th": {"buffers": last[0], "textures": last[1]}},
            "buffers & textures after 20th == after 1st",
            passed, "one buffer not freed", killed
        )

    def test_14_nothing_counts_you(self):
        def dump_storage(path):
            d = make_driver()
            try:
                d.get("file://" + path)
                time.sleep(0.5)
                d.execute_script("localStorage.clear(); sessionStorage.clear();")
                d.refresh()
                time.sleep(0.6)
                p = wait_world(d)
                tap_css(d, p[0]["x"], p[0]["y"])
                time.sleep(0.4)
                seek_voice(d, self.story["length"])
                time.sleep(0.4)
                return d.execute_script("return { ls: Object.assign({}, localStorage), ss: Object.assign({}, sessionStorage) };")
            finally:
                d.quit()

        st = dump_storage(HTML_PATH)
        ls_keys = list(st["ls"].keys())
        ss_keys = list(st["ss"].keys())
        ok = (ls_keys == ["baurbug_v1"] and len(ss_keys) == 0)
        parsed = json.loads(st["ls"]["baurbug_v1"]) if ok else {}
        allowed_ok = ok and set(parsed.keys()) == {"finished", "settings"} and set(parsed["settings"].keys()) == {"music", "words"}

        m_path = make_mutant_html(
            self.tmpdir, "visit_counter",
            "settings: { music: !!persist.settings.music, words: !!persist.settings.words }",
            "settings: { music: !!persist.settings.music, words: !!persist.settings.words }, visits: 1"
        )
        m_st = dump_storage(m_path)
        m_parsed = json.loads(m_st["ls"].get("baurbug_v1", "{}"))
        killed = allowed_ok and ("visits" in m_parsed)
        self.record(
            "T14", "Nothing counts you", ["M8"],
            {"stored": parsed, "session_keys": ss_keys},
            "only finished[] and settings{music,words}",
            allowed_ok, "a visit counter", killed
        )

    def run_words_and_keys_on(self, html_path):
        d = make_driver()
        try:
            d.get("file://" + html_path)
            time.sleep(0.6)
            d.execute_script("localStorage.clear();")
            d.refresh()
            time.sleep(0.7)
            # Turn words on via real Settings UI
            d.execute_script("document.getElementById('btn-settings').click();")
            time.sleep(0.15)
            d.execute_script("document.getElementById('tog-words').click();")
            time.sleep(0.15)
            d.execute_script("document.getElementById('btn-close-settings').click();")
            time.sleep(0.15)
            # Start story via keyboard Enter on first place button
            btn = d.execute_script("return document.querySelector('.place-btn');")
            btn.send_keys(Keys.ENTER)
            time.sleep(0.5)
            seek_voice(d, 6.4)
            time.sleep(0.65)
            # Measure caption font size, contrast, and non-overlap with invited thing
            cap_info = d.execute_script("""
              const el = document.getElementById('captions-inner');
              const r = el.getBoundingClientRect();
              const cs = getComputedStyle(el);
              return { text: el.textContent, fontSize: parseFloat(cs.fontSize), rect: {x:r.x, y:r.y, w:r.width, h:r.height} };
            """)
            inv = d.execute_script("return window.baurbug.things().find(t => t.id === window.baurbug.state().invited);")
            # Overlap check
            cr = cap_info["rect"]
            overlaps = False
            if inv and inv["x"] is not None and cr["h"] > 0:
                overlaps = (cr["x"] - 20 <= inv["x"] <= cr["x"] + cr["w"] + 20 and cr["y"] - 25 <= inv["y"] <= cr["y"] + cr["h"] + 25)
            # Measure contrast from pixels inside caption box
            png = d.get_screenshot_as_png()
            m = measure_png(png)
            x0, y0 = int(cr["x"] * 2), int(cr["y"] * 2)
            x1, y1 = int((cr["x"] + cr["w"]) * 2), int((cr["y"] + cr["h"]) * 2)
            patch_lum = m["lum"][max(0, y0):min(m["lum"].shape[0], y1), max(0, x0):min(m["lum"].shape[1], x1)]
            bg_l = float(np.percentile(patch_lum, 10))
            fg_l = float(np.percentile(patch_lum, 99))
            contrast = (fg_l + 0.05) / (bg_l + 0.05)
            # Press Space to touch invited thing
            d.find_element("tag name", "body").send_keys(Keys.SPACE)
            time.sleep(0.25)
            after_space = d.execute_script("return window.baurbug.things().find(t => t.id === 'house').state;")
            return cap_info["fontSize"], contrast, overlaps, after_space
        finally:
            d.quit()

    def test_15_words_and_keys(self):
        fs, contrast, overlaps, after_space = self.run_words_and_keys_on(HTML_PATH)
        passed = (fs >= 18.0 and contrast >= 4.5 and (not overlaps) and after_space in ("colouring", "coloured"))
        # Mutant: force captions over the center where invited house sits
        m_path = make_mutant_html(
            self.tmpdir, "words_overlap",
            "#captions.top { bottom: auto; top: 58px; }",
            "#captions.top { bottom: auto; top: 400px; }"
        )
        with open(m_path, "r", encoding="utf-8") as mf:
            ms = mf.read().replace("bottom: 20px; z-index: 18;", "top: 400px; bottom: auto; z-index: 18;")
        with open(m_path, "w", encoding="utf-8") as mf:
            mf.write(ms)
        _, _, m_overlaps, _ = self.run_words_and_keys_on(m_path)
        killed = passed and m_overlaps
        self.record(
            "T15", "Words and keys", ["M25", "M26"],
            {"font_size_px": fs, "pixel_contrast": round(contrast, 2), "overlaps_invited": overlaps, "after_space": after_space},
            "fontSize>=18px, contrast>=4.5, no overlap, Space colours invited thing",
            passed, "words over the invited thing", killed
        )

    def test_16_scenes_md_examples(self):
        with open(SCENES_MD, "r", encoding="utf-8") as f:
            md = f.read()
        blocks = re.findall(r'```json\s*(\{.*?\})\s*```', md, flags=re.DOTALL)
        parts = []
        actions = {}
        for b in blocks:
            obj = json.loads(b)
            if "part" in obj:
                parts.append(obj["part"])
            if "actions" in obj:
                actions.update(obj["actions"])
        # Construct a valid synthetic story using every worked example from SCENES.md and load it in Chromium
        syn = {
            "format": "bedtime-story/1", "id": "scenes-md-check", "title": "Scenes check",
            "road": "woods", "place": 1, "length": 15.0, "voice": None, "bed": None, "finds": None,
            "leaves": None,
            "things": [{"id": "demo", "name": "demo", "look": "all blocks"}],
            "lines": [
                {"n": 0, "at": 1.0, "until": 4.0, "words": "Demo.", "thing": "demo", "what": "colour"},
                {"n": 1, "at": 5.0, "until": 8.0, "words": "Move.", "thing": "demo", "what": "do", "do": "lean"}
            ],
            "scene": {
                "format": "scene-format/1",
                "camera": {"keyframes": [{"at": 0, "dur": 0, "pos": [0, 3, 9], "target": [0, 1, 0], "fov": 48}]},
                "things": {"demo": {"center": [0, 1, 0], "parts": parts}},
                "actions": actions
            }
        }
        syn_json = os.path.join(self.tmpdir, "syn.json")
        with open(syn_json, "w", encoding="utf-8") as f:
            json.dump(syn, f)
        syn_html = os.path.join(self.tmpdir, "syn.html")
        shutil.copyfile(HTML_PATH, syn_html)
        subprocess.run([sys.executable, ADD_STORY, "--html", syn_html, "--add", syn_json], check=True, capture_output=True)
        d = make_driver()
        try:
            d.get("file://" + syn_html)
            time.sleep(0.5)
            d.execute_script("document.querySelectorAll('.place-btn').forEach(b => { if (b.getAttribute('aria-label')==='Scenes check') b.click(); });")
            time.sleep(0.5)
            dr = d.execute_script("return window.baurbug.drawn();")
            errs = [l for l in d.get_log("browser") if l["level"] == "SEVERE"]
            passed = (len(parts) >= 8 and dr["calls"] > 0 and dr["triangles"] > 0 and len(errs) == 0)
        finally:
            d.quit()
        self.record(
            "T16", "SCENES.md worked examples", ["M35"],
            {"examples_loaded": len(parts), "calls": dr["calls"], "triangles": dr["triangles"], "errors": len(errs)},
            ">=8 building block examples loaded with 0 errors",
            passed
        )

    def test_17_ui_words_and_size(self):
        size_mb = os.path.getsize(HTML_PATH) / (1024 * 1024)
        # Count visible UI words in engine HTML
        with open(HTML_PATH, "r", encoding="utf-8") as f:
            html = f.read()
        body = html.split("<body>", 1)[1].split("<script", 1)[0]
        body_no_svg = re.sub(r'<svg.*?</svg>', '', body, flags=re.DOTALL)
        text = re.sub(r'<[^>]+>', ' ', body_no_svg)
        text = text.replace("&times;", " ")
        words = [w for w in re.findall(r"[A-Za-z'’]+", text)]
        forbidden = ["relax", "journey", "mindful", "well done", "good night, sleeper"]
        found_forb = [f for f in forbidden if f in text.lower()]
        passed = (size_mb <= 14.0 and len(words) <= 60 and len(found_forb) == 0)
        self.record(
            "T17", "Size and UI words", ["M33", "M42"],
            {"file_size_mb": round(size_mb, 2), "visible_ui_words": len(words), "forbidden_found": found_forb},
            "size<=14MB, visible_words<=60, 0 forbidden phrases",
            passed
        )

    def run_all(self):
        try:
            self.test_1_sleeper()
            self.test_2_and_3_fidgeter_and_same()
            self.test_4_sleepy_thumbs()
            self.test_5_light_and_shots()
            self.test_6_nobody_hurt()
            self.test_7_coming_back()
            self.test_8_tomorrow()
            self.test_9_carrying_on()
            self.test_10_bad_files()
            self.test_11_engine_knows_nothing()
            self.test_12_offline()
            self.test_13_twenty_times()
            self.test_14_nothing_counts_you()
            self.test_15_words_and_keys()
            self.test_16_scenes_md_examples()
            self.test_17_ui_words_and_size()
        finally:
            with open(RESULTS_PATH, "w", encoding="utf-8") as f:
                for r in self.records:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            shutil.rmtree(self.tmpdir, ignore_errors=True)
        passed = sum(1 for r in self.records if r["verdict"] == "PASS")
        print(f"\nSummary: {passed}/{len(self.records)} checks passed. Wrote {RESULTS_PATH}")
        return 0 if passed == len(self.records) else 1


if __name__ == "__main__":
    sys.exit(Runner().run_all())
