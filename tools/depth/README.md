# tools/depth: local monocular depth maps

Depth Anything V2 **Small** (ONNX) on the CPU via onnxruntime. One photo in, one 16-bit depth map out,
for parallax, displacement and depth-of-field passes in Super Motion.

## Licence (read first)
- **Small only, Apache-2.0.** Depth Anything V2 **Base/Large are CC-BY-NC-4.0 = banned for channel
  content** (the channel is monetised). Never download or swap them in.
- `depth.py` refuses any model file whose sha256 is not pinned in `ALLOWED_SHA256`.
- Checked 2026-11-20: both model cards say `license: apache-2.0`
  (https://huggingface.co/onnx-community/depth-anything-v2-small and the upstream
  https://huggingface.co/depth-anything/Depth-Anything-V2-Small).

## Model
- Source: https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx (fp32)
- Local: `tools/depth/models/depth-anything-v2-small/model.onnx` (99,060,839 bytes)
- sha256: `afb6a5c28f3b6bf1618c6e43f02073ef9dfdc70e937502d51603e57b0a1df10c` (= the Hugging Face LFS oid)
- I/O: `pixel_values` [N,3,H,W] float32 (H, W multiples of 14) -> `predicted_depth` [N,H,W]
  (relative inverse depth: bigger = nearer).
- Runtime: `.venv/bin/python -I -m pip install onnxruntime` (1.32.0, CPUExecutionProvider). No torch, no transformers.

## Usage (from the workspace root)
```
.venv/bin/python -I tools/depth/depth.py FOTO.jpg [FOTO2.jpg ...] \
    --out aset/<project>/assets/depth [--long 770] [--sheet /path/sheet.jpg] \
    [--model tools/depth/models/depth-anything-v2-small/model.onnx]
```
- `--long`: long side used for inference (default 770), both sides rounded to multiples of 14, aspect kept.
- `--sheet`: one JPEG with photo | depth per row, long side <= 1280 px.
- Prints the inference time per photo (the first run is a warm-up and not counted).

Per photo `<stem>`:
- `<stem>.depth16.png`: 16-bit grey, the photo's exact width x height, **NEAR = WHITE**,
  robust 1 %/99 % percentiles -> 0..65535, upsampled with cv2.INTER_CUBIC.
- `<stem>.depth.jpg`: 8-bit grey preview, long side <= 1280 px.

Existing outputs are moved to `<out>/_arsip/<timestamp>/`, never overwritten.

## Limits
- Relative depth, normalised per photo: values are not metric and not comparable between photos or frames.
- Flat documents (ID cards, screenshots, posters) get invented relief, e.g. a portrait printed on a card
  becomes a bump. Use a plane in 3D for those instead.
- Distant layers share a small slice of the range when the foreground is very near (wide street shots);
  remap the levels before using them as a displacement map.
- Speed on this laptop (Ryzen 3 3300U, 4 threads) at `--long 770`: about 3 s per photo when idle,
  5.5 to 8.5 s while the browser/IDE load the CPU.
- `models/` is git-ignored (`tools/depth/.gitignore`): the 99 MB weights stay out of commits.
