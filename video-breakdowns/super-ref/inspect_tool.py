#!/usr/bin/env python3
"""On-demand inspection helper for super-ref analysts.

Commands:
  strip <slug> <t0> <t1> <name> [--every-frame 1]  -> frame-by-frame contact sheet (width <= 1272px)
  crop  <slug> <t> <name> [--box x,y,w,h]          -> full-res still (or zoomed crop) at timestamp t
  clip  <slug> <t0> <t1> <name>                    -> compact MP4 clip WITH AUDIO (<= 15s, 720p) for direct watching
  window <slug> <t0> <t1> <step> <name>            -> medium-density contact sheet for any mid-video segment
"""
import argparse, math, os, subprocess, sys, tempfile
from pathlib import Path
import cv2
import numpy as np

BASE_IN = Path("/home/ikhsands/Unduhan/super-ref")
BASE_OUT = Path("/home/ikhsands/Proyek/super-motion-claude-ikhsan/video-breakdowns/super-ref")

VIDEOS = {
    "openai":    "YTDown.com_YouTube_Media_dsDcQmJHwQc_The-INSANE-Truth-About-OpenAI_002_720p.mp4",
    "youtube":   "YTDown.com_YouTube_Media_Qbe0I3X6R-o_The-INSANE-Truth-About-YouTube_002_720p.mp4",
    "deadstock": "YTDown.com_YouTube_Media_C5Bd6YxifCo_The-Cult-of-the-Dead-Stock_002_720p.mp4",
    "xbox":      "YTDown.com_YouTube_Media_qV-JDd4V41k_Why-Xbox-is-Dying_002_720p.mp4",
    "pvz":       "YTDown.com_YouTube_Media_ztC2pyHymU0_How-Micro-Transactions-Destroyed-Plants-vs-Zombies_001_1080p.mp4",
}

def fmt_ts(sec: float) -> str:
    m = int(sec // 60)
    s = sec - m * 60
    return f"{m:02d}:{s:05.2f}"

def pack_tiles(frames_with_labels, outp: Path, tile_w: int = 212, cols: int = 6):
    if not frames_with_labels:
        print("NO FRAMES", file=sys.stderr)
        return
    h0, w0 = frames_with_labels[0][0].shape[:2]
    th = max(2, int(round(tile_w * h0 / w0)))
    rows = math.ceil(len(frames_with_labels) / cols)
    canvas = np.zeros((rows * th, cols * tile_w, 3), dtype=np.uint8)
    for k, (fr, lab) in enumerate(frames_with_labels):
        im = cv2.resize(fr, (tile_w, th), interpolation=cv2.INTER_AREA)
        cv2.putText(im, lab, (4, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.40, (0, 0, 0), 3, cv2.LINE_AA)
        cv2.putText(im, lab, (4, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.40, (0, 255, 255), 1, cv2.LINE_AA)
        r, c = divmod(k, cols)
        canvas[r * th:(r + 1) * th, c * tile_w:(c + 1) * tile_w] = im
    cv2.imwrite(str(outp), canvas, [cv2.IMWRITE_JPEG_QUALITY, 88])
    print(str(outp))

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_st = sub.add_parser("strip")
    p_st.add_argument("slug", choices=VIDEOS.keys())
    p_st.add_argument("t0", type=float)
    p_st.add_argument("t1", type=float)
    p_st.add_argument("name")
    p_st.add_argument("--stride", type=int, default=1, help="take every Nth frame (default 1 = every frame)")

    p_cr = sub.add_parser("crop")
    p_cr.add_argument("slug", choices=VIDEOS.keys())
    p_cr.add_argument("t", type=float)
    p_cr.add_argument("name")
    p_cr.add_argument("--box", help="x,y,w,h in source pixels")

    p_cl = sub.add_parser("clip")
    p_cl.add_argument("slug", choices=VIDEOS.keys())
    p_cl.add_argument("t0", type=float)
    p_cl.add_argument("t1", type=float)
    p_cl.add_argument("name")

    p_wn = sub.add_parser("window")
    p_wn.add_argument("slug", choices=VIDEOS.keys())
    p_wn.add_argument("t0", type=float)
    p_wn.add_argument("t1", type=float)
    p_wn.add_argument("step", type=float)
    p_wn.add_argument("name")

    a = ap.parse_args()
    vpath = BASE_IN / VIDEOS[a.slug]
    outdir = BASE_OUT / a.slug / "deep"
    outdir.mkdir(parents=True, exist_ok=True)

    if a.cmd == "strip":
        dur = min(4.0, max(0.2, a.t1 - a.t0))
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([
                "ffmpeg", "-hide_banner", "-loglevel", "error",
                "-ss", f"{a.t0:.3f}", "-t", f"{dur:.3f}", "-i", str(vpath),
                "-fps_mode", "passthrough", "-q:v", "3", os.path.join(td, "f_%04d.jpg")
            ], check=True)
            files = sorted(Path(td).glob("f_*.jpg"))
            cap = cv2.VideoCapture(str(vpath))
            fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
            cap.release()
            items = []
            for i, fp in enumerate(files):
                if i % a.stride != 0:
                    continue
                im = cv2.imread(str(fp))
                t_rel = i / fps
                items.append((im, f"f{i:02d} +{t_rel:.2f}s ({fmt_ts(a.t0 + t_rel)})"))
            outp = outdir / f"strip_{a.name}_t{int(a.t0):04d}s.jpg"
            pack_tiles(items[:48], outp, tile_w=212, cols=6)

    elif a.cmd == "crop":
        outp = outdir / f"crop_{a.name}_t{a.t:07.2f}s.jpg"
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td) / "f.png"
            subprocess.run([
                "ffmpeg", "-hide_banner", "-loglevel", "error",
                "-ss", f"{a.t:.3f}", "-i", str(vpath), "-frames:v", "1", str(tmp)
            ], check=True)
            im = cv2.imread(str(tmp))
            if a.box:
                x, y, w, h = [int(v) for v in a.box.split(",")]
                im = im[y:y+h, x:x+w]
            elif im.shape[1] > 1280:
                scale = 1280.0 / im.shape[1]
                im = cv2.resize(im, (1280, int(round(im.shape[0] * scale))), interpolation=cv2.INTER_AREA)
            cv2.imwrite(str(outp), im, [cv2.IMWRITE_JPEG_QUALITY, 93])
            print(str(outp))

    elif a.cmd == "clip":
        dur = min(15.0, max(1.0, a.t1 - a.t0))
        outp = outdir / f"clip_{a.name}_t{int(a.t0):04d}s.mp4"
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{a.t0:.2f}", "-t", f"{dur:.2f}", "-i", str(vpath),
            "-vf", "scale='min(960,iw)':-2",
            "-c:v", "libx264", "-preset", "fast", "-crf", "24",
            "-c:a", "aac", "-b:a", "96k", str(outp)
        ], check=True)
        print(str(outp))

    elif a.cmd == "window":
        dur = min(180.0, max(1.0, a.t1 - a.t0))
        with tempfile.TemporaryDirectory() as td:
            subprocess.run([
                "ffmpeg", "-hide_banner", "-loglevel", "error",
                "-ss", f"{a.t0:.2f}", "-t", f"{dur:.2f}", "-i", str(vpath),
                "-vf", f"fps=1/{a.step},scale=212:-2:flags=area", "-q:v", "4",
                os.path.join(td, "f_%04d.jpg")
            ], check=True)
            files = sorted(Path(td).glob("f_*.jpg"))
            items = []
            for i, fp in enumerate(files):
                im = cv2.imread(str(fp))
                items.append((im, fmt_ts(a.t0 + i * a.step)))
            outp = outdir / f"win_{a.name}_t{int(a.t0):04d}s.jpg"
            pack_tiles(items[:42], outp, tile_w=212, cols=6)

if __name__ == "__main__":
    main()
