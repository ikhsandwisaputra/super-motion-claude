"""super-motion Studio: live preview + timeline + revision notes for a code-generated film, before any full render.

Single chapter:
  .venv/bin/python -I tools/studio/studio.py aset/video-ikhsan-channel/video-17   ->  http://127.0.0.1:8765

Multi-chapter film hub (auto-detected when <project>/film.json exists — ALL chapters on 1 port!):
  .venv/bin/python -I tools/studio/studio.py IKHSAN-YOUTUBE/dibalik-ruang-kerja-nasa --port 8870  ->  http://127.0.0.1:8870

Local only (binds 127.0.0.1). Serves the studio UI at /, the project at /p/..., and a small API:
  GET  /api/meta            chapters, subtitle lines, beats, SFX cues, frame cache info
  GET  /api/notes           POST /api/notes {op: add|edit|status|send|archive}  (tools/studio/notes.py, build/studio_notes.json)
  POST /api/patch {t0,t1,draft,note}  render that slice only (tools/studio/patch.py) ; GET /api/patches
  GET  /api/film            (hub mode) film info, chapter list, durations, note counts, contact sheets
  GET  /api/all-notes       (hub mode) aggregated notes across all chapters
"""
import argparse, http.server, json, mimetypes, os, re, subprocess, sys, time, urllib.parse, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import project_cfg, frame_count, VENV_PY
import notes as NOTES

UI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ui")
C = None          # single-chapter cfg (None in hub mode)
FILM = None       # hub mode dict: {root, meta, order, chapters: {dir: cfg}}
JOBS = {}         # {key: {pid: {...}}}


def jload(p, default):
    try: return json.load(open(p, encoding="utf-8"))
    except Exception: return default


def wav_dur(path):
    try:
        with wave.open(path) as w:
            return round(w.getnframes() / max(1, w.getframerate()), 2)
    except Exception:
        return None


def meta(cfg, prefix=""):
    r = cfg["root"]; b = lambda x: os.path.join(r, "build", x)
    cues = jload(b("cues.json"), {})
    dur = cues.get("dur") or wav_dur(cfg["audio_abs"])
    return {"name": os.path.basename(r), "fps": cfg["fps"], "width": cfg["width"], "height": cfg["height"], "dur": dur,
            "chapters": jload(b("chapters.json"), []), "lines": jload(b("lines_film.json"), []),
            "beats": cues.get("beats", []), "sfx": jload(b("sfx_placed.json"), None) or cues.get("sfx", []), "trans": cues.get("trans", []), "keys": cues.get("keys", []),
            "audio": f"{prefix}/p/{cfg['audio']}" if os.path.exists(cfg["audio_abs"]) else None,
            "frames": f"{prefix}/p/{cfg['frames']}", "frames_n": frame_count(cfg["frames_abs"]),
            "stems": [{"name": n, "url": f"{prefix}/p/build/stems/{n}.m4a?v={int(os.path.getmtime(os.path.join(r, 'build/stems', n + '.m4a')))}"}
                      for n in ("vo", "music", "sfx") if os.path.exists(os.path.join(r, "build/stems", n + ".m4a"))]}


def version(cfg):
    """newest mtime of the film's source + cue/caption data: the studio reloads the live preview when it changes"""
    r = cfg["root"]; newest = 0.0
    for d in ("src",):
        for dp, dn, fn in os.walk(os.path.join(r, d)):
            for f in fn: newest = max(newest, os.path.getmtime(os.path.join(dp, f)))
    for f in ("cues.json", "lines_film.json", "chapters.json", "words_film.json", "sfx_placed.json"):
        p = os.path.join(r, "build", f)
        if os.path.exists(p): newest = max(newest, os.path.getmtime(p))
    if os.path.exists(cfg["audio_abs"]): newest = max(newest, os.path.getmtime(cfg["audio_abs"]))
    sd = os.path.join(r, "build/stems")
    if os.path.isdir(sd):
        for f in os.listdir(sd): newest = max(newest, os.path.getmtime(os.path.join(sd, f)))
    return {"v": newest}


def patches(cfg, prefix=""):
    d = os.path.join(cfg["root"], "build/patch"); out = []
    if os.path.isdir(d):
        for pid in sorted(os.listdir(d), reverse=True):
            m = jload(os.path.join(d, pid, "patch.json"), None)
            if m:
                m["clip"] = f"{prefix}/p/build/patch/{pid}/clip.mp4" if os.path.exists(os.path.join(d, pid, "clip.mp4")) else None
                m["compare_url"] = f"{prefix}/p/build/patch/{pid}/compare.mp4" if os.path.exists(os.path.join(d, pid, "compare.mp4")) else None
                out.append(m)
    return out


def run_patch(cfg, key, body):
    t0, t1 = float(body["t0"]), float(body["t1"])
    if not (0 <= t0 < t1) or t1 - t0 > 120: raise ValueError("range must be 0 <= t0 < t1, max 120 s")
    cmd = [VENV_PY, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "patch.py"), cfg["root"], "--t0", str(t0), "--t1", str(t1),
           "--note", str(body.get("note", ""))[:300]]
    if body.get("draft"): cmd.append("--draft")
    log = os.path.join(cfg["root"], "build", f"studio_patch_{int(time.time())}.log")
    p = subprocess.Popen(cmd, stdout=open(log, "w"), stderr=subprocess.STDOUT, cwd=cfg["root"])
    JOBS.setdefault(key, {})[p.pid] = {"t0": t0, "t1": t1, "log": log, "proc": p}
    return {"pid": p.pid}


def film_info():
    root = FILM["root"]; fm = FILM["meta"]
    items = []; total_dur = 0.0
    for idx, ch in enumerate(fm.get("chapters", []), 1):
        d = ch["dir"]; cfg = FILM["chapters"][d]
        cues = jload(os.path.join(cfg["root"], "build/cues.json"), {})
        dur = cues.get("dur") or ch.get("dur") or wav_dur(cfg["audio_abs"]) or 0.0
        total_dur += dur
        nl = NOTES.load(cfg["root"])
        open_n = sum(1 for x in nl if x.get("status") not in ("selesai", "arsip"))
        # Optional contact sheet & deadscan summary
        sheet = None
        for cand in (f"build/cek/{d}_1.jpg", f"build/cek/{d}.jpg"):
            if os.path.isfile(os.path.join(root, cand)):
                sheet = f"/film-assets/{cand}"; break
        ds = jload(os.path.join(root, f"build/deadscan_{d}.json"), None)
        dead_pct = None
        if ds and ds.get("dur"):
            dead_pct = round(100.0 * sum(b - a for a, b in ds.get("dead", [])) / max(1.0, ds["dur"]), 1)
        items.append({"idx": idx, "dir": d, "label": ch.get("label") or d, "vo": ch.get("vo"),
                      "dur": round(dur, 2), "notes_open": open_n, "notes_total": len(nl),
                      "sheet": sheet, "dead_pct": dead_pct})
    thumb = None
    for cand in ("assets/ahpo/D05_thumbnail_nasa.jpg", "assets/ahpo/D05_thumbnail_nasa.png"):
        if os.path.isfile(os.path.join(root, cand)):
            thumb = f"/film-assets/{cand}"; break
    return {"slug": fm.get("slug") or os.path.basename(root), "total_dur": round(total_dur, 2),
            "thumb": thumb, "chapters": items}


def all_notes():
    out = []
    for d in FILM["order"]:
        cfg = FILM["chapters"][d]
        for n in NOTES.load(cfg["root"]):
            item = dict(n); item["bab"] = d
            if item.get("shot"): item["shot_url"] = f"/ch/{d}/p/{item['shot']}"
            out.append(item)
    return out


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(b)

    def _file(self, path):
        if not os.path.isfile(path): return self.send_error(404)
        size = os.path.getsize(path); ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
        if path.endswith(".js"): ctype = "text/javascript"
        rng = self.headers.get("Range"); a, b = 0, size - 1
        m = re.match(r"bytes=(\d*)-(\d*)", rng or "")
        if m and (m.group(1) or m.group(2)):
            if m.group(1): a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else size - 1
            else: a = size - int(m.group(2))
            b = min(b, size - 1)
            self.send_response(206); self.send_header("Content-Range", f"bytes {a}-{b}/{size}")
        else:
            self.send_response(200)
        self.send_header("Content-Type", ctype); self.send_header("Accept-Ranges", "bytes"); self.send_header("Content-Length", str(b - a + 1))
        self.send_header("Cache-Control", "no-cache"); self.end_headers()
        with open(path, "rb") as fh:
            fh.seek(a); left = b - a + 1
            try:
                while left > 0:
                    chunk = fh.read(min(1 << 20, left))
                    if not chunk: break
                    self.wfile.write(chunk); left -= len(chunk)
            except (BrokenPipeError, ConnectionResetError): pass

    def _safe(self, base, rel):
        p = os.path.normpath(os.path.join(base, rel))   # normpath, not realpath: node_modules may be a symlink
        return p if p == base or p.startswith(base + os.sep) else None

    def _resolve_ch(self, path):
        """Return (cfg, key, prefix, subpath) for either single-chapter or /ch/<dir>/... hub mode."""
        if FILM is None:
            return C, "_single", "", path
        m = re.match(r"^/ch/([^/]+)(/.*)?$", path)
        if not m: return None, None, None, None
        d, sub = m.group(1), m.group(2) or ""
        cfg = FILM["chapters"].get(d)
        if not cfg: return None, None, None, None
        return cfg, d, f"/ch/{d}", sub

    def do_GET(self):
        u = urllib.parse.urlparse(self.path); path = urllib.parse.unquote(u.path)
        if FILM is not None:
            if path in ("", "/"): return self._file(os.path.join(UI, "film.html"))
            if path == "/api/film": return self._json(film_info())
            if path == "/api/all-notes": return self._json(all_notes())
            if path.startswith("/film-assets/"):
                p = self._safe(FILM["root"], path[len("/film-assets/"):]); return self._file(p) if p else self.send_error(403)
            # Redirect /ch/<dir> -> /ch/<dir>/ so relative UI assets resolve cleanly
            m0 = re.match(r"^/ch/([^/]+)$", path)
            if m0 and m0.group(1) in FILM["chapters"]:
                self.send_response(302); self.send_header("Location", path + "/" + (f"?{u.query}" if u.query else "")); self.end_headers(); return
        cfg, key, prefix, sub = self._resolve_ch(path)
        if cfg is None:
            p = self._safe(UI, path.lstrip("/"))
            return self._file(p) if p and os.path.isfile(p) else self.send_error(404)
        if sub == "/api/meta": return self._json(meta(cfg, prefix))
        if sub == "/api/version": return self._json(version(cfg))
        if sub == "/api/notes": return self._json(NOTES.load(cfg["root"]))
        if sub == "/api/patches":
            jmap = JOBS.setdefault(key, {})
            for pid, j in list(jmap.items()):
                if j["proc"].poll() is not None: jmap.pop(pid)
            return self._json({"patches": patches(cfg, prefix), "running": [{"pid": k, "t0": v["t0"], "t1": v["t1"]} for k, v in jmap.items()]})
        if sub.startswith("/p/"):
            p = self._safe(cfg["root"], sub[3:]); return self._file(p) if p else self.send_error(403)
        p = self._safe(UI, (sub.lstrip("/") or "index.html"))
        return self._file(p) if p else self.send_error(403)

    def do_POST(self):
        if self.headers.get("Origin") not in (None, f"http://127.0.0.1:{self.server.server_port}", f"http://localhost:{self.server.server_port}"):
            return self._json({"error": "origin"}, 403)
        n = int(self.headers.get("Content-Length") or 0)
        if n > 9_000_000: return self._json({"error": "too big"}, 413)
        try: body = json.loads(self.rfile.read(n) or b"null")
        except Exception: return self._json({"error": "bad json"}, 400)
        path = urllib.parse.unquote(urllib.parse.urlparse(self.path).path)
        cfg, key, prefix, sub = self._resolve_ch(path)
        if cfg is None: return self._json({"error": "unknown"}, 404)
        if sub == "/api/notes":
            if not isinstance(body, dict) or body.get("op") not in ("add", "edit", "status", "send", "archive"): return self._json({"error": "op"}, 400)
            if body.get("op") == "status" and body.get("status") not in ("baru", "selesai"): return self._json({"error": "status"}, 400)   # Claude-side states come from notes.py
            try: return self._json(NOTES.apply_op(cfg["root"], body))
            except (KeyError, ValueError, TypeError) as e: return self._json({"error": str(e)}, 400)
        if sub == "/api/patch":
            try: return self._json(run_patch(cfg, key, body))
            except (KeyError, ValueError, TypeError) as e: return self._json({"error": str(e)}, 400)
        return self._json({"error": "unknown"}, 404)


def fmt(t):
    t = float(t); return f"{int(t // 60):02d}:{t % 60:05.2f}"


def main():
    global C, FILM
    ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("--port", type=int, default=8765)
    a = ap.parse_args()
    proj = os.path.abspath(a.project)
    fjson = os.path.join(proj, "film.json")
    if os.path.isfile(fjson):
        fm = json.load(open(fjson, encoding="utf-8"))
        order = []; chs = {}
        for ch in fm.get("chapters", []):
            d = ch["dir"]; order.append(d); chs[d] = project_cfg(os.path.join(proj, d))
        FILM = {"root": proj, "meta": fm, "order": order, "chapters": chs}
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", a.port), H)
        print(f"Film Studio [{fm.get('slug', os.path.basename(proj))}] ({len(order)} bab): http://127.0.0.1:{a.port}", flush=True)
        srv.serve_forever()
    else:
        C = project_cfg(proj)
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", a.port), H)
        print(f"Studio {os.path.basename(C['root'])}: http://127.0.0.1:{a.port}   (frames: {C['frames']}, audio: {C['audio']})", flush=True)
        srv.serve_forever()


if __name__ == "__main__":
    main()
