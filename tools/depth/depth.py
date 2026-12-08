#!/usr/bin/env python3
"""depth.py - local monocular depth maps (Depth Anything V2 Small, ONNX, CPU).

Run from the workspace root:
  .venv/bin/python -I tools/depth/depth.py FOTO [FOTO ...] --out DIR [--long 770] [--sheet PATH]
      [--model tools/depth/models/depth-anything-v2-small/model.onnx]

Per photo <stem> in --out:
  <stem>.depth16.png  16-bit grey, the source photo's exact W x H, NEAR = WHITE
                      (relative inverse depth, robust 1 %/99 % percentiles -> 0..65535)
  <stem>.depth.jpg    8-bit grey preview, long side <= 1280 px
Existing outputs are moved to <dir>/_arsip/<timestamp>/, never overwritten.

Licence guard: only Depth Anything V2 *Small* (Apache-2.0) may run; the model file must match a
pinned sha256. Base/Large are CC-BY-NC-4.0 = banned for channel content.
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import time
from pathlib import Path

import cv2
import numpy as np
import onnxruntime as ort
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
DEFAULT_MODEL = HERE / "models" / "depth-anything-v2-small" / "model.onnx"
# Apache-2.0 weights only. Never add Depth Anything V2 Base/Large (CC-BY-NC-4.0).
ALLOWED_SHA256 = {
    "afb6a5c28f3b6bf1618c6e43f02073ef9dfdc70e937502d51603e57b0a1df10c":
        "onnx-community/depth-anything-v2-small onnx/model.onnx (fp32, Apache-2.0)",
}
MEAN = np.array([0.485, 0.456, 0.406], np.float32)  # ImageNet
STD = np.array([0.229, 0.224, 0.225], np.float32)
PATCH = 14
PREVIEW_LONG = 1280
SHEET_LONG = 1280
THUMB_LONG = 640


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def infer_size(w: int, h: int, long_side: int) -> tuple[int, int]:
    """Scale so the long side is ~long_side, both sides rounded to multiples of 14."""
    s = long_side / max(w, h)
    return (max(PATCH, round(w * s / PATCH) * PATCH),
            max(PATCH, round(h * s / PATCH) * PATCH))


def load_rgb(path: Path) -> tuple[Image.Image, bool]:
    im = Image.open(path)
    rotated = im.getexif().get(0x0112, 1) not in (1, None)
    im = ImageOps.exif_transpose(im)  # depth must match the photo as it is displayed
    return im.convert("RGB"), rotated


def to_tensor(im: Image.Image, size: tuple[int, int]) -> np.ndarray:
    x = np.asarray(im.resize(size, Image.Resampling.BICUBIC), np.float32) / 255.0
    x = (x - MEAN) / STD
    return np.ascontiguousarray(x.transpose(2, 0, 1)[None], dtype=np.float32)  # NCHW


def normalise(raw: np.ndarray, w: int, h: int) -> np.ndarray:
    """Relative inverse depth (bigger = nearer) -> float 0..1 at w x h, NEAR = 1 (white)."""
    lo, hi = (float(v) for v in np.percentile(raw, [1.0, 99.0]))
    up = cv2.resize(raw, (w, h), interpolation=cv2.INTER_CUBIC)  # float32 stays float32
    return np.clip((up - lo) / max(hi - lo, 1e-6), 0.0, 1.0)


def fit_long(a: np.ndarray, long_side: int) -> np.ndarray:
    h, w = a.shape[:2]
    s = long_side / max(w, h)
    if s >= 1:
        return a
    return cv2.resize(a, (max(1, round(w * s)), max(1, round(h * s))),
                      interpolation=cv2.INTER_AREA)


def write_image(path: Path, img: np.ndarray, params: list[int]) -> None:
    ok, buf = cv2.imencode(path.suffix, img, params)
    if not ok:
        raise RuntimeError(f"encode failed: {path}")
    path.write_bytes(buf.tobytes())


def make_room(path: Path, stamp: str) -> None:
    """Never overwrite: move an existing file to <dir>/_arsip/<stamp>/."""
    if path.exists():
        dest = path.parent / "_arsip" / stamp
        dest.mkdir(parents=True, exist_ok=True)
        shutil.move(str(path), str(dest / path.name))
        print(f"  arsip  {path.name} -> {dest}")


def label_font(size: int):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # very old Pillow
        return ImageFont.load_default()


def contact_sheet(rows: list, path: Path, stamp: str) -> None:
    """rows = [(stem, PIL photo, float depth 0..1)] -> photo | depth per row, long side <= 1280."""
    n, pad, gap, lab = len(rows), 8, 4, 18
    max_aspect = max(p.width / p.height for _, p, _ in rows)
    h = int(min((SHEET_LONG - (n + 1) * pad - n * lab) / n,
                (SHEET_LONG - 2 * pad - gap) / (2 * max_aspect)))
    widths = [round(p.width / p.height * h) for _, p, _ in rows]
    sw, sh = 2 * pad + gap + 2 * max(widths), (n + 1) * pad + n * (lab + h)
    sheet = Image.new("RGB", (sw, sh), (18, 18, 20))
    draw, font = ImageDraw.Draw(sheet), label_font(12)
    y = pad
    for (stem, photo, depth), w in zip(rows, widths):
        draw.text((pad, y + 2), stem, fill=(225, 225, 225), font=font)
        y += lab
        sheet.paste(photo.resize((w, h), Image.Resampling.LANCZOS), (pad, y))
        d8 = Image.fromarray((depth * 255 + 0.5).astype(np.uint8))
        sheet.paste(d8.resize((w, h), Image.Resampling.LANCZOS).convert("RGB"),
                    (pad + w + gap, y))
        y += h + pad
    path.parent.mkdir(parents=True, exist_ok=True)
    make_room(path, stamp)
    sheet.save(path, quality=90)
    print(f"sheet  {path}  {sw}x{sh}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Depth Anything V2 Small (ONNX, CPU) -> 16-bit depth maps, NEAR = WHITE.")
    ap.add_argument("images", nargs="+", type=Path, help="photos (jpg/png/webp ...)")
    ap.add_argument("--out", required=True, type=Path, help="output folder (created if missing)")
    ap.add_argument("--long", type=int, default=770,
                    help="long side for inference, sides rounded to multiples of 14 (default 770)")
    ap.add_argument("--sheet", type=Path, help="optional contact sheet JPEG (photo | depth per row)")
    ap.add_argument("--model", type=Path, default=DEFAULT_MODEL, help="ONNX model file")
    a = ap.parse_args(argv)

    if a.long < PATCH:
        ap.error(f"--long must be >= {PATCH}")
    missing = [str(p) for p in a.images if not p.is_file()]
    if missing:
        ap.error("not found: " + ", ".join(missing))
    stems = [p.stem for p in a.images]
    if len(set(stems)) != len(stems):
        ap.error("two inputs share a file stem; their outputs would collide")

    digest = sha256(a.model)
    if digest not in ALLOWED_SHA256:
        sys.exit(f"STOP: {a.model} sha256 {digest[:16]}... is not a pinned Apache-2.0 "
                 "Depth Anything V2 Small file. Base/Large are CC-BY-NC-4.0 = banned.")
    print(f"model  {ALLOWED_SHA256[digest]}  sha256 {digest[:12]}...  onnxruntime {ort.__version__}")

    sess = ort.InferenceSession(str(a.model), providers=["CPUExecutionProvider"])
    in_name, out_name = sess.get_inputs()[0].name, sess.get_outputs()[0].name

    a.out.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    rows, times = [], []
    for i, p in enumerate(a.images):
        im, rotated = load_rgb(p)
        w, h = im.size
        size = infer_size(w, h, a.long)
        x = to_tensor(im, size)
        if i == 0:  # first run allocates the arena; keep it out of the timings
            t0 = time.perf_counter()
            sess.run([out_name], {in_name: x})
            print(f"warm-up {(time.perf_counter() - t0) * 1000:.0f} ms (not counted)")
        t0 = time.perf_counter()
        raw = sess.run([out_name], {in_name: x})[0]
        ms = (time.perf_counter() - t0) * 1000
        times.append(ms)
        depth = normalise(np.squeeze(raw).astype(np.float32), w, h)

        d16 = a.out / f"{p.stem}.depth16.png"
        prev = a.out / f"{p.stem}.depth.jpg"
        for f in (d16, prev):
            make_room(f, stamp)
        write_image(d16, np.round(depth * 65535.0).astype(np.uint16),
                    [cv2.IMWRITE_PNG_COMPRESSION, 6])
        write_image(prev, fit_long((depth * 255.0 + 0.5).astype(np.uint8), PREVIEW_LONG),
                    [cv2.IMWRITE_JPEG_QUALITY, 92])
        print(f"{p.stem}  src {w}x{h}{' (exif-rotated)' if rotated else ''}  "
              f"infer {size[0]}x{size[1]}  {ms:.0f} ms")

        if a.sheet:
            thumb = im.copy()
            thumb.thumbnail((THUMB_LONG, THUMB_LONG), Image.Resampling.LANCZOS)
            rows.append((p.stem, thumb, fit_long(depth, THUMB_LONG)))

    print(f"done   {len(times)} photos, mean {sum(times) / len(times):.0f} ms/photo -> {a.out}")
    if a.sheet:
        contact_sheet(rows, a.sheet, stamp)
    return 0


if __name__ == "__main__":
    sys.exit(main())
