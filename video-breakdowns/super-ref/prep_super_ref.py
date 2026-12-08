#!/usr/bin/env python3
"""Batch pre-extraction for all 5 super-ref videos (O(1) RAM, fast ffmpeg + cv2 + motion-eye).

Produces per video under /home/ikhsands/Proyek/super-motion-claude-ikhsan/video-breakdowns/super-ref/<slug>/:
  - meta.json
  - intro_sheet_01..05.jpg  (0:00..3:00 at 1 fps, 36 tiles/sheet, width <= 1272px)
  - macro_sheet_01..NN.jpg  (full runtime sampled to ~200-325 frames, 36 tiles/sheet, width <= 1272px)
  - cuts.json               (full-video ffmpeg scene cuts + exact OpenCV cuts for 0..180s & mid 180s)
  - audio_dna.json          (LUFS, LRA, silence %, band ratios, sub-booms, hi-transients, per-minute energy)
  - audio_spec_000_060.jpg & audio_spec_060_120.jpg (spectrogram + RMS curve for 0..120s)
  - eye_intro/              (motion-eye dna on 0:00..2:00 slice)
"""
import json, math, os, re, subprocess, sys, tempfile, time, wave
from pathlib import Path
import cv2
import numpy as np

BASE_IN = Path("/home/ikhsands/Unduhan/super-ref")
BASE_OUT = Path("/home/ikhsands/Proyek/super-motion-claude-ikhsan/video-breakdowns/super-ref")
EYE_PY = Path("/home/ikhsands/Proyek/super-motion-claude-ikhsan/.agent/skills/motion-eye/scripts/eye.py")
VENV_PY = "/home/ikhsands/Proyek/super-motion-claude-ikhsan/.venv/bin/python"

VIDEOS = {
    "openai":    ("YTDown.com_YouTube_Media_dsDcQmJHwQc_The-INSANE-Truth-About-OpenAI_002_720p.mp4", 8.0),
    "youtube":   ("YTDown.com_YouTube_Media_Qbe0I3X6R-o_The-INSANE-Truth-About-YouTube_002_720p.mp4", 8.0),
    "deadstock": ("YTDown.com_YouTube_Media_C5Bd6YxifCo_The-Cult-of-the-Dead-Stock_002_720p.mp4", 12.0),
    "xbox":      ("YTDown.com_YouTube_Media_qV-JDd4V41k_Why-Xbox-is-Dying_002_720p.mp4", 5.0),
    "pvz":       ("YTDown.com_YouTube_Media_ztC2pyHymU0_How-Micro-Transactions-Destroyed-Plants-vs-Zombies_001_1080p.mp4", 3.0),
}

def fmt_ts(sec: float) -> str:
    m, s = divmod(int(round(sec)), 60)
    return f"{m:02d}:{s:02d}"

def probe_video(path: Path) -> dict:
    cmd = ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)]
    data = json.loads(subprocess.check_output(cmd, text=True))
    v = next(s for s in data["streams"] if s["codec_type"] == "video")
    a = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    num, den = (int(x) for x in v["r_frame_rate"].split("/"))
    return {
        "file": str(path),
        "duration_s": round(float(data["format"]["duration"]), 2),
        "size_mb": round(int(data["format"]["size"]) / 1e6, 2),
        "width": int(v["width"]),
        "height": int(v["height"]),
        "fps": round(num / den, 3),
        "audio_sr": int(a["sample_rate"]) if a else 0,
        "audio_ch": int(a["channels"]) if a else 0,
    }

from concurrent.futures import ThreadPoolExecutor

def extract_sheets_fast_seek(video: Path, outdir: Path, prefix: str, step_s: float, start_s: float, dur_s: float, tile_w: int = 212, cols: int = 6, rows: int = 6):
    """Ultra-fast macro sheet extraction via parallel ffmpeg -ss keyframe seeks (~6s for 65-min video!)."""
    times = []
    t = start_s
    end_t = start_s + dur_s
    while t < end_t - 0.5:
        times.append(t)
        t += step_s
    if not times:
        return []
    with tempfile.TemporaryDirectory() as td:
        def grab_one(args):
            idx, ts = args
            outf = os.path.join(td, f"f_{idx:05d}.jpg")
            subprocess.run([
                "ffmpeg", "-hide_banner", "-loglevel", "error",
                "-ss", f"{ts:.2f}", "-i", str(video),
                "-frames:v", "1", "-vf", f"scale={tile_w}:-2:flags=fast_bilinear",
                "-q:v", "5", outf
            ], check=False)
            return idx, ts, outf

        with ThreadPoolExecutor(max_workers=4) as ex:
            results = list(ex.map(grab_one, enumerate(times)))

        valid = [(idx, ts, fp) for idx, ts, fp in results if os.path.exists(fp)]
        if not valid:
            return []
        sample_im = cv2.imread(valid[0][2])
        th, tw = sample_im.shape[:2]
        per_sheet = cols * rows
        made = []
        for si in range(0, len(valid), per_sheet):
            chunk = valid[si:si + per_sheet]
            r_cnt = math.ceil(len(chunk) / cols)
            canvas = np.zeros((r_cnt * th, cols * tw, 3), dtype=np.uint8)
            for k, (idx, ts, fp) in enumerate(chunk):
                im = cv2.imread(fp)
                if im is None:
                    continue
                if im.shape[:2] != (th, tw):
                    im = cv2.resize(im, (tw, th))
                lab = fmt_ts(ts)
                cv2.putText(im, lab, (5, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (0, 0, 0), 3, cv2.LINE_AA)
                cv2.putText(im, lab, (5, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (0, 255, 255), 1, cv2.LINE_AA)
                r, c = divmod(k, cols)
                canvas[r * th:(r + 1) * th, c * tw:(c + 1) * tw] = im
            sheet_idx = si // per_sheet + 1
            t_a = fmt_ts(chunk[0][1]).replace(":", "m") + "s"
            t_b = fmt_ts(chunk[-1][1]).replace(":", "m") + "s"
            outp = outdir / f"{prefix}_{sheet_idx:02d}_{t_a}-{t_b}.jpg"
            cv2.imwrite(str(outp), canvas, [cv2.IMWRITE_JPEG_QUALITY, 86])
            made.append(outp.name)
        return made

def extract_sheets_ffmpeg(video: Path, outdir: Path, prefix: str, step_s: float, start_s: float, dur_s: float, tile_w: int = 212, cols: int = 6, rows: int = 6):
    """Extract frames via ffmpeg fps filter (fast for short 180s windows), stamp timestamps, pack into sheets <= 1272px wide."""
    with tempfile.TemporaryDirectory() as td:
        fps_expr = f"1/{step_s}"
        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-ss", f"{start_s:.2f}", "-t", f"{dur_s:.2f}",
            "-i", str(video),
            "-vf", f"fps={fps_expr},scale={tile_w}:-2:flags=area",
            "-q:v", "4",
            os.path.join(td, "f_%05d.jpg"),
        ]
        subprocess.run(cmd, check=True)
        files = sorted(Path(td).glob("f_*.jpg"))
        if not files:
            return []
        per_sheet = cols * rows
        made = []
        sample_im = cv2.imread(str(files[0]))
        th, tw = sample_im.shape[:2]
        for si in range(0, len(files), per_sheet):
            chunk = files[si:si + per_sheet]
            r_cnt = math.ceil(len(chunk) / cols)
            canvas = np.zeros((r_cnt * th, cols * tw, 3), dtype=np.uint8)
            for k, fp in enumerate(chunk):
                im = cv2.imread(str(fp))
                if im is None:
                    continue
                if im.shape[:2] != (th, tw):
                    im = cv2.resize(im, (tw, th))
                idx = si + k
                t_abs = start_s + idx * step_s
                lab = fmt_ts(t_abs)
                cv2.putText(im, lab, (5, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (0, 0, 0), 3, cv2.LINE_AA)
                cv2.putText(im, lab, (5, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.48, (0, 255, 255), 1, cv2.LINE_AA)
                r, c = divmod(k, cols)
                canvas[r * th:(r + 1) * th, c * tw:(c + 1) * tw] = im
            sheet_idx = si // per_sheet + 1
            t_a = fmt_ts(start_s + si * step_s).replace(":", "m") + "s"
            t_b = fmt_ts(start_s + (si + len(chunk) - 1) * step_s).replace(":", "m") + "s"
            outp = outdir / f"{prefix}_{sheet_idx:02d}_{t_a}-{t_b}.jpg"
            cv2.imwrite(str(outp), canvas, [cv2.IMWRITE_JPEG_QUALITY, 86])
            made.append(outp.name)
        return made

def detect_cuts_cv2_window(video: Path, start_s: float, dur_s: float, thr: float = 0.42) -> dict:
    """Fast cut detection on a window using ffmpeg 8fps raw BGR pipe (~3s per 120s window)."""
    fps_s = 8.0
    w, h = 160, 90
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-ss", f"{start_s:.2f}", "-t", f"{dur_s:.2f}",
        "-i", str(video),
        "-vf", f"fps={fps_s},scale={w}:{h}:flags=fast_bilinear",
        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"
    ]
    raw = subprocess.check_output(cmd)
    fsize = w * h * 3
    n_fr = len(raw) // fsize
    prev_h, prev_g = None, None
    cuts = [start_s]
    for fi in range(n_fr):
        fr = np.frombuffer(raw, dtype=np.uint8, count=fsize, offset=fi * fsize).reshape(h, w, 3)
        hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
        hist = cv2.calcHist([hsv], [0, 1], None, [32, 16], [0, 180, 0, 256])
        cv2.normalize(hist, hist)
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32)
        t_now = start_s + fi / fps_s
        if prev_h is not None:
            d = cv2.compareHist(prev_h, hist, cv2.HISTCMP_BHATTACHARYYA)
            diff = float(np.mean(np.abs(g - prev_g)) / 255.0)
            if (d * 0.7 + diff * 1.6) > thr and (t_now - cuts[-1]) > 0.15:
                cuts.append(round(t_now, 2))
        prev_h, prev_g = hist, g
    end_t = start_s + n_fr / fps_s
    cuts.append(round(end_t, 2))
    L = np.diff(cuts)
    return {
        "window_s": [round(start_s, 1), round(end_t, 1)],
        "cut_count": max(0, len(cuts) - 2),
        "cuts_per_min": round((max(0, len(cuts) - 2)) / max(1e-6, (end_t - start_s) / 60.0), 1),
        "shot_median_s": round(float(np.median(L)), 2) if len(L) else 0,
        "shot_mean_s": round(float(np.mean(L)), 2) if len(L) else 0,
        "shot_min_s": round(float(np.min(L)), 2) if len(L) else 0,
        "shot_max_s": round(float(np.max(L)), 2) if len(L) else 0,
        "under_0_5s": int(np.sum(L < 0.5)),
        "over_5s": int(np.sum(L > 5.0)),
        "cut_times": cuts[1:-1],
    }

def detect_cuts_ffmpeg_full(video: Path, dur_s: float) -> dict:
    """Fast downscaled ffmpeg scene detection across entire video at 4 fps (handles 65-min video in ~15s)."""
    cmd = [
        "ffmpeg", "-hide_banner", "-i", str(video),
        "-vf", "fps=4,scale=160:90,select='gt(scene,0.28)',showinfo",
        "-an", "-f", "null", "-"
    ]
    p = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    times = [round(float(m.group(1)), 2) for m in re.finditer(r"pts_time:([0-9.]+)", p.stderr)]
    # dedup closer than 0.15s
    clean = []
    for t in times:
        if not clean or t - clean[-1] > 0.15:
            clean.append(t)
    # Cuts per minute histogram
    mins = int(math.ceil(dur_s / 60.0))
    per_min = [0] * mins
    for t in clean:
        mi = min(mins - 1, int(t // 60))
        per_min[mi] += 1
    shots = np.diff([0.0] + clean + [dur_s])
    return {
        "total_scene_cuts": len(clean),
        "avg_cuts_per_min": round(len(clean) / max(1e-6, dur_s / 60.0), 1),
        "shot_median_s": round(float(np.median(shots)), 2) if len(shots) else 0,
        "shot_mean_s": round(float(np.mean(shots)), 2) if len(shots) else 0,
        "cuts_per_minute_bins": per_min,
        "first_100_cuts": clean[:100],
    }

def analyze_audio(video: Path, outdir: Path, dur_s: float) -> dict:
    """Measure LUFS/LRA, full-video 1s band energy, and 0..120s spectrogram + onsets."""
    # 1. EBU R128 loudness via ffmpeg
    lcmd = ["ffmpeg", "-hide_banner", "-i", str(video), "-vn", "-af", "ebur128=framelog=quiet", "-f", "null", "-"]
    lp = subprocess.run(lcmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    lufs_m = re.search(r"I:\s*([-0-9.]+)\s*LUFS", lp.stderr)
    lra_m = re.search(r"LRA:\s*([-0-9.]+)\s*LU", lp.stderr)
    lufs = float(lufs_m.group(1)) if lufs_m else None
    lra = float(lra_m.group(1)) if lra_m else None

    # 2. Extract 16kHz mono wav to tempdir for low-RAM numpy analysis
    with tempfile.TemporaryDirectory() as td:
        wavp = Path(td) / "a.wav"
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", "-sample_fmt", "s16", str(wavp)
        ], check=True)
        with wave.open(str(wavp)) as w:
            sr = w.getframerate()
            raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

    # Chunked 0.1s RMS for full video silence & bed stats
    hop_100 = int(sr * 0.1)
    n_blocks = len(raw) // hop_100
    blk = raw[:n_blocks * hop_100].reshape(n_blocks, hop_100)
    rms_100 = 20.0 * np.log10(np.sqrt(np.mean(blk ** 2, axis=1)) + 1e-9)
    silent_pct = round(float(np.mean(rms_100 < -48.0) * 100.0), 2)
    bed_floor_pct = round(float(np.mean((rms_100 >= -48.0) & (rms_100 < -30.0)) * 100.0), 2)

    # Find notable silence drops (runs >= 0.25s below -42 dB in first 180s)
    sil_runs = []
    in_s, s0 = False, 0
    limit_b = min(n_blocks, 1800)
    for i in range(limit_b):
        if rms_100[i] < -42.0 and not in_s:
            in_s, s0 = True, i
        elif rms_100[i] >= -42.0 and in_s:
            if (i - s0) >= 3:
                sil_runs.append([round(s0 * 0.1, 2), round(i * 0.1, 2)])
            in_s = False

    # Detailed STFT on first 180s (0..180s) for sub-booms, hi-transients, and spectrogram 0..120s
    seg = raw[:min(len(raw), sr * 180)]
    n_fft, hop = 1024, 256
    win = np.hanning(n_fft).astype(np.float32)
    frames = np.lib.stride_tricks.sliding_window_view(seg, n_fft)[::hop] * win
    S = np.abs(np.fft.rfft(frames, axis=1))
    freqs = np.fft.rfftfreq(n_fft, 1.0 / sr)
    t_ax = np.arange(S.shape[0]) * hop / sr
    db = 20.0 * np.log10(S + 1e-9)
    rms_f = 20.0 * np.log10(np.sqrt(np.mean(frames ** 2, axis=1)) + 1e-9)

    def band_db(lo, hi):
        m = (freqs >= lo) & (freqs < hi)
        return 10.0 * np.log10(np.sum(S[:, m] ** 2, axis=1) + 1e-12)

    sub_b = band_db(20, 80)
    low_b = band_db(80, 300)
    mid_b = band_db(300, 3000)
    hi_b = band_db(4000, 7900)

    flux_sub = np.maximum(0, np.diff(S[:, (freqs >= 20) & (freqs < 120)], axis=0)).sum(1)
    flux_hi = np.maximum(0, np.diff(S[:, freqs >= 4000], axis=0)).sum(1)

    def find_peaks(sig, k=3.5, mind=15):
        med = np.median(sig)
        mad = np.median(np.abs(sig - med)) + 1e-9
        thr = med + k * 1.4826 * mad * 3.5
        out = []
        for i in range(1, len(sig) - 1):
            if sig[i] > thr and sig[i] >= sig[i - 1] and sig[i] >= sig[i + 1]:
                if not out or i - out[-1] >= mind:
                    out.append(i)
        return [round(float(t_ax[i + 1]), 2) for i in out]

    sub_on = find_peaks(flux_sub, k=3.0, mind=20)
    hi_on = find_peaks(flux_hi, k=3.0, mind=15)

    # Render two crisp 60s spectrogram strips (0..60s and 60..120s), width 1200px
    H = 220
    logf = np.geomspace(35, 7800, H)
    idx = np.searchsorted(freqs, logf).clip(0, len(freqs) - 1)
    img_all = np.clip((db[:, idx].T[::-1] + 45.0) / 75.0, 0, 1)
    for c0 in (0, 60):
        m = (t_ax >= c0) & (t_ax < c0 + 60)
        if not np.any(m):
            continue
        strip = (img_all[:, m] * 255).astype(np.uint8)
        strip = cv2.applyColorMap(strip, cv2.COLORMAP_INFERNO)
        strip = cv2.resize(strip, (1200, H), interpolation=cv2.INTER_AREA)
        rr = rms_f[m]
        ys = (H - 1 - np.clip((rr + 65.0) / 65.0, 0, 1) * (H - 1)).astype(int)
        xs = np.linspace(0, 1199, len(rr)).astype(int)
        for i in range(1, len(xs)):
            cv2.line(strip, (xs[i - 1], ys[i - 1]), (xs[i], ys[i]), (255, 255, 255), 1)
        for sec in range(0, 61, 5):
            x0 = int(sec * (1199 / 60.0))
            cv2.line(strip, (x0, 0), (x0, 16), (0, 255, 0), 1)
            cv2.putText(strip, f"{c0 + sec}s", (min(x0 + 2, 1165), 14), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 255, 0), 1)
        cv2.imwrite(str(outdir / f"audio_spec_{c0:03d}_{c0+60:03d}.jpg"), strip, [cv2.IMWRITE_JPEG_QUALITY, 88])

    return {
        "integrated_lufs": lufs,
        "loudness_range_lu": lra,
        "rms_median_db": round(float(np.median(rms_100)), 1),
        "rms_p95_db": round(float(np.percentile(rms_100, 95)), 1),
        "silent_lt_minus48db_pct": silent_pct,
        "bed_floor_minus48_to_minus30db_pct": bed_floor_pct,
        "intro_180s_bands_median_db": {
            "sub_20_80hz": round(float(np.median(sub_b)), 1),
            "low_80_300hz": round(float(np.median(low_b)), 1),
            "mid_300_3000hz": round(float(np.median(mid_b)), 1),
            "high_4000_7900hz": round(float(np.median(hi_b)), 1),
        },
        "intro_180s_silence_drops_s": sil_runs[:40],
        "intro_180s_sub_booms_count": len(sub_on),
        "intro_180s_sub_booms_s": sub_on[:40],
        "intro_180s_hi_transients_count": len(hi_on),
        "intro_180s_hi_transients_s": hi_on[:50],
    }

def run_eye_slice(video: Path, outdir: Path, name: str, start_s: float, seconds: float = 90.0):
    """Run eye.py dna directly on a time window using --start and --seconds."""
    eye_dir = outdir / name
    eye_dir.mkdir(exist_ok=True)
    if (eye_dir / "dna.json").exists():
        return
    res = subprocess.run(
        [VENV_PY, "-I", str(EYE_PY), "dna", str(video), "--fps", "5", "--start", str(int(start_s)), "--seconds", str(int(seconds)), "--out", str(eye_dir)],
        capture_output=True, text=True
    )
    (eye_dir / "eye_stdout.txt").write_text(res.stdout + "\n" + res.stderr)

def process_one(slug: str, fname: str, macro_step: float):
    t0 = time.time()
    vpath = BASE_IN / fname
    outdir = BASE_OUT / slug
    outdir.mkdir(parents=True, exist_ok=True)
    print(f"=== [{slug}] {fname} ===", flush=True)

    meta = probe_video(vpath)
    (outdir / "meta.json").write_text(json.dumps(meta, indent=2))
    dur = meta["duration_s"]
    print(f"  dur={dur}s {meta['width']}x{meta['height']}@{meta['fps']}fps", flush=True)

    if list(outdir.glob("intro_sheet_*.jpg")):
        print("  intro sheets: cached", flush=True)
    else:
        intro_sheets = extract_sheets_ffmpeg(vpath, outdir, "intro_sheet", 1.0, 0.0, min(180.0, dur))
        print(f"  intro sheets: {len(intro_sheets)}", flush=True)

    if list(outdir.glob("macro_sheet_*.jpg")):
        print("  macro sheets: cached", flush=True)
    else:
        macro_sheets = extract_sheets_fast_seek(vpath, outdir, "macro_sheet", macro_step, 0.0, dur)
        print(f"  macro sheets: {len(macro_sheets)} (step={macro_step}s)", flush=True)

    mid_start = max(180.0, dur * 0.42)
    late_start = max(mid_start + 120.0, dur * 0.78)
    if late_start > dur - 60:
        late_start = max(0.0, dur - 120.0)
    if not (outdir / "cuts.json").exists():
        cuts_intro = detect_cuts_cv2_window(vpath, 0.0, min(180.0, dur))
        cuts_mid = detect_cuts_cv2_window(vpath, mid_start, min(120.0, max(10.0, dur - mid_start)))
        cuts_late = detect_cuts_cv2_window(vpath, late_start, min(120.0, max(10.0, dur - late_start)))
        cuts_all = {"intro_cv2": cuts_intro, "mid_cv2": cuts_mid, "late_cv2": cuts_late}
        (outdir / "cuts.json").write_text(json.dumps(cuts_all, indent=2))
        print(f"  cuts: intro={cuts_intro['cuts_per_min']}/m (med {cuts_intro['shot_median_s']}s), mid={cuts_mid['cuts_per_min']}/m (med {cuts_mid['shot_median_s']}s), late={cuts_late['cuts_per_min']}/m", flush=True)
    else:
        print("  cuts: cached", flush=True)

    if not (outdir / "audio_dna.json").exists():
        audio = analyze_audio(vpath, outdir, dur)
        (outdir / "audio_dna.json").write_text(json.dumps(audio, indent=2))
        print(f"  audio: LUFS={audio['integrated_lufs']} LRA={audio['loudness_range_lu']} silent={audio['silent_lt_minus48db_pct']}% sub_booms(3m)={audio['intro_180s_sub_booms_count']}", flush=True)
    else:
        print("  audio: cached", flush=True)

    run_eye_slice(vpath, outdir, "eye_intro", 0, 60)
    print(f"  [{slug}] ALL DONE in {time.time() - t0:.1f}s", flush=True)

if __name__ == "__main__":
    targets = sys.argv[1:] if len(sys.argv) > 1 else list(VIDEOS.keys())
    for slug in targets:
        fname, step = VIDEOS[slug]
        process_one(slug, fname, step)
    print("ALL PRE-EXTRACTION DONE.", flush=True)
