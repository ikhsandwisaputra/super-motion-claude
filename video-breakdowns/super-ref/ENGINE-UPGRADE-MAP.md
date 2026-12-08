# ENGINE UPGRADE MAP — Peta Kode Super Motion × Codrops WebGL2 (Zero-OOM)

> **Tujuan:** Memetakan secara jujur seluruh **81 teknik terverifikasi** dari 5 referensi (`youtube`, `openai`, `deadstock`, `xbox`, `pvz`) terhadap kemampuan mesin **Super Motion** saat ini (`kit/s3.js`, `kit/hidup.js`, `motion-docs/13-codrops-showcase/`, `webgl-showcase-craft.md`), lalu merancang **14 modul pustaka siap pakai** di `aset/_pustaka/super-ref/` agar kualitas visual kita bisa **100% setara 5 referensi** tanpa OOM dan tanpa keluar dari 1 mesin kode.

---

## 1. Status Kesiapan Jujur: Sudah Punya vs Perlu Dibangun

### ✅ A. Sudah Siap & Terbukti di Engine Kita Sekarang (~45% dari 81 teknik)
| Kemampuan Referensi | Sudah Ada Di Mana di Repo Kita | Catatan Penyesuaian |
|---|---|---|
| **3D Look-At Camera & Multi-Plane Parallax** | `kit/s3.js` (`ruang()`), `ST` + `onPlane`, `station-pose-camera`, `depth-row-zoom-back` | Tinggal tambah dukungan preset *5-Plane Mist* & *Noir Portrait Sandwich* + *FG Occluder Wipe*. |
| **Foto Jadi Ruang + Teks Belakang Subjek Terbaca** | `kit/s3.js` (`ruang()` + Kombo *Peek-Over + L4 Masked Wireframe Outline*) | Sudah terbukti & disetujui boss di *NASA V2*! |
| **Selam Detail (Speed-Ramp Hermite + Match-Cut)** | `kit/s3.js` (`selam()`), `match-morph`, `keyframe-dive`, `box-as-lens` | Tinggal perluas untuk *Hex Fly-Through*, *Magnifying Glass Portal*, & *Icon Anchor Match-Slide*. |
| **3D Tilted Article + Stabilo Sweep** | `fullframe-tilted-article-stabilo`, `kutipan-lepas`, `hl_verified.js` | Upgrade dengan **Ink Dimming 32–38%**, **Selective Focus Blur**, **Cursor-Driven Highlight**, & **2.2× Pop-Out Danger Quote**! |
| **12 fps Mixed Cadence & Halftone / Dither** | `posterize-time` (proven `video-4`, `video-7`), `halftone-dither`, `doc-photo-treatment` | Langsung siap pakai untuk efek kertas kusut `12fps` & *35mm Filmstrip*. |
| **Slit-Scan, Smear Stretch, Dot Morph & Gravity Blocks** | `slit-scan`, `smear-stretch`, `dot-morph-two-wave`, `gravity-rigid-blocks`, `retak-layar` | Tambah *Barrel Optics Warp + Horizontal Slice Matte + 1f Invert Slam* ala James Jani! |
| **WebGL2 → Canvas 2D Bridge (`makeGL`) & O(1) Blur** | `webgl-showcase-craft.md` (`makeGL` 47ms/frame headless) + `v2-spatial-vox-anti-ppt.md` half-res blur cache | Pondasi anti-OOM untuk semua shader baru di bawah! |
| **Audio Mix Pipeline & Non-Tonal SFX** | `tools/studio/sfx_probe.py`, `chapter-bed-calm-by-rms`, `silence-then-bright-hit`, `vo-eleven-v4-default` | Kunci target `-14.5..-15.5 LUFS`, `LRA 4–5 LU`, silence drop `0.8–1.2 s` sebelum portal bab! |

---

### 🔧 B. 14 Modul Baru Prioritas P0/P1 yang Akan Kita Bangun (`aset/_pustaka/super-ref/`)

Semua modul dirancang **deterministik terhadap waktu `t`** (zero `Math.random()`, zero `performance.now()`), menggunakan **single shared WebGL2 canvas (`makeGL`)** atau **half-res scratch canvas** agar RAM tetap **`O(1)`** dan aman untuk render long-form 10–15 menit!

| # | Modul Baru | Referensi Sumber | Basis Teknologi & Reuse Codrops | Spesifikasi Teknis Inti |
|---|---|---|---|---|
| **1** | `gl_optical_unifier.js` *(P0)* | Semua 5 Video | WebGL2 `makeGL` + Codrops `Ultra-Water` (AgX + TPDF dither) | Single-pass post-FX global: **Radial Vignette**, **Speed-Reactive Edge CA** (`0.2px` diam → `1.8px` cepat, `0px` di zona teks pusat!), **Tilt-Shift DOF Band**, **3% Filmic Grain**, & **Controlled Bloom (`threshold 0.85`, halo `<1%`)**. |
| **2** | `gl_curl_smoke_rim.js` *(P0)* | Magnates (`openai`, `youtube`) | WebGL2 fBM / Curl-Noise + Codrops `sakura-fantasy` height fog | Layer kabut/asap volumetrik deterministik (`Screen` blend, desaturated tint `#374B44`/`#6E070A`) + diagonal volumetric god-ray beam + energy-conserving bokeh dust (`procedural-eye` + `mrdoob`). |
| **3** | `gl_refractive_portal.js` *(P0)* | Magnates (`openai`) | Three.js `ExtrudeGeometry` + Codrops `the-hand` / `glass` frosted shader | **Chapter Portal #1:** Reverse Hex/Emblem Z-fly-out (`power4.out`) + **Horizontal Frosted Refractive Glass Strip** center-out (`18f`) mem-blur 3D emblem di belakang + left-to-right emissive light sweep + SVG micro-HUD ticks. |
| **4** | `gl_rgb_grid_portal.js` *(P0)* | ColdFusion (`xbox`) | WebGL2 ray-plane fragment shader (`< 1ms/f`) | **Chapter Portal #2:** Grid perspektif 3D miring (`rotateX 58°`, `rotateZ -18°`) dengan offset RGB `±2.5–3px` + warm corner bleed + inset living footage `80%×81%` + condensed title. |
| **5** | `gl_page_curl.js` & `gl_bend_flip.js` *(P0)* | SunnyV2 (`pvz`) | Three.js `PlaneGeometry (64×32)` vertex shader + Codrops `dreamfold` fold math | **Cylinder-Fold Page-Curl IN/OUT** (sudut 35°, silinder 14%, backside shading + dynamic cast shadow) + **Dual-Sided S-Wave Bendable Paper Flip** (`rotation.y: 0→PI`, texture swap @90°). |
| **6** | `gl_ink_tear_wipe.js` *(P0)* | Magnates (`youtube`, `openai`) | WebGL2 domain-warped fBM + Codrops `SeamTransitions` / `ferro-toggle` | Diagonal **Crumpled Paper (12fps) + Ink-Rip / Lightning Tear Split** (dua belahan frame terpisah + percikan bokeh dari celah) + **Organic Ink-Blot Spread Matte** (`9f`). |
| **7** | `ui_evidence_3tier.js` *(P0)* | Semua 5 Video | HTML/SVG-to-Canvas vektor + `hl_verified.js` + half-res blur | 1 komponen terpadu dengan 4 mode:<br>1) **Cursor-Driven Dimmed Highlight** (32% kontras non-fokus, kursor SVG)<br>2) **3-Beat Whip-Pan + Ink Dimming** (2f directional blur `40px` + `38%` dim)<br>3) **Selective Focus Blur** (mask tajam hanya baris aktif)<br>4) **2.2× Pop-Out Danger Quote** di atas dokumen `blur(12px)`. |
| **8** | `ui_os_window_stack.js` *(P0)* | ColdFusion (`xbox`) + James Jani (`deadstock`) | Canvas 2D / DOM-to-Canvas | Chrome jendela OS tajam `0px` radius (`#D5D7DA` ColdFusion atau dark macOS/Zoom border hijau `#2EB845` James Jani) berisi video/foto hidup, slide-up `easeOutQuint` kaskade + crossfade scrim `93%`. |
| **9** | `ui_dof_timeline_token.js` *(P0)* | ColdFusion (`xbox`) | Canvas 2D + **O(1) Half-Res Scratch DOF** | Timeline horizontal di grid perspektif gelap dengan **Traveling Accent Token** meluncur antar soket mendahului pan kamera `inOutCubic`, node tepi otomatis ter-blur 1-pass! |
| **10** | `ui_data_metaphors.js` *(P0)* | ColdFusion + Magnates + James Jani + PvZ | Canvas 2D / SVG / Three.js | Paket 5 visual data anti-PPT (wajib dukungan sublabel `≈ Rp…`):<br>• **Liquid-Drain Typographic Gauge** (`$1 → -$0.64`)<br>• **Financial Contrast Glide** (`$20B → -$500M` atas scrim)<br>• **3D Wireframe-to-Fill Bar Chart** & **Frosted Org-Tree**<br>• **2D→3D Pitch-Tilt Radar + Odometer + Surface Dive**<br>• **Stark Black Clinical Matrix** + **Macro Stepped Death Tick**. |
| **11** | `ui_board_tracker.js` *(P0)* | Magnates (`openai`) + James Jani (`deadstock`) | Canvas 2D + WebGL2 Mosaic Shader | Papan headshot B&W tokoh di petrol-slate `#0C1B23` + `+` grid, **stempel grunge `-4°`** (`FIRED`/`RESIGNED` wipe + stagger), **Slot-Reel Vertical Roll + Progressive De-Mosaic** (`8×8 → 16×16 → 32×32 → 100%`), & **Living Lower-Third** mutasi status real-time! |
| **12** | `gl_slitscan_cipher.js` *(P1)* | James Jani (`deadstock`) | WebGL2 Barrel Optics + Slice Matte + Canvas Type | **Slit-Scan Echo Kinetic Title** (kursor blok + echo tiling + barrel distortion + slice matte → 1f hard invert slam ke cyclorama putih) + **Cipher Scramble-Decode Countdown** + **Luminance-Fade Word Title**. |
| **13** | `rig_3d_anchor_room.js` *(P1)* | James Jani (`deadstock`) + Magnates (`openai` Part 9) | Three.js `MeshStandardMaterial` + `CanvasTexture` + `RectAreaLight` | Panggung **Ruang 3D Persisten** (monitor 3D di dalam ruang gelap tematik yang menampilkan live chart/theory board + kamera dive-in) + mode **Fern-Style 3D Faceless Clay Mannequin** dengan uplight kolong meja! |
| **14** | `gl_saber_crt_glitch.js` *(P1)* | PvZ + OpenAI + Xbox | WebGL2 FBM SDF Fire + Aperture-Grille + Pixel-Sort | **Saber Fire Ignition** di atas SVG path logo (Trim Path → curl-noise flame), **Retro-CRT Phosphor / 2px Vertical Aperture-Grille Scanlines** + **48-bar 3D Voice Waveform**, & **RGB Scanline + 2f Vertical Pixel-Sort Glitch** (`0.33s`, dipakai hemat hanya saat naskah memicu). |

---

## 2. Catatan Jujur Batasan & Solusi

1. **Speed-Ramping Klip Live-Action Ekstrem:** Kelima video referensi hampir tidak mengandalkan *optical-flow Twixtor live-action speed-ramp* (mereka jauh lebih banyak memakai **camera Z-dolly speed-ramp**, **2–4 frame whip-pan**, dan **anchor match-cut**!). Jika suatu saat boss butuh slow-mo ekstrem pada klip footage nyata, kita pra-proses klipnya dulu pakai FFmpeg `minterpolate` sebelum masuk engine.
2. **Aset 3D Kompleks (mis. Mannequin / Tangan Sculptural / Gedung Spesifik):** Untuk objek 3D organik super detail (seperti tangan 3D di *OpenAI* atau mannequin Part 9), Three.js bisa memuat model `.glb` berlisensi CC0/MIT ringan (< 5 MB) yang dirender deterministik per frame di headless Chrome WebGL2 — atau memakai **Ahpo multi-layer 2.5D relit cutouts** yang jauh lebih cepat diproduksi dan terbukti dipakai 90% oleh MagnatesMedia sendiri!
3. **Target FPS Render Long-Form:** Untuk video 10–15 menit, **30 fps + real motion blur (K=4–6 subframes pada transisi cepat, K=1–2 pada hold tenang)** jauh lebih efisien waktu render daripada 60 fps mentah, sambil tetap terasa sehalus SunnyV2 jika easing quintic & kamera drift dihitung pada presisi sub-pixel float! (Opsi 60 fps tetap bisa diaktifkan untuk *hook* pendek atau promo khusus bila boss mau.)
4. **Disiplin Anti-OOM (`v2-spatial-vox-anti-ppt.md`):** Semua 14 modul di atas wajib mematuhi: (a) 1 shared WebGL2 canvas / half-res scratch blur, (b) `width = height = 0` auto-free cache 1.5s di luar `[t0, t1]`, (c) cek headless dalam `systemd-run --user --scope -p MemoryMax=1800M`.
