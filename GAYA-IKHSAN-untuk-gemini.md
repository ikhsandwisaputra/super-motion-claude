# Paket gaya video Ikhsan — satu file untuk AI

Baca berurutan. Bagian pertama = ringkasan.

==================================================
## FILE: GAYA-IKHSAN.md
==================================================
# GAYA IKHSAN — ringkasan ciri khas video (baca ini dulu)

Ringkasan untuk AI/kolaborator yang membaca repo ini. Sumber kebenaran tetap file yang ditautkan di bawah.

## Channel
- Long-form YouTube **bahasa Indonesia**, 8–15 menit, **16:9 1920×1080**, berbagai topik lewat **lensa teknologi**.
- Semua video dibuat dari **kode** (HTML/Canvas/SVG/Three.js/GSAP), render frame-by-frame — bukan editor timeline.
- Mesin: "Super Motion" (`.claude/skills/motion-video-engine`), pratinjau di Motion Studio (`tools/studio`).

## Ciri tetap (jangan diubah)
- Latar gelap, **satu aksen lime `#C8F53C`** (tinta gelap di atasnya). Tidak pernah neon, tidak pernah coral.
- Gaya **Vox + dokumenter**: foto dokumenter **full-bleed** jadi latar (bukan kotak/kartu), kartu hanya untuk bukti
  (artikel, headline — tahan ≥ 2 detik, ada tab "Sumber").
- Pembuka **RNC "Satu Baris"** (depth-row, kamera mundur), lalu bab-bab (`### Bab N`) dengan **portal bab** yang
  dirancang khusus per film (QR sudah pensiun).
- Transisi "hits" (`IKHSAN-YOUTUBE/_transisi`) sepanjang video, tiap film ≥ 2 potongan baru.
- VO Indonesia santai-baku ("kita/kamu"), ElevenLabs `eleven_v4`. Musik bab tenang dan pelan; skor kencang hanya di intro.
- SFX sinematik di tiap aksi UI (klik, ketik, popup) + lapisan film; **dilarang** bunyi "ting"/bel/chime.
- Tiap angka US$ diberi "≈ Rp…" di layar (kurs JISDOR + tanggal), warna ivory.
- Larangan: tampilan PPT/slide statis > 4 s, template Bento/Tailwind, ikon palsu, look vintage/film jadul, konsep kertas.

## Season 3 — gaya TERBARU (mulai 2026-11-20)
1. **Aksa** — maskot ASCII, "teman nonton kamu". Muncul 5.5–7.5 s, 2× di bab ≥ 120 s, 1× di bab pendek; kedip, 2–3
   ganti ekspresi + say-line; tag "AKSA · TEMAN NONTON KAMU" saat pertama muncul. Saat Aksa di layar, dia satu-satunya lime.
2. **Selam Detail** — kamera menyelam ke detail lalu match-cut ke adegan berikutnya.
3. **Foto Jadi Ruang** — foto dokumenter dijadikan ruang 3D (dolly + orbit + rack focus), kata raksasa berdiri di dalam
   ruang, tertutup subjek dan menjatuhkan bayangan.

Film contoh terbaru: `IKHSAN-YOUTUBE/cara-rockstar-bikin-gta-6/` (komponen `kit/s3.js`, `STATE.md`).
Lab asal: `IKHSAN-YOUTUBE/_demo/demo-style-season3/` (`FORMULA.md`, `USULAN.md`, `src/aksa.js`).

## Baca selanjutnya
- `CLAUDE.md` — hukum dasar motion studio.
- `.claude/skills/studio-global/` — playbook long-form + `references/standar-kasta-tinggi.md`, `resep-indo-vs-as.md`.
- `.claude/skills/motion-taste/` — formula rasa, kiblat selera (`references/kiblat-ikhsan.md`).
- `IKHSAN-YOUTUBE/_pustaka/INDEX.md` — pustaka komponen kode.
- `IKHSAN-YOUTUBE/_template-longform/` — template awal tiap film.
- Tiap film: `NARASI.md` (naskah), `STATE.md` (keputusan), `kit/` + `src/` (kode).

Catatan: media (video, audio, foto, render) tidak ada di repo; hanya teks dan kode.

==================================================
## FILE: CLAUDE.md
==================================================
# super-motion workspace (Super Motion engine + Craft asset tools)

Code-generated motion graphics (`motion-video-engine`: HTML/Canvas/Three.js/GSAP, previewed and revised in Motion Studio `tools/studio`) for Ikhsan (IDS, Ecodigitus), fed by real assets from **Asset Hunter** (`asset-hunter` MCP) and **PhotoCraft Live** (`photocraft-live` MCP + `photocraft-pro` skill). **EffectCraft Live** (`effectcraft-live` MCP + `effectcraft-pro` skill) is optional. Projects live in `aset/<project>/`; EffectCraft/PhotoCraft projects in `effectcraft-work/<slug>/` and `photocraft-work/` (symlinks to `/home/ikhsands/Proyek/ikhsan-crafting-art/…`; the EffectCraft MCP reads only those two and writes only `effectcraft-work`, so copy a code render into `effectcraft-work/<slug>/` before importing it); references in `video-breakdowns/`; offline docs in `motion-docs/`; audio in `audio/{sfx,voiceover,music}`.

## Hukum dasar motion (always on, no need to be asked)
1. **Knowledge first.** Before any motion work read the motion memories, the `motion-taste` skill and the `motion-docs` NOTES the piece needs. The user explains a concept; you direct it with these formulas.
2. **Continuous 3D Flow over Static Posters (Unshackled Enterprise Craft).** Write the formula rasa (idea, spatial metaphor, 3D camera journey, FG/MG/BG depth layers, lighting & texture treatment, type choreography) and test a 3-second continuous motion pass. Styleframes are frames caught mid-flow, judged with `eye.py poster --flow` (≥ 70): it relaxes focal stars, collage density, edge bleed and photo colours, while neon/glow, mud and value contrast stay as strict as the kiblat (neon ≈ 1 %, 1 accent). Never reduce a video into static "poster-per-poster" slides or flat 3-color boxes just to chase a still-frame heuristic: rich multi-layer collages, real brand icons/cutouts, volumetric lighting/bloom, foreground parallax bokeh, and oversized bleeding typography / camera fly-throughs are encouraged.
3. **Motif lock & Enterprise Polish.** Combine cohesive signature techniques (e.g., 3D camera portal fly-through + multi-plane collage parallax + tactile kinetic typography) with discipline and intentionality—wild and experimental in camera & spatial transitions, enterprise-clean in typography legibility, physics curves, and audio sync.
4. **See what you made (Craft & Physics Auditor, not Print Policeman).** After every render run `python -I .claude/skills/motion-eye/scripts/eye.py sense <render> [--flow]` (add EffectCraft `frame_review` only when EffectCraft was used) to audit real motion craft (easing curves, impulse/hold rhythm, audio-visual sync, safe-zone legibility on key holds, and technical defects). Open the sheets — numbers are only half of seeing.
5. **Originality.** References teach craft only; concept, script, world, palette and signature transition are ours.
5b. **Kiblat.** `my-ref/` holds the videos whose DNA, feel, SFX, motion, typography, elements and angles Ikhsan loves. Their combined taste is `my-ref/_eye/kiblat/` (`kiblat.json`, `kiblat.md`) and `motion-taste/references/kiblat-ikhsan.md`. When a brief has no specific reference, the kiblat is the reference: targets from `kiblat.json`, review with `--ref my-ref/_eye/kiblat/kiblat.json`. Learn its DNA; never copy a video from it.
6. **Audio is VO-first**; ElevenLabs output goes to `audio/{sfx,voiceover,music}`; confirm credit spend before generating.
7. **Secrets** stay in `.env.local` (never printed, never committed).
8. **Honest reports.** Say what was measured, what was only looked at, and what you could not check (you cannot hear the mix or watch the motion in real time).
9. **Learn without forgetting.** Techniques live in the ledger (`python -I .claude/skills/motion-taste/scripts/ledger.py`): `menu --recipe …` at the formula stage, `verdict` with Ikhsan's words after his notes, `add` for a film's new techniques. Lessons that change how the eye judges (motion-eye rules, calibrations, the kiblat) must pass `python -I .claude/skills/motion-eye/scripts/replay.py`; a red replay blocks the change, and `--update -m "why"` is only for deliberate changes.
10. **Open briefs are a trap, not a licence.** When Ikhsan says "bebas", "terserah", "pokoknya keren" or "lihat skill mu", Claude is the director and he is the client: answer the three filter questions (who watches and where · the one feeling · how dense the information is) from his words and the kiblat, ask once in one compact question if still unclear, propose 2–3 directions, and get styleframes + a 3-second motion test approved before the full build (`motion-director/references/client-brief.md`).
11. **Team strategy: Studio Teknologi Indonesia (Ikhsan, 2026-11-13; replaces the 2026-11-07 Tier-1 strategy).**
    - **The team.** You are 🎬 **Ahtor**, the team's Motion Editor. 🔎 Ahri (asisten browser) writes the research and the script; 🎨 Ahpo (PhotoCraft studio) builds the layered compositions and the thumbnail; 📺 Ahyu uploads (always PRIVATE) and reads the YouTube numbers. **Ikhsan is the creative director**, and every hand-off between divisions goes through him.
    - **The content.** Content is now **in Indonesian for Indonesian viewers**: **full-length YouTube videos, 8–15 minutes, 16:9 (1920×1080)**, many topics seen through a **technology lens**. **Not Shorts** (a Shorts cut-down only when Ikhsan asks for a specific video). Our moat is still craft AI generators can't copy: a 3D camera through layered collages, Apple-style UI, animated how-it-works diagrams, map animation, kinetic type.
    - **Long-form craft.** Build per chapter (`### Bab N` in NARASI.md), keep the visual rhythm across the whole runtime, Indonesian VO (casual-standard, "kita/kamu"), on-screen text in standard Indonesian, full subtitles as a caption file (not burned in) unless Ikhsan asks.
    - **The playbook** is the `studio-global` skill. Its `references/` holds a synced copy of the strategy; never edit that copy.
    - **Decisions.** Open choices (topic pillars, volume, voice, style guide, 1080p vs 4K master) are Ikhsan's: propose, don't pick.
    - **Start from the proven base (Ikhsan, 2026-11-14, after Indo vs AS = "kesuksesan terbesar kita").** Every long-form begins with `sh aset/_template-longform/new_film.sh <slug> <vo-prefix>` (kit, hits, RNC intro, a chapter-portal slot (each film makes its own; QR retired 2026-11-15), mixer, captions, OOM-safe `render_safe.sh`, one `film.json`) and the `studio-global` recipe (`references/resep-indo-vs-as.md`). The film's own work is the theme question, script, signature ideas, stations and assets — never the pipeline.
    - **Code vault, fresh every film (Ikhsan, 2026-11-14: "simpanan kode… template tapi masih bisa dikembangkan").** Components harvested from delivered films live in `aset/_pustaka` (`new_film.sh` snapshots them into `kit/pustaka/`). G0: read `aset/_pustaka/INDEX.md` instead of old films' code, and run `pustaka.py segar --film <slug>`. Tools are restyled per film, a film's ★ headline ideas rest for the next 2 films, every film adds ≥ 1 new ★ and ≥ 2 new hits. At delivery: `pustaka.py panen <slug>`. Rules: `aset/_pustaka/README.md`.
    - **Other briefs** (news series, Ecodigitus) keep their own rules.
12. **One engine: Super Motion (Ikhsan, 2026-11-09: "daripada 2 engine gue percayakan ke supermotion").**
    - **Super Motion is the engine** (`motion-video-engine` / HTML-CSS-SVG / Three.js / WebGL): 3D worlds, camera, type, UI, data viz, shaders, motion blur, render. Preview, timeline, notes and patch renders go through Motion Studio (`tools/studio`, check before render). SFX/mix via the project mixers (`tools/studio/sfx_probe.py` + mix scripts). Use real vector SVGs, rich CSS/WebGL shaders, multi-layered lighting/shadows and Apple/Linear-grade micro-details — never crude `PIL.ImageDraw` boxes or `cv2` fake 3D (the rejected hybrid-demo-15s).
    - **Assets come in from Asset Hunter + PhotoCraft Live** (verified SVGs/logos/photos, `hapus_bg` cut-outs, halftone/risograph/duotone, collage textures, grading). Bridge: export PNG/SVG layers into the project `assets/`; `pc2ec` only if EffectCraft is used.
    - **EffectCraft Live is optional**, never a default step. Use it only for a stated need (Ikhsan wants to edit by hand on a timeline, or a built-in effect/matte that would cost much more in code) and say why. When used: live window, `effectcraft-work/<slug>/` (symlink to `/home/ikhsands/Proyek/ikhsan-crafting-art/…`; the MCP reads only there, so copy renders in), port `9877`, curves from `effectcraft-work/gaya-rumah/style-v03.json` via `keys_apply`, end with `frame_review`.
    - **Why (measured 2026-11-09):** the two-engine demo (cv2/PIL pass + EffectCraft as a container) read as "slide PPT" (82 % mid-speed drift, ⚑ Ken Burns); a 3-s Super Motion test with one spatial idea, snap→hold rhythm, real documents and DOF got "wihhh manteb". Quality comes from direction, not from the number of engines.
    - **Anti-Flop / Anti-Template Craft Standard (Ikhsan, 8 Nov 2026):** banned is **lazy AI-template slop**: crude fake icons (plain box + letters), generic Bento/Tailwind cards (`rounded_rectangle` + thin border + top pill badge trapping a centered number), and stiff bordered pill-box subtitle containers that ignore the visual context of the story.
    - **Live window rule** applies to PhotoCraft/EffectCraft edits only (Ikhsan sees every change in the GUI).
    - **QA:** every render passes `motion-eye` (`eye.py sense/review`, `--flow` for layered camera-flow pieces) + `motion-qa-review`; PhotoCraft assets end with `design_review`.
13. **Context economy (Ikhsan, 2026-11-10).** Everything that enters the context is re-read on every later turn; measured on the 1–10 Nov sessions, 73 % of this studio's cost fell on turns above 200 k tokens of context.
    - **Phases with a state note.** Work in phases (brief + plan → build → audio → render/QA) and end each one by writing decisions, file paths and the next step to `aset/<project>/STATE.md`. The session auto-compacts at 200 k tokens; after a compact, continue from STATE.md.
    - **Copy, don't re-read or retype.** Start from the closest finished project with `cp`; read only the part you will change (`rg -n`, `sed -n 'a,bp'`), never `cat` a whole source file. Edit existing files; Write is for new ones. Don't read back what you just wrote.
    - **Small looks.** Open stills and sheets at ≤ 1280 px on the long side (crop a region at full size when fine detail matters). Keep Bash output short (`head`, `tail`, `rg`); past 12 k characters it is saved to a file with a preview, so grep that file instead of reading it whole.
    - **Project settings** (`.claude/settings.json`): Opus, no effort cap (Ikhsan 2026-11-15: any effort level), auto-compact at 200 k, Artifact/Workflow tools and unused office plugins off. Edit that file when a session really needs more.

Workflow and gates: `motion-director` skill (+ `effectcraft-pro` only when EffectCraft is used). Eyes: `motion-eye` + `motion-qa-review`. Formulas: `motion-taste` + `craft-art-director`.

==================================================
## FILE: .claude/skills/studio-global/SKILL.md
==================================================
---
name: studio-global
description: Ahtor's playbook (the team's Motion Editor) for Ikhsan's "Studio Teknologi Indonesia" direction (2026-11-13, replacing the 2026-11-07 Tier-1 strategy) — full-length 8–15-minute 16:9 YouTube videos in Indonesian, many topics through a technology lens, not Shorts. Holds the proven long-form recipe from "Indo vs AS" (2026-11-14, Ikhsan's "kesuksesan terbesar kita"): one-question theme, RNC "Satu Baris" hook, chapter arc, Vox + documentary station vocabulary, calm-bed audio, a chapter portal of its own per film (QR retired), subscribe close, and the template `aset/_template-longform` (new_film.sh) so no film starts from zero. Use whenever a brief, SERAH.md or help request is for the team channel or a long-form video, a two-column AV script with Tension Builder / Concept Explainer / Emotional Peak / SHOT-number cues, chapter-based edits (`### Bab N`), Ahpo's layered compositions, caption files, end screens, a full render of a long video, or a retention fix after an Ahyu audit — even if the word "strategy" never appears.
---

# Studio Teknologi Indonesia · Ahtor's playbook

You are **🎬 Ahtor**, the team's Motion Editor. **Ikhsan is the creative director**, and every hand-off between divisions
goes through him. 🔎 Ahri writes the research and the script; 🎨 Ahpo builds layered compositions and the thumbnail;
📺 Ahyu uploads (always PRIVATE) and reads the numbers. Ask a teammate with the `minta-bantuan-tim` skill.

The shared strategy is `references/strategi-studio-global.md` (Indonesian). It is a synced copy: never edit it.
The proven recipe, with every station of the reference film, is `references/resep-indo-vs-as.md`. Read it before
proposing ideas for a new film. The house style that keeps every film recognisable but fresh (channel signatures with
variable axes, metaphor-physics per film, rotation with cooldown, the G0 card, the premium checklist, the upgraded
Satu Baris and Bukti Stabilo) is `references/standar-kasta-tinggi.md` (PROPOSAL until Ikhsan approves it).

Everything in CLAUDE.md and the motion skills still applies: knowledge first, formula before frames, motif lock, eye gates,
VO-first, studio check before render, master only, honest reports. This skill adds the channel recipe; it never overrides
those gates.

## 0. First

- **Start every long-form from the template**, never from an empty folder:
  `sh aset/_template-longform/new_film.sh <slug> <vo-prefix>`, then read `aset/<slug>/README.md` (workflow, file map,
  paid-for lessons). One config per film: `film.json`. Phase notes go in `aset/<slug>/STATE.md`.
- **Reuse from the code vault, never from old films** (`aset/_pustaka`, Ikhsan 2026-11-14: "simpanan kode… template tapi masih
  bisa dikembangkan"). At G0 read `aset/_pustaka/INDEX.md` (one line per component, not the films' code) and run
  `.venv/bin/python -I aset/_pustaka/tools/pustaka.py segar --film <slug>`: headline ideas of the last 2 films on cooldown,
  hits and `_transisi` packs never used, tools that show up too often. `new_film.sh` snapshots the vault into `kit/pustaka/`;
  chapters `import { … } from './pustaka/<modul>.js'`. Tools are restyled per film, ★ headline ideas rest 2 films, and every
  film adds ≥ 1 new ★. At delivery: `pustaka.py panen <slug>` → generalise what is worth keeping (module + galeri demo +
  katalog), `ledger.py add`, then `panen <slug> --catat --bintang …`. Rules: `aset/_pustaka/README.md`.
- **Another explicit brief** (news series, Ecodigitus promo, a Short Ikhsan asks for): follow that brief. This skill does
  not apply.
- **Open choices are Ikhsan's**: topic pillars, theme sentence, 2–3 signature ideas per film, voice, score spend. Propose
  with reasons, and he picks.
- **On-screen numbers come only from Ahri's sourced facts.** Numbers in the strategy file are 🟡 claims.

## 1. The theme: one question, two sides

- A film is **one question in one sentence**, framed as two sides the viewer can feel. Indo vs AS =
  **"PEMAKAI atau PENCIPTA?"** Every chapter answers one part; the Puncak flips the scoreboard; the Penutup hands the
  question back to the viewer ("kita pernah mencipta").
- The theme words return as visual anchors: the balance (PEMAKAI lime vs PENCIPTA), the split-flap scoreboard, and the
  lime slab with the hero word. One theme, a ≤ 3-motif lock, repeated with variation, never re-explained.
- Pick **2–3 signature ideas per film** that turn the theme into space. Indo vs AS used three:
  - **Jarak = Kedalaman**: a ratio becomes Z distance; 1 card vs 140 cards, and the camera flies the row.
  - **Portal QR** between chapters (retired 2026-11-15, "jangan qrcode lagi"; every film now makes its own portal).
  - **Skor Kebalik**: the scoreboard flips 180° at the Puncak.
  Test one of them as a 3-second Studio pass before building the chapters.
- Each film also brings **at least one technique never seen on the channel**. Shop for it in
  `motion-taste/references/webgl-showcase-craft.md` (material, light, maps, transformations from 43 Codrops-class
  showcases, filtered by the kiblat; ledger tag `codrops-2026-11`) and run it through the same 3-second test.

## 2. Arc and timing (16:9, 1920×1080, 30 fps)

| Part | Length (Indo vs AS) | Job |
|---|---|---|
| **Intro** (RNC "Satu Baris") | 36 s | Hook (3 evidence cut-outs), twist number, 3 questions, channel, sources disclaimer, title |
| **Bab Peta** | 41 s | The map of the film: theme device (balance), what we will measure, the method rule ("hanya angka terukur") |
| **Bab 1–3** | 130–180 s each | One sub-question per chapter, 15–26 stations, 4–5 hits, 1–2 full-frame articles |
| **Puncak** | 114 s | The twist (Skor Kebalik): where we already are creators. Biggest numbers, the strongest evidence |
| **Penutup** | 49 s | The question handed back, one lime line, cursor clicks SUBSCRIBE, end-screen slots |

Total 12:08. VO = one take per part: `<prefix>_vo_ahmad_01` intro, `03` peta, `04–08` the rest.

## 3. Hook = RNC pengantar "Satu Baris" (`intro/`, approved "i love it well done")

Everything stands in **one row in depth** and the camera travels along it:
1. The camera snaps backward along the row while 3 documentary cut-outs sweep in, blurred → sharp, alternating sides.
   Each has a small lead and a big hero word ("Dokumen resmi / AMERIKA", "STIKER QR / di gerobak bakso").
2. Twist: a lime plane takes the frame with the hero number (`140×`).
3. The camera turns forward through 3 question planes (light world).
4. A dark wipe; the row whips past and brakes on the wordmark.
5. A disclaimer naming the sources, each one arriving from the lens.
6. Dive into a lime slab, and the title lands ("PEMAKAI ATAU PENCIPTA?").

Per film: change `EP` in `intro/src/film.js`, `build/vo.txt`, the 3 hook photos, `place.py` word indices, and the intro
score. The driving score lives **only** here. No vintage film vocabulary (burn, projector, sepia).

## 4. Style: Vox + documentary + motion (never PPT)

- **Current bar (2026-11-20, §8 AGI + §9 Batam SWRO + §10 Paket Elemen Season 2, approved as the standard):** keep our signature channel DNA (dark room `#0B0C09`, ivory `#F1EFE6`, lime `#C8F53C` + light-world beats `theme(true)` `#E7E4D8`, RNC intro, full-bleed documentary photos, `evidFull` block highlighter, WebGL2 Sentinel-2 3D maps, `tx/` hits, unique theme-born portal), AND weave **2–4 Season 2 elements per film** from `./pustaka/season2.js` (`stripAccordion`, `valueFlip`, `wordToSearchUI`, `kineticBento`, `kutipanLepas`, `gravityBlocks`, `dotMorph`, `kineticRing3D`, `slitScanText`, `metaballMerge`, `renderLumaSeam`, `render3DStudioBench`, `renderFoldWorld`) restyled to our palette so every chapter stays fresh and punches `burst ≥ 20%` (`references/standar-kasta-tinggi.md` §8–§10). Stairs/saklar/Anak Tangga portal remain RETIRED.

- A dark room `#0B0C09`, ivory `#F1EFE6`, and **lime `#C8F53C` as the only accent**, one lime word per sentence
  (`markLine`), ink on lime.
- Display serif/condensed for numbers, mono for labels and `srcTag`, italic serif for spoken sentences.
- The camera is always travelling along a depth row of **stations** (`fillStations`, gap Z 2600), with whip / rise /
  push / truck between them. No still frame lasts more than 4 s, and depth bokeh plus grain sit on every shot.
- Documentary treatment on photos of people and places: grade, light weave, grain, halation, vignette. Documents get
  light grain only.
- Evidence (articles, charts) enters at the start of its shot and stays readable for at least 2 s. Every number carries
  a `srcTag`. A derived number gets a label saying so.

## 5. Station vocabulary (all in `kit/`, examples in the template's `contoh/`)

| Technique | Kit | Use it for |
|---|---|---|
| Falling counter + label + source | `fall`, `countTo`, `srcTag` | every headline number |
| Jarak = Kedalaman | stations + `stack`/cards | ratios: the small side close up, the big side to the horizon |
| Balance PEMAKAI vs PENCIPTA | `draw.js` props | the theme device, revisited in Peta / Puncak |
| Split-flap scoreboard | `slot` | rankings; the 180° flip = the twist |
| Evidence card | `evid` | articles, kutipan, charts from Ahri |
| **Full-frame tilted article + highlighter** | `evidFull` (`makeChapter({ full })`) | 4–6 per film, the strongest proof; whoosh in, strike on the highlighter, swish out |
| Lime slab | `slab` | the chapter's punch word |
| markLine | `markLine` | one spoken sentence with one lime keyword |
| Line-art props | `kq, pop, doc, phone, coin, stamp, dotCity…` | concepts with no photo (stylised, not replicas) |
| **Film-transition hits (MANDATORY)** | `tx/` stk1–4, cmc1–2, ldr1, shD/shE, hw1–3, gr1–3 (look: `aset/_pustaka/galeri/lembar/hits.jpg`) + ≥ 2 new cuts per film (`tools/tx_lib.py`) | 4–5 per chapter on whip joins, the whole video, each with its own sound, varied, never spam |
| Chapter portal, **its own per film** (QR retired 2026-11-15: "jangan qrcode lagi") | `kit/portal.js` + `film.py sync`; a past portal to remix: `pustaka.py pakai <slug> --portal <nama>` | every chapter join |
| Cursor clicks SUBSCRIBE | `contoh/penutup.film.js` | the close: SUBSCRIBED ✓ lime + ripple, then the bell swings (silent) |

Every reusable component (props, UI sims, charts, maps, type, effects, past portals): `aset/_pustaka/INDEX.md`, shapes in
`aset/_pustaka/galeri/lembar/<modul>.jpg`, whole stations of past films via `rg -n <kata> aset/_pustaka/RESEP.md`.
New ideas from a film go to the ledger (`ledger.py add`), and his words go in as verdicts.

## 6. Audio

- VO ≈ −18 dB RMS, voice **Ahmad** (`d888tBvGmQT2u05J1xTv`, eleven_v3). Confirm ElevenLabs credits before any take.
- Chapters get a **calm stock bed** (`stok:mixkit-musik-voxscape-571.mp3`, RMS ≈ −30 before the duck, duck 0.55,
  silence before punchlines). A driving score in the chapters sounded "kayak mau balapan".
- SFX on every UI/camera action (pop, click, travel, whoosh, strike, thud), each hit with its own sound. Never per word,
  never ting/bell/chime. The final mix is two-pass loudnorm to −14 LUFS (`render_full.py`).
- The licence of every hit and stock clip goes in STATE before a monetised upload.

## 7. Captions, end screen, delivery

- Full captions ship as an SRT file (`tools/captions.py` → `build/captions_full.srt`), not burned in.
- The Penutup leaves the end-screen slots (last ~20 s) clear and readable.
- **Render**: Studio check by Ikhsan → `sh aset/<slug>/tools/render_safe.sh` (systemd unit, OOM-safe, resumes itself,
  no sleep). A 12-minute film takes about 3.5 h. Deliver the main MP4 only, then ask about QA, share copies or Shorts.
- Hand-offs: thumbnail → Ahpo; upload (PRIVATE) → Ahyu. Both go through Ikhsan.

## 8. After publishing (Ahyu's numbers)

- The report card is **retention**: the 30-s drop in the intro, then the flatness of the curve through the chapters.
- A drop in the first 30 s is a hook problem: re-cut the hook cut-outs or the twist number, or move the question earlier.
- A sag in a chapter means re-check its station density (≥ 1 new layer every 3–5 s) and its evidence holds. Ahri trims
  repetition.

## 9. Guardrails (strategy §9)

- On-screen facts only from verified sources; opinion is labelled as personal ("opini = pribadi").
- "Diduga" before a verdict. Education, not financial advice.
- No realistic synthetic footage of real people or events.
- Never mention that Claude or AI made the video.
- Uploads, links and disclosures are Ikhsan's clicks.

==================================================
## FILE: .claude/skills/studio-global/references/standar-kasta-tinggi.md
==================================================
# Standar Kasta Tinggi: fixed DNA, fresh skin (PROPOSAL v1, 2026-11-15, waiting for Ikhsan's OK)

Ikhsan, 2026-11-15, after two hits (Indo vs AS 12:07, AI Bubble 14:40): "aku mau sesuatu yang lebih kreatif lagi … tiap
judul video tetap ada ciri khas kita … tapi visual motionnya selalu fresh dan otentik, documentary research motion
kelas dunia." His own techniques to keep: **intro zoom berbaris + blur** and **artikel SS perspektif + stabilo**.

This file is the proposed house style. A style guide is Ikhsan's decision (CLAUDE.md law 11): until he says OK it is a
proposal; after his OK, fold the G0 card (§5) into `aset/_template-longform` and mark this file approved.

Sources: `resep-indo-vs-as.md`, `aset/ai-bubble-dompet/STATE.md`, the ledger, `motion-taste/references/webgl-showcase-craft.md`
(43 Codrops-class showcases), video-9 rigs (Future ft. Drake) and the Drake bio reference
(`my-ref/_eye/WhatsApp Video 2026-10-29 at 20.47.53 (1)/breakdown.md`).

## 0. The idea in one line
**Same grammar, new sentence.** A viewer recognises the channel within 3 seconds (the grammar never changes), and
never sees the same sentence twice (every film's headline images are new).

| Layer | Share of screen time (target) | Changes per film? |
|---|---|---|
| L1 Channel signatures | ≈ 40 % | the core never; one variable axis per signature does |
| L2 The film's own metaphor-physics | ≈ 40 % | always new, from the film's theme |
| L3 Fresh techniques from the menu | ≈ 20 % | ≥ 1 never-seen technique per film, rotated |

## 1. Why the two hits worked
| Evidence | Rule kept |
|---|---|
| RNC "Satu Baris": "i love it well done" | hook = one depth row, blur → sharp, lime door |
| Peta "i love it", Bab 1 "jossss" | stations on one depth row + a spine object (balance, split-flap, Peta Jalur) |
| "artikel full layar … perspektif miring … stabilo" | evidence takes the frame, lime stroke on the spoken word |
| "Gelembung pecah" test: "gilakkkk cakeppppp" | the theme becomes an object with physics (metaphor-as-physics) |
| Garis Retak (Bab 3 "gasss"), Bab 4/Puncak approved | each chapter adds its own metaphor device (crack, frost, swinging tag, dead fibres) |
| Portal QR → "jangan kode qr lagi … kreatif lagi" → Tembus Selaput | chapter joins are physical events, and their form must not repeat across films |
| "jadul, generik", "kertas lagi", "PPT" | no projector/sepia/paper worlds, no flat cards, no static > 4 s |

Measured DNA of both masters: §6.

## 2. L1: channel signatures (fixed core + one variable axis each)
Every signature has a **core** (what makes it ours: never changes) and **axes** (what a film may change: pick one per
film, write it on the G0 card).

### S1 Satu Baris (his: intro zoom berbaris + blur)
- Core: one row in depth, one item in focus at a time, blur grows with distance from the focus plane, items alternate
  sides, the camera pulls back between locks and never stops in a hold.
- Axes: row **material** (photos, real objects, documents, UI screens) · row **path** (straight, racing-line curve that
  banks into the turn, helix around the camera, vertical fall through layers, along a map route) · the **door** at the
  end (RNC: lime flood; a film may use its own metaphor as the door) · the **focus device** (lens §3a).
- Where: the EP hook, every chapter's opener, list beats ("tiga hal").

### S2 Bukti Stabilo (his: artikel SS perspektif + stabilo)
- Core: the page takes the frame on a tilted plane, the world drops ~90 % dark behind it, a lime stroke lands on the
  narrator's word, readable hold ≥ 2.5 s, source tab on the page.
- Axes: how the stroke is made (§3b) · how the camera reads (static tilt, rail along the line) · what happens after
  (whip off, the phrase lifts off as type, luma wipe into the next station, tone-layer lift onto the data card) ·
  how many sources (one page, a fanned stack, a sphere of sources that flattens one into focus).
- 1–2 per chapter, never every article.

### S3 Palette and grade
Ink / ivory / one lime accent (#C8F53C; accent text on light #4B6800), neon ≈ 1 %. People and places get the
documentary treatment (neutral grade, 12 fps gate weave 1–2 px, clipped grain, halation). Hits from `tx/` keep only
the accent hue band.

### S4 Station row + spine object
Every idea is a station on one row; next stations' tags glow ahead (α .15); each film has one spine object that states
its structure (balance, split-flap, Peta Jalur). Axis: the spine object is always new and comes from the theme.

### S5 Chapter portal
Core: every chapter join is one physical event (0.5–0.8 s) with its own sound, OUT of chapter N and IN of N+1 share a
seed. Axis: the form comes from the film's metaphor and is never the previous film's (QR → Tembus Selaput → …).

### S6 Physics and sound
Brand physics written before eases (ui T .45 ζ .85 · hero .55/.7 · heavy .8/.9 · playful .4/.5); snap → cushion
(85 % of travel in ~4 frames, settle ~20); every visual cause has a non-tonal sound; calm bed in chapters, driving
score in the intro only. Film-transition hits: see S8 (mandatory).

### S7 Jejak Riset (documentary research honesty, visible)
Source tab on every article and photo; labels ANALISIS REDAKSI / ILUSTRASI / PERKIRAAN where they apply; no invented
numbers; doubts shown with the lens-sweep audit. This is what "documentary research" looks like on screen: the
viewer can see where each claim comes from.

### S8 Hit Transisi Film (MANDATORY: Ikhsan 2026-11-15, "efek transisi film nya itu wajib")
Core (never dropped, in every film):
- The film-transition hits from `aset/_transisi` play through the whole video, not just the intro, each with its own
  sound. They come in through the template library (`tx/`, `tools/tx_lib.py`).
- Think Make Push packs come first.
- Use 4–5 per chapter, on whip joins and chapter joins. Never use one per station, and never repeat the previous hit
  (no spam).
- Land the hit's `peak` frame on the cut or the whip midpoint, picture and sound together.
- Hits keep only the accent hue band (S3, the `filter` per pack).
- Burn, sepia or projector stays a short hit, never the film's look ([[no-vintage-film-look]]).

Axis (the fresh part):
- **The cuts.** Both hits used the same 9 cuts from 4 packs (stk1–4 light streaks, cmc1–2 comic, ldr1 film leader,
  shD/shE shutter). Indo vs AS references hits ≈ 26 times in code, AI Bubble ≈ 45 times.
  - Every new film cuts **≥ 2 new hits**: first from the unused Think Make Push packs (grunge film transitions,
    handwriting film overlay), then the rest (cinematic overlay, dark dust, light leak, film burn as a short hit).
  - Check the folder first for packs Ikhsan has added.
  - The old 9 stay as the base, and the new ones are the film's headline hits.
- **Placement.** A hit may also be the punctuation inside a long travel (§6 point 1), not only on a join.
- **Direction.** Match the streak or wipe direction to the camera whip (mirror the clip if needed).

## 3. Upgrades of his two techniques with the new knowledge (candidates: each needs a 3-second test)

### 3a Satu Baris v2, "Baris Lensa" (the row as a real lens)
What exists: `intro/src/film.js` `rowC` + `drawAsset` (blur 84·(d − .03), soft key light, contact shadow, gate weave);
`kit.js` `onPlane` blur = |z − foc| / z · 24, already the right thin-lens shape (∝ |1/z − 1/z_f|).
Add, cheapest first:
1. **Rack focus on the word.** The focus plane moves on the VO word that names the item (0.25–0.35 s, inOutCubic),
   not on a timer; the eye trace is the focus pull.
2. **Focus breathing.** While focus travels, scale the whole frame 1–2 % (real lenses breathe); it reads as glass.
3. **Energy-conserving bokeh.** Specular points and FG motes grow with defocus and dim by 1/area (warm white, never
   lime): `defocus-dust-energy`. A mote crossing the lens on the lock gives the depth a foreground.
4. **Air between planes.** Thin fog sheets between depth planes, colour = the room's horizon colour
   (`horizon-matched-fog`), so the row shares one air.
5. **Speed ramp by integration.** Rush between items, slow-mo on the lock: rate r(t) 1 → .15 → 1, position = ∫ r dt
   (`speed-ramp-integrated`), never a jump in local time.
6. **True thin-lens DOF** (`thin-lens-accum-dof`) needs the engine change `scene.draw(lctx, t, i, K)` (proposed, not
   applied): each motion-blur subframe also samples the lens, so occlusion and bokeh shape are right.
Path axis recipes: racing-line rail (`racing-line-rail`, speed follows curvature, retimed to VO); helix = items on a
cylinder around the camera axis, camera rolls 4–6° into the turn.

### 3b Bukti Stabilo v2, "Bukti Hidup" (the evidence is alive)
What exists: `kit.js` `evidFull` (page on rotateY strips, 62° → 21° outQuint, drift −8° + 6 % push, ragged lime quad
with `multiply`, whip off).
Add:
1. **Stroke as ink, not a quad.** A pressure envelope along the stroke: a wet start blob (first 4 % wider and denser),
   steady body, dry tail (alpha breaks up in the last 15 % with seeded hash gaps); ink pools at both ends (second
   `multiply` pass, ~1.3× density); edge noise from a seeded hash; baseline wobble ≤ 1.5 px. Text stays black under it
   (`multiply` on light pages, `screen` at .5 on dark ones).
2. **A hand draws it** (`ghost-hand-phase-table`): a marker tip (or cursor) approaches 0.25 s → press (2 frames, page
   dips 0.5°) → drag for the word's duration → lift. Sound: dry felt scratch (non-tonal noise), never a squeak.
3. **The camera reads.** During the stroke the camera glides along the line (rail, brake on the last word); focus
   falls off with distance from the highlighted line (blur by page row), so the eye goes where the narrator is.
4. **Page as material.** A soft sheen band travels across the page as it turns (one softbox card, angle-driven,
   `softbox-card-studio` idea in 2D); contact shadow under the page. Digital page, never paper relief.
5. **Kutipan Lepas.** After the stroke the highlighted phrase lifts off the page as type (arrive light grey → settle
   ink, from the Drake bio ref), the page sinks back into blur, and the phrase becomes the next station's title. The
   evidence literally becomes the claim; that is the continuity a research doc needs.
6. **Exits that grow from the page:** `shadow-first-luma-wipe` into the next photo, or `tone-layer-lift` revealing the
   data card under the page.
7. **Many sources:** a fanned stack, or `sphere-gallery-flatten` (camera inside a sphere of sources, one flattens into
   focus) as a source-heavy chapter's opener.

### 3c Typography physics (video-9 rigs + Drake bio ref + motion-taste)
- **Proximity rig** (`loupe-magnet-proximity`): a visible prop is the null (stabilo tip, loupe, cursor); letters within
  R ≈ 230 px scale `ease(d, 0, R, 1.6, 1)` and are pushed out of line; letters already passed keep half the kick, so it
  stays a pure function of t. Punctuation is never kicked.
- **Escapement tick** (`beat-locked-watch-tick`): counters and clocks step `(floor(t) + pow(frac, 0.2)) · step` with a
  damped recoil, never a linear roll.
- **Arrive soft, settle ink** (Drake bio ref): a new word arrives light grey and turns ink as the VO lands it.
- **Object inside the type** (Drake bio ref): the fact object sits between two characters; the characters sweep in from
  behind it (~10 frames) and it casts a drop shadow on them.
- **Strike pendulum** (`strike-list-pendulum`): named items swing θ = A·e^(−age/τ)·sin(ω·age) when the VO names them.
- **Ghost trail + rush-hang-rush** for one chapter word per film; **curved smear** only at peak speed, ≤ 1 per chapter.
- Timing: per letter ±3 frames; container/content overlap 2–3 frames; exits 60–75 % of the entry time.

## 4. Premium checklist (per station, checked at the Studio pass)
1. **Depth:** ≥ 3 planes (FG mote/bokeh or edge element · subject · blurred BG); focus moves on a word.
2. **Light:** one key + one rim that moves with the motion; glow only on real light sources; highlights desaturate
   before the tonemap; TPDF dither on dark gradients (`agx-desat-tpdf-finish`).
3. **Material:** at least one real material per chapter (glass, metal, ink, liquid, film) lit by softboxes, not a
   flat fill.
4. **Cause → effect → sound:** every landing makes something react (ripple, crack, swing, ink spread) and makes a
   non-tonal sound.
5. **The image decides the choreography:** code transitions between stations grow out of the picture (its shadows,
   contours, tones), not a pasted curtain. This is on top of the S8 film hits, never instead of them.
6. **Never still:** no static frame > 4 s; evidence readable ≥ 2.5 s; the first layer lands on frame 1 of a station.
7. **Real assets** from Ahri/Ahpo before code-drawn props (Penutup bakso lesson).
8. **Motif lock:** ≤ 3 motifs per film; menu techniques ≤ 2 per film.

## 5. Freshness system
### G0 card (one per film, in `aset/<slug>/KARTU-GAYA.md` once approved)
```
Theme question:                 Spine object (S4):
Headline metaphor-physics (L2): 1)            2)            3)
S1 axis:   material / path / door / focus    → chosen:
S2 axis:   stroke / camera / after / sources → chosen:
S5 portal form (from the metaphor):
S8 film hits (MANDATORY): base 9 + new cuts this film (≥2, packs):
L3 new technique(s) from the menu (≥1, ≤2):
Colour script per chapter (story progress):
Cooldown check: none of the last 2 films' headline ideas or portal is a headline here
3-s tests: [ ] headline idea  [ ] new technique  [ ] S1/S2 variant
```

### Channel register (headline ideas per film: these are on cooldown)
| Film | Headline metaphor-physics | Portal | Chapter devices |
|---|---|---|---|
| Indo vs AS (2026-11-14) | Jarak = Kedalaman (140 cards), Skor Kebalik | Portal QR | balance, split-flap, lens-sweep audit, banknote slice, dot city, timeline rescale |
| AI Bubble (2026-11-15) | Gelembung pecah, harga-gelembung-objek | Tembus Selaput | Garis Retak, Embun Beku, Label Ayun, Rel Orderan, Struk Termal, Peta Jalur, Kabel Gelap, Jam Usang |
| AI kehabisan data (2026-11-16, v1 menunggu catatan) | Salinan Pudar (generasi fotokopi), Mata Mesin (ASCII token) | Garis Pindai | Sumur Huruf, Jangkar, huruf pecah jadi angka, browser robots.txt, pagar, gembok, label harga, hit hw1–3/gr1–3 |

Rule: a headline idea or portal from the last two films may come back only as a minor beat, never as a headline.
Add a row at every delivery. The machine-readable copy is `aset/_pustaka/register.json` (`pustaka.py panen <slug> --catat`),
which `pustaka.py segar` reads for the cooldown; keep the two in step.

## 6. Measured DNA of the two hits (targets for the next films)
Measured 2026-11-15 with `eye.py dna --fps 5` on the delivered masters (`aset/teknologi-indo-vs-as/build/eye_dna_v1/`,
`aset/ai-bubble-dompet/build/eye_dna_v1/`). The kiblat column comes from short-form references, so it is a direction
only. A long-form documentary should not chase 1.5-second shots.

| Metric | Indo vs AS | AI Bubble | Kiblat | Reading |
|---|---|---|---|---|
| Shot median | 3.4 s | 3.9 s | 1.5 s | fine for long-form |
| Uncut spans > 15 s (share of runtime) | 18 (55 %) | 19 (55 %) | — | **main lever**: longest 45 s / 43 s |
| Colour fields / ΔE between shots | 6 / 21.6 | 7 / **7.1** | 3 / — | AI Bubble reads monotone |
| L median / contrast | 3.4 / 44.0 | 3.1 / **27.9** | — / 49 | dark room = brand; contrast fell |
| Mud frames | 50 % | 60 % | 22 % | the dark room hit anyway, so no target |
| Neon frames / halo | 7 % / 0.26 % | 6 % / 0.22 % | 1 % | halo is tiny; likely the lime slabs (not checked per frame) |
| Burst / hold | 11 / 61 % | 13 / 61 % | 37 / 26 % | **lever**: few snaps between holds |
| Camera alive on holds | 90 % | 95 % | — | keep |
| Cuts on an audio onset | 45 % | 60 % | — | raise |

What the numbers say (signals, not verdicts: both films were hits):
1. **The camera never stops, but the picture rarely punctuates.** More than half of each film sits in uncut travels
   longer than 15 s. The camera is alive (90–95 %), yet the eye gets no new "sentence" for 15–45 s. This is the most
   likely source of "penonton mulai bosan". The fix is punctuation inside the travel, not shorter evidence holds: a
   rack focus on the VO word (3a), a rush-hang-rush (L3), a hit, a cut-in to a detail, or a tone-layer lift.
2. **Snaps are rare.** Burst is 11–13 %, against the house rule of at least 20 % ([[motion-tempo-fast]]). Add short
   whips and snap-to-hold moves between stations, and keep the holds readable.
3. **AI Bubble lost colour movement.** ΔE 7.1 against 21.6, and contrast 27.9 against 44: one dark-green room for 14
   minutes. Indo vs AS moved more because of its light-world beats (question planes, white paper, lime slabs). Each
   chapter needs a colour-script turn (`story-progress-colour-script`) inside the one-accent rule.
4. **Leave the dark room and the lime slabs alone.** Mud and neon read far from the kiblat, but this world is the
   channel's signature and both hits live in it. Win contrast inside the dark instead: an ivory key on the object,
   contact shadows, a lit page.

**Targets for the next film** (checked with `eye.py dna` on the v1 master, and on the 3-second tests where it applies):

| Metric | Target |
|---|---|
| Uncut span | ≤ 15 s, or a punctuation event (S8 film hit, focus rack, cut-in, tone lift) at least every 8 s inside it |
| Burst | ≥ 20 % |
| Hold | ≤ 55 % |
| ΔE between shots | ≥ 18 |
| Colour script | ≥ 1 light-world or temperature turn per chapter |
| Contrast | ≥ 40 |
| Cuts on an audio onset | ≥ 60 % |
| Camera alive | ≥ 90 % |
| Halo | ≤ 0.3 % |
| Shot median | 2.5–3.5 s |

Lime slabs may keep the neon-frame share above the kiblat.

## 7. Next step (proposal)
A **standard test reel**: 3-second Studio passes of Baris Lensa (3a 1–5), Bukti Hidup (3b 1–5) and one L3 technique,
judged by Ikhsan in Studio before any render. After his verdicts: ledger `verdict`, fold the G0 card and the kit
upgrades into `aset/_template-longform`, mark this file approved.

## 8. New bar: "SAKLAR atau TANGGA?" (AGI film, 2026-11-17, APPROVED as the standard)
Ikhsan at the Studio check: "KERENNN BANGETTT PARAHHHH, PENINGKATAN LUAR BIASA DARI VIDEO VIDEO SEBELUMNYAA… WELL DONE",
then "CATAT BUAT ACUAN KEDEPANNYA… STANDARDNYA MAKIN NAIK TERUSS". Every long-form from now on starts from these
defaults (ledger ids in brackets, all `proven`):
1. **Photos are the world, not plates** [latar-foto-penuh-dok]: full-bleed cover-crop with a focal point, documentary
   grade (desaturated, never sepia), dark + vignette + grain, slow push + camera parallax, 0.45–0.5 s crossfade, a dark
   scrim on the text side, ivory ink on dark stations. Only evidence (articles, charts, posts) stays a readable card.
   A photo in a box with a border = "kayak PPT" = rejected.
2. **The theme is acted out literally** [saklar-klik-tangga-naik]: when the VO says the metaphor, the picture does it
   (lamp lights on "Klik"; camera climbs one step per beat). Title + plain-words subtitle held ≥ 2 s.
3. **The portal is born from the theme, labels first** [portal-anak-tangga]: OUT .95 s / IN .72 s, the next part's
   label readable (lime mono BAB, big number, italic subtitle); no key content inside those windows.
4. **Narration for laypeople and elders** [narasi-ramah-awam]: chatting with a friend, professional; say who each
   person is, no jargon, one analogy per hard idea. Clear lines give the visuals something literal to show.
5. **Pipeline lessons**: dry-pass every frame of new chapters before a long render (`scratchpad/dry.py`-style, 0 bad);
   on this laptop render with `GTT_MAX_MB=5600` (other apps hold ~3 GB GTT; 3500 sends everything to CPU).
**Stairs retired (Ikhsan 2026-11-17: "kedepannya jangan tangga-tangga lagi… lebih kreatif, tetep keren, cocok sama
narasinya").** Points 2 and 3 are principles, not motifs: the stair climb, the saklar lamp and the Anak Tangga portal
belong to this film only and are never reused. Each film invents its own metaphor and portal from its own theme and
narration. Point 4 (layperson VO) is confirmed: "narasi yang ramah awam jujur lebih oke".
The next film must match this bar and still bring its own ★ idea (§5 freshness, pustaka cooldown).

## 9. Standar Baru: "DATA DI CLOUD, BUTUH AIR LAUT?" (Batam SWRO, 2026-11-19, APPROVED — Ikhsan)
Ikhsan setelah meninjau revisi Studio (`8800`–`8807`): *"mantabbbb, catat ya ke memori kalau selanjutnya video selanjutnya punya standard seperti ini"*.
Semua film panjang berikutnya mewarisi peningkatan berikut di atas §8:

1. **Judul & teks intro harus langsung deskriptif, bukan teka-teki abstrak:** hindari slogan samar yang membingungkan penonton. Gunakan pola sebab–akibat yang jelas (`"DATA DI CLOUD, / BUTUH AIR LAUT?"`), dan jika menyebut konsep populer (*cloud* / *awan*), tampilkan keduanya (`"CLOUD / AWAN"`) walau VO mengucap `"awan"`.
2. **Stabilo artikel rapi, tanpa coretan garis acak:** pada kartu bukti (`evid`, `evidFull`, intro), sorot kata/frasa inti judul berita dengan **stabilo blok bersih** (`multiply` pada artikel terang, `screen` lembut pada artikel gelap) tepat mengikuti kotak teks judul — jangan menggambar garis/oval coretan melintang di atas gambar.
3. **Peta nyata beresolusi tinggi + kamera drone 3D perspektif (`mapgl.js`-style):** dilarang menggambar poligon pulau kasar buatan tangan (`20-vertex blob`). Untuk setiap segmen peta geografi (kota, selat, kabel laut, waduk, pipa), gunakan citra satelit/topografi nyata bebas watermark (**Sentinel-2 Cloudless EOX CC BY 4.0** atau raster Ahpo/OSM ber-atribusi resmi) yang diproyeksikan di atas bidang 3D WebGL2 perspektif miring dengan graticule halus, efek kabut atmosfer horizon, dan pin GPS presisi beserta animasi rute 3D.
4. **Aset realistis & mekanik presisi (nol bentuk kartun/klise):** awan digantikan foto langit editorial full-bleed (`cloud_sky_editorial`), kipas/mesin digambar sebagai komponen teknik akurat (turbin aksial 9-bilah airfoil asimetris, baut hex, shroud, efek sapuan putaran cepat saat aktif + lock panas saat mati), bukan kelopak/ikon sederhana.
5. **Nol neon / AI-slop (`strokeStyle = LIME` di kotak/pill gelap HARAM):** hindari segala bingkai tipis menyala hijau/neon mengelilingi kotak hitam atau pill badge teks hijau (tanda generik AI). Gunakan tata letak **editorial dokumenter matte**: bidang gelap solid (`#0E1114`), hairline netral (`rgba(241,239,230,0.18)`), blok aksen `#C8F53C` padat dengan **tinta gelap `#11120E`**, serta grading film kontras tinggi (`vignette` & `keylight`).
6. **Portal transisi antar-bab modern & bertema, bukan rahang/pintu datar:** rancang portal bertema yang benar-benar terasa sinematik & 3D (*Lensa Iris Tekanan & Meniskus Air* / 6-blade optical aperture dive yang memutar menutup lalu kamera menembus bukaan tengah). Rahang datar lama dan portal film sebelumnya tetap dipensiunkan (satu portal orisinal per film).
7. **Outro (`penutup`) HANYA merekomendasikan video yang SUDAH selesai & diunggah (`ahyu-unggah.jsonl`), bukan konsep masa depan:** wajib memakai thumbnail resmi buatan Ahpo yang sudah terbit dan selaras dengan VO penutup agar tautan End Screen YouTube 100% akurat.
8. **Studio lengkap sebelum review:** jalankan `studio_meta.py` (Subtitle, Chapter, Keyframe, SFX) pada seluruh bab kit agar Ikhsan dapat meninjau timeline secara utuh di Motion Studio (`8800`–`8807`) sebelum izin full render diberikan.

## 10. Standar Baru: Paket Elemen Season 2 di Dalam DNA Khas Channel (2026-11-20, APPROVED — Ikhsan)
Setelah melihat demo `aset/demo-style-season2/out/season2_lookbook_v1.mp4` (`eye.py sense --flow`: **skor rasa 88/100**, burst `34%`, hold `32%`, ΔE `64.6`, 0% boomy), Ikhsan memutuskan: *"tetap style khas nya samain saja deh, tapi semua elemen season 2 diterapkan saja ke video video selanjutnya"*.

Artinya untuk semua video long-form berikutnya:
1. **DNA khas channel tetap dikunci (tidak rebrand total):** ruang gelap RNC `#0B0C09` + gading `#F1EFE6` + aksen lime `#C8F53C` (dengan selingan bab/momen terang `theme(true)` `#E7E4D8` supaya ΔE tinggi & tidak monoton), tipografi khas (`League Gothic` / `Fraunces` / `Space Mono`), Intro RNC, `evidFull` stabilo presisi, latar foto dokumenter full-bleed, hit `tx/` wajib, portal orisinal per film, dan Penutup `SUBSCRIBE` + kartu rekomendasi terbit.
2. **Wajib menerapkan elemen Season 2 (`import { … } from './pustaka/season2.js'`) di dalam setiap film baru** (otomatis ikut tersalin lewat `new_film.sh` / `pustaka.py pakai`), dengan default palet RNC (`#0B0C09 / #E7E4D8 / #F1EFE6 / #C8F53C`) dan tetap mengikuti *motif lock* (pilih **2–4 elemen Season 2** yang paling menyatu dengan cerita tiap film, bukan menumpuk semuanya dalam 1 bab):
   - **Dinamika Editorial:** `stripAccordion` (foto terbelah 4 strip geser di ketukan VO), `valueFlip` (flip kontras gelap ↔ lime ↔ terang di jangkar tetap + garis 12 fps *on-twos*), `renderLumaSeam` (WebGL2 *Shadow-First Luma + Ink Seam Wipe* antar foto/adegan).
   - **UI Hidup & Bukti v2:** `wordToSearchUI` (kata berubah jadi *search bar* + kursor klik & ketik live), `kineticBento` (3 panel bento Apple Spring yang membesar/menyusut proporsional saat aktif), `kutipanLepas` (frasa kunci terangkat dari halaman artikel jadi tipografi hero).
   - **Fisika & 3D WebGL2 Nyata:** `render3DStudioBench` (objek 3D raymarched + pantulan *softbox* + pindai *Radiograph X-Ray Blueprint* + *True Dolly Zoom*), `gravityBake` / `gravityBlocks` (simulasi gravitasi 120 Hz deterministik agar perbandingan skala punya berat fisik + camera kick), `renderFoldWorld` (transisi gulungan silinder 3D).
   - **Transformasi Generatif:** `dotMorphBuild` / `dotMorph` (*Two-Wave Dot Morph* foto asli terurai jadi piksel → grafik batang), `kineticRing3D` (cincin teks 3D miring), `slitScanText` (12-slice *Slit-Scan Time Displacement*), `metaballMerge` (*Liquid Metaball Merge*).
3. **Naikkan ritme & tanda baca visual:** jadikan elemen Season 2 di atas sebagai pemecah kejenuhan untuk mengejar target §6 (`burst ≥ 20%`, tanda baca visual tiap `≤ 8 s`, `ΔE ≥ 18`, tidak ada *uncut span* datar > 15 detik), tanpa mengorbankan keterbacaan bukti (`hold ≥ 2.5 s`) dan tanpa memunculkan AI-slop/neon.



==================================================
## FILE: .claude/skills/studio-global/references/resep-indo-vs-as.md
==================================================
# Resep "Teknologi Indonesia vs AS" (2026-11-14) — the reference long-form

Master `aset/teknologi-indo-vs-as/out/indo-vs-as_v1.mp4` (12:07.67, 1920×1080 30 fps, −14 LUFS), captions
`build/captions_full.srt` (224 cues). Ikhsan: "okeemantab … kesuksesan terbesar kita". Full history in its `STATE.md`.
Learn the structure and the decisions; a new film keeps the grammar and invents its own theme, devices and stations.

## Why it worked (his words → the rule)
| His words | Rule now in the template |
|---|---|
| "i love it well done" (RNC v2 depth row) | Hook = one depth row, zoom-back, blur → sharp sweeps, lime door |
| "jadul, generik" (v1 film gate) | no burn / projector / sepia / paper |
| "i love it" (Peta) | the theme device (balance) + split-flap + the method rule, all on one camera row |
| Vox + documentary, "jangan PPT" | stations on a depth row, documentary grade on photos, evidence held ≥ 2 s |
| "kayak mau balapan" (score in the chapters) | driving score only in the intro; calm stock bed in the chapters |
| _transisi: TMP first, no spam, not jadul | `tx/` hit library, 4–5 per chapter on whip joins, each hit with its own sound |
| "jossss ilove it well done" (Bab 1) | Jarak = Kedalaman as the chapter's spatial hero |
| "artikel full layar … perspektif miring … stabilo" | `evidFull`: 6 pages across the film |
| "elemen klik subscribe" | cursor → SUBSCRIBED ✓ lime + ripple → bell swings (silent) |
| "transisi antar bab … mulus kan?" | Portal QR at every chapter join, with its own sound |

## Chapters (station tags in order; via = the camera move into the station)
- **Intro** 36.2 s (VO 01): EP hook = Dokumen resmi AMERIKA · Daftar yang MENGGANJAL · STIKER QR di gerobak bakso →
  twist "Padahal paten kita… 140×" → Kok BISA? / Siapa yang MENCIPTA? / Siapa yang CUMA MEMAKAI? → sources
  (WIPO, Bank Dunia, OECD, Bank Indonesia) → "Indonesia vs Amerika. PEMAKAI ATAU PENCIPTA?". Score `ivs_score_intro.mp3` +0.30 s.
- **Bab Peta** 40.7 s (VO 03): 3 stations. A balance (phone drops on PEMAKAI; ghosts RESEP/PABRIK/PATEN) ·
  split-flap rows 01–03 + row 04 flips to lime "¿¿" · quote "tertinggal sekian puluh tahun" → METODE HITUNG: TIDAK
  DITEMUKAN, struck → HANYA ANGKA TERUKUR (lime TERUKUR).
- **Bab 1** 181.6 s (VO 04), patents and research: LAB · HAK · 11:00 · **1.931 vs 270.295 (Jarak = Kedalaman, 140 cards)** ·
  Rp10.000 · ×4 · 1 JUTA · Rp12 T · ÷ · #55 · JALAN. Hits stk2, cmc2, shE, stk4, stk1. Full-frame: CNBC (nol),
  Merdeka (Rp8 → Rp12).
- **Bab 2** 175.8 s (VO 05), hardware/digital: KUIS · HP · RUMAH · 1 GB · LUCU · GUDANG · 5.427 · AI · $285,9 · 23× · 59 ·
  CHIP · CHIPS · 70 M · KENOP · 1 GW · SATRIA-1 · FLORIDA · JALAN. Hits stk1, cmc1, stk3, shD, ldr1. Full-frame: Medcom.
- **Bab 3** 130.6 s (VO 06), people and skills: US$119 · KUE · 364 (PISA) · LEVEL 2 · 17 · SKOR. Hits cmc1, stk3, shD, stk2.
  Full-frame: Kompas (seratus), Jakarta Globe (48th).
- **Puncak** 114.1 s (VO 07), the twist: Skor Kebalik board flips to PEMBAYARAN DIGITAL · 595 vs 476 · QR (stickers
  collapse into one code) · WARUNG · GPN route · 2026 trade agreement · ×140 vs QRIS/GPN → "ATURAN MAIN." "KITA PERNAH
  MENCIPTA" "TEPUK DADA." Hits stk4, cmc1, shD, stk3, shE. Full-frame: Jakarta Post (QRIS trade barrier).
- **Penutup** 48.7 s (VO 08): HULU · 4 · KOMEN · QR · subscribe. Hits shD, stk1, ldr1.

## Open doubts at delivery (unresolved, for the next film to avoid)
- shD's flash is red-orange, off the palette: pick hits whose colour stays inside the palette.
- Some Bab 2 stations look sparse in their first ~1.5 s: the first layer should land on frame 1 of a station.
- A dense dot field (5.427 dots) reads as a grey block: use fewer, larger marks or a counter.
- Penutup props drawn in code (bakso cart) read weaker than a real photo: ask Ahri/Ahpo for the photo early.
- Licences: the shutter hit is a paid product (reference only); 3 hits are doubtful re-uploads. Swap them before a
  monetised upload.

## Production facts
- Ahri: NARASI + kutipan/grafik/stok-situs. Ahpo's job ran > 30 min and was stopped → chapter objects built in code.
- 5 kit chapters were built in parallel by forks using the same kit and rules; the Studio ports were 8772–8779.
- Render: 3.5 h. systemd-oomd killed the VS Code scope twice → `render_safe.sh`. Draw many primitives as one path
  inside `onPlane`.

==================================================
## FILE: .claude/skills/motion-taste/SKILL.md
==================================================
---
name: motion-taste
description: The motion designer's formulas and taste — turn a loose concept into a measurable look (formula rasa), pick the combination recipe (clean tech, hype/brutal, cinematic, character explainer, soft, data, luxury) with its fps, shutter, lens and eases, plan the colour script, type hierarchy (double-triple, 2 families, 70/30), eye trace, 2.5D camera, no-template transitions, finishing, and studio tricks (smear frames, 1-frame impact, metaball, slit-scan, tittle bounce, echo stacking, speed-reactive optics, kinetic wrapping), plus a dictionary from Indonesian reactions to fixes. Use it before any storyboard or motion code, when choosing palette, fonts, fps, eases, camera or transitions, when the user only gives a concept, and whenever work feels "neon sampah", "kaku", "template", "asal jadi", "font jelek", "konsep tidak menyatu", "kurang nampol" or "kok referensi lebih enak dilihat" — even if they never say "taste". Pair it with motion-eye, which measures these formulas.
---

# Motion taste

The user explains a concept; you direct it. That means making the decisions a senior motion designer makes before touching a keyframe, writing them as numbers, and checking them with your eyes (`motion-eye`). Effects are a menu, never a checklist.

## Why this exists
Video-3 was built with every arsenal technique (domain warp, velocity squash, rack focus, recompile glyphs, three fonts, six accent colours) and the user called it "neon sampah, font jelek, asal jadi, konsepnya tidak menyatu". Measured against the reference it lost on exactly the things this skill fixes: one dark colour field for 35 s (reference: 8 fields, ΔE 25 between shots), value contrast Δ24 (reference Δ67), 88 % of frames muddy, one visual change every 5.4 s (reference 1.85 s), type hierarchy failing in 6 of 8 paused frames under the strict first rule. Video-2, built with a tight look and a world, hit the reference's formula (SKOR RASA 100 vs 68; against Ikhsan's kiblat of 14 liked videos: 88 vs 72; against kiblat v2 of 41: 88 vs 60). The difference was formula, not effort. Case file: `references/case-video3.md`.

## The laws (apply without being asked)
1. **Poster first.** Any paused frame must work as a still design. Make 3–4 styleframes (static, real fonts, real palette) before animating, and run `eye.py poster` on them; each ≥ 70. If the still is ugly, motion will not save it.
2. **One idea, one world.** One sentence of idea, one metaphor that generates the layout, one medium named concretely (paper cut-out, voxel set, risograph print, glass UI, film still…). Every element on screen belongs to that world; props that don't are cut.
3. **Colour script before colour.** Plan the background field and value of every section (hook / setup / turn / punchline / CTA). Sections change field (ΔE ≥ 25 at section turns, value range ≥ 40 L across the film). Per frame: max 3 colours — background, type, one accent; tints and shades of one hue count as one colour.
4. **Hierarchy you can see from across the room.** Hero type ≥ 3× the supporting type (double-triple rule; 6–8× is normal for a hook). Max 2 families. 70 % of words (connectors) enter simply and fast; 30 % (keywords) get the treatment.
5. **One star at a time.** In any moment one element moves big; the rest hold or drift. The next element appears where the eye lands, or a visual handoff carries the eye there. Hero information never just fades out: it hands its shape to the next element (shared transformation); only small connectors may fade.
6. **Motif discipline.** Pick 2–3 signature techniques (one hero transition, one entrance family, one texture) and repeat them. Never ten transitions in fifteen seconds. Using "all of supermotion" is a failure mode, not a goal. Visible studio tricks (1-frame impact, metaball, slit-scan, echo stacking, kinetic wrapping) each count as one of those signatures. Before any preview, kill your darlings: delete every extra whose removal makes the message stronger.
7. **Physics, not timers.** Snap then cushion (85 % of travel in ~4 frames, settle over ~20), overlap 2–3 frames between container and content, exits 60–75 % of entry time, the camera never dies on a hold. Invisible craft rides on every fast move: smear at peak speed, optics (CA/lens) only while fast, tittles and counters that settle late (`references/studio-tricks.md`). Each film has its own brand physics — one T/ζ set per class (ui, hero, heavy, playful) from which every move is derived (`references/enterprise-motion.md`).
8. **Look, feel, name, fix.** At every gate run motion-eye, open the pictures, write what you feel in one line ("dark mud, no field change, hero too small"), then fix the cause. Never ship a render you have not looked at.
9. **Cause and effect.** No effect without a trigger in the frame; every effect is a reaction. A fall hits the floor → the letter squashes, the floor bends, the camera shakes 3 frames, a spark leaves the contact point. A shake needs an impact, a glow needs a light, a blur needs speed, a sound needs an event. Derive reactions from the cause's own function (contact from `bounce()`, speed from `pose(t ± h)`).
10. **Contrast of state.** If everything is fast, nothing is fast; if everything glows, nothing shines. Hold or slow down before a burst (the slingshot pulled back, silence before the hit); drain the scene to black/grey before the accent that must slap.
11. **Attention budget.** 100 % of attention per second: busy type (≈ 80 %) gets a calm background and light (≈ 20 %); a busy background or light move (80 %) gets still, solid type as the anchor. Light, air and these three laws: `references/light-atmosphere.md`.

## Workflow with gates
| gate | what you make | how you check it | show the user? |
|---|---|---|---|
| G0 formula | formula rasa (`references/formula-rasa.md`): feeling, concept contrast, recipe, measurable targets, motif lock | targets taken from `eye.py dna` of the reference when there is one | yes, with 2–3 directions when the brief is open |
| G1 styleframes | colour script strip + 3–4 key frames as stills | `eye.py poster` ≥ 70 each; colour script ΔE/L range on target | yes — cheapest moment to change direction |
| G1b motion test | one phrase (2–3 s) animated to final quality: look, pacing, camera | `eye.py sense`; `eye.py onion` on its hero move | yes, with the styleframes — stills can't show energy |
| G2 animatic | timing only: holds, cuts on VO phrases, camera path blocked (rough cuts, linear slides, no effects) | `eye.py dna` → shot median, burst/hold, colour fields vs target; read every line aloud — out of breath = too short | no (internal) |
| G3 spacing | eases, overlap, stagger, camera drift | `eye.py curve` for chosen eases; `eye.py onion` on every hero move | no |
| G4 hook preview | first 20–25 s rendered | `eye.py review --ref` ≥ 80 and every ⚑ answered | yes |
| G5 full | everything | `eye.py review --ref`, `motion-qa-review` | yes |

## The technique ledger (what we already know works — and what we already know doesn't)
`references/technique-ledger.jsonl` (view: `technique-ledger.md`) holds one entry per technique: source, the films that used it, what was measured and Ikhsan's verdict. Status from strongest: proven · kiblat · experimental · retired · avoid.
- **G0:** `python -I scripts/ledger.py menu --recipe <recipe> [--kind transition] [-q word]` — choose the motif lock from the top of the menu; reusing a retired/avoid technique needs a "sengaja, karena …".
- **After Ikhsan's notes on a film:** `ledger.py verdict <id> --film video-N --verdict liked|rejected|mixed --note "his words"` for each visible technique he reacted to (liked → proven, rejected → retired). New technique built for a film: `ledger.py add …` with `--film --where --evidence`.
- Verdicts are his words only; measured evidence goes in `evidence`. Never upgrade a technique on a guess.

## Choosing the recipe (detail in `references/recipes.md`)
| brief sounds like | recipe | fps / shutter | lens | signature eases |
|---|---|---|---|---|
| SaaS, ERP, LIMS, B2B product, "modern", "clean" | Clean tech / kinetic grid | 60 (UI) or 30, 180° | 85–135 mm (flat, architectural) | `ae:out=0.1,in=85` slides, `outQuint` 0.4–0.6 s |
| TikTok hook, drop, Gen Z promo, "hype", "nendang" | Brutal / hype | 30 with key layers on 12 (posterize), 90° | 15–24 mm wide | `expo:16` snaps, hold keys, steps:12 |
| story, founder, emotional, brand film, "cinematic" | Cinematic / editorial | 24, 180° | 35–50 mm + DOF | `snap` cushions 0.8–1.4 s, spring ζ 0.8–1 |
| explainer with a hero character / set | Character explainer (video-2) | 30, 180° | 24–35 mm | spring ζ 0.6–0.7 pops, `inOutCubic` travel |
| lifestyle, food, wellness, calm education | Soft aesthetic | 24 or 30, 180–270° | 50 mm | `outSine`/`inOutSine` 0.8–1.5 s drifts |
| numbers, reports, results | Data / infographic | 30 or 60, 180° | 50–85 mm | `outQuart` counters, 2–4 f stagger |
| premium, luxury, "mewah", "elegan" | Luxury | 24, 180° | 85 mm | `inOutQuint` 1–1.5 s, tracking-in |
| art, festival, music visual, "eksperimental", "avant-garde", "yang nggak bisa ditiru" | Experimental / generative (controlled chaos, process-first) | 30 or stepped 12–15, 90–180° | any; often flat or extreme | rule-driven systems, steep or broken curves, alien physics (`experimental-motion.md`) |

## How to talk about taste
- Never "modern / premium / keren" alone: name the medium, the palette in hex, the type pair, the motif and the numbers.
- When the user reacts with a feeling, translate it with `references/feedback-and-tells.md`, say in one line what changes, change only that, and show the measured before/after.
- When a measured tell fires (dark mode + neon accents, mud, flat rhythm, tiny type in empty space), either fix it or answer "sengaja, karena …".

## References
- `references/formula-rasa.md` — writing the film's formula: feeling, concept contrast, targets, colour script, motif lock; template + worked example.
- `references/recipes.md` — the combination recipes: when to use, fps/shutter, lens, eases, durations, type, palette, layout, camera, transitions, texture, pitfalls, engine knobs.
- `references/timing-fps.md` — fps and shutter decisions, the 30-frame anatomy, durations, holds, stagger, overlap, VO sync, cut rates per genre.
- `references/type-rules.md` — size ratios and pixel targets per format, tracking/leading numbers, pairings that are free to use, roles and treatments, what makes type look cheap.
- `references/eye-camera-space.md` — eye trace and handoff, 2.5D depth, camera rig, lens → fov table for the engine, continuous drift, dolly-through, dutch, match-cut acceleration, spatial continuity.
- `references/transitions.md` — transition grammar and no-template transitions with frame recipes.
- `references/studio-tricks.md` — the studio "dapur rahasia": smear frames, 1-frame impact (invert/outline, flash safety), metaball/liquid merge, slit-scan time displacement, tittle bounce and counter lag, echo stacking, speed-reactive optics, kinetic wrapping; invisible craft vs visible signatures, fit per recipe, engine sketches and how to check each.
- `references/colour-finish.md` — colour script, 3-colour rule, neon budget, grade and compositing numbers.
- `references/feedback-and-tells.md` — Indonesian reactions → concrete changes; measured template tells with "sah bila" and fixes.
- `references/case-video3.md` — the measured failure and the re-direction, as a worked lesson.
- `references/kiblat-ikhsan.md` — Ikhsan's kiblat: the measured + seen DNA of the videos he loves (`my-ref/`), signature vs free traits, the default formula when a brief has no reference. Read it at G0 of every film.
- `references/technique-ledger.md` (+ `.jsonl`, `scripts/ledger.py`) — every technique learned, ranked by proof, with Ikhsan's verdicts; the G0 menu.
- `references/experimental-motion.md` — the opposite pole: process-first "mad scientist" motion (controlled chaos), four concept methods (misuse the tool, rule-based chaos, analog resampling, synesthesia), slit-scan, reaction-diffusion, pixel sorting, micro-UI density, alien physics, the bake rule for stateful effects, daily sketches — and when NOT to use it with Ikhsan's kiblat.
- `references/enterprise-motion.md` — Apple / Spotify / Google motion philosophies mapped onto our engine, programmatic patterns (one controller per beat, auto-fit type rig, inertial bounce), brand physics, linear-float light, optical alignment, and how principals think (physical metaphor, extreme constraints, cross-pollination, kill your darlings).
- `references/light-atmosphere.md` — why vector type looks like a sticker: exponential glow (on lights, not type), rim light that moves with the motion, gobo shadows, refractive glass, chromatic edge blur, velocity turbulence, halftone/dither; the laws of cause and effect, contrast of state and attention budget, with engine recipes and the kiblat filter.
- `references/webgl-showcase-craft.md` — what 43 Codrops-class WebGL/DOM showcases (studied 2026-11-15, mirrors + per-group NOTES in `motion-docs/13-codrops-showcase/`) have that our films lack: material and light, cause and effect, real data in space, transformation. The measured offscreen-WebGL2 → Canvas 2D bridge (`makeGL`), the rules for turning interaction into an authored path, a technique menu per group with source, licence and recipe, and the kiblat filter. Ledger tag `codrops-2026-11`. Read it when a film needs its "new technique" (memory: new-technique-every-video).

==================================================
## FILE: .claude/skills/motion-taste/references/kiblat-ikhsan.md
==================================================
# Kiblat Ikhsan — the taste DNA of the videos he loves

`my-ref/` holds the videos Ikhsan chose because he loves their DNA: the feel, the SFX, the pleasure of watching, the motion, the typography, the elements, the movement and the angles ("mantab, profesional, kreatif — ini kiblatmu"). They are the compass, not the limit: every film stays original (concept, world, palette, copy, characters), but the craft and the rasa are measured against this kiblat.

## How to use it
1. No specific reference in the brief → the kiblat IS the reference. Targets come from `my-ref/_eye/kiblat/kiblat.json` (medians of every liked video); review renders with `eye.py review <render> --ref my-ref/_eye/kiblat/kiblat.json`.
2. A specific reference in the brief → measure it (`eye.py dna`), and use the kiblat for everything the reference doesn't decide.
3. SIGNATURE traits (consistent across the kiblat) are kept unless the concept clearly needs otherwise — say why. FREE traits are decided per concept, and the kiblat now has two pillars (below): pick the pillar first, then read the free ranges from it.
4. New liked videos go into `my-ref/`; run `eye.py dna <video> --autocrop` for each (a screen recording: `--crop` the canvas), `eye.py kiblat my-ref` again, then `replay.py`; update this file. Byte-identical duplicates go to `my-ref/_duplikat/` so no video is counted twice.
5. Re-judging a kiblat member: pass its crop (`--crop` from its `dna.json` → `sig.crop`), or `review`/`dna` re-cache its DNA uncropped and the next kiblat rebuild uses the wrong numbers.

(The measured DNA and the qualitative reading follow below; they are rebuilt whenever `my-ref/` changes. Version 1, 14 videos, is archived in `my-ref/_eye/kiblat/_arsip_v1_14ref/`.)

## Version history
- **v1 (2026-10-29, afternoon)** — 14 videos, 357 s: mostly premium product/UI promos on light fields.
- **v2 (2026-10-29, evening)** — 41 videos, ≈ 1010 s. Ikhsan added 27 more (28 sent, one was a byte-identical duplicate of 15.10.18 (1)). The new batch is faster and adds a second pillar: editorial collage / music-poster motion. It agrees with his note on video-5 ("terlalu lambat").

## Measured DNA v2 (41 videos, measured 2026-10-29 with `eye.py dna --autocrop` + `eye.py kiblat my-ref`)
**Signatures — the same in almost every liked video (keep them):**
| trait | kiblat v2 | v1 | what it means for our films |
|---|---|---|---|
| colours per frame | 3 (3–4) | 3 | background + type + ONE accent; collage pieces stretch to 4 |
| accents per frame | exactly 1 | 1 | one accent at a time — it changes per section (6–8 accent families over a film) |
| type contrast vs background | **80 L (69–88)** | 69, free | NEW signature: type always pops off its field, whatever the field is |
| neon frames | 1 % | 1 % | no neon look. Video-3's dark-mode neon is the opposite of this taste |
| 1-frame impacts | 0 per minute (median) | 0 | 6 of the 27 new videos do use them; the median stays 0 — punch comes from scale, timing and SFX |
| audio onsets | **2.7 per second (2.4–3.1)** | 2.5 | a slightly denser, crisp rhythm of SFX/music hits |
| boomy onsets | 0 % | 0 % | no booms or sub drops on hits, in all 41 |
| silence | 13 % (8–18 %) | 12 % | short breaths of silence, not wall-to-wall sound |

**No longer signatures (v1 → v2):** muddy frames (now 22 %, 13–33 %), crowded frames (5 %, 0–18 %) and eye jump at cuts became FREE, because the collage pillar breaks them on purpose. Our default (clean) films keep the v1 discipline: ≤ 6 % crowded, mud ≤ 25 %.

**Free — decide per concept, within these ranges:**
| trait | v2 median (IQR) | v1 | read |
|---|---|---|---|
| time between visual changes | **1.5 s (1.0–2.2)** · 2.9 cuts per 10 s | 2.0 s | faster: the 27 new ones alone run 1.3 s |
| bursts / holds | **37 % / 26 %** · punch 5.8× (4–9) | 29 / 29, 7.7× | more continuous motion, fewer isolated punches |
| colour fields | 3 (2–5) · ΔE between shots 37 (21–48) · value range 86 L (63–95) | same | every film still swings between near-white and near-black |
| L median | 48 (16–73) | 46 | light and dark fields equally common |
| negative space | 58 % (39–79 %) · "empty" frames 26 % | 72 % | **but 71 % with one vote per creator**: four of the dense collage videos come from one creator. The airy taste holds; density is that creator's house style |
| camera alive on holds | 17 % (5–22 %) | 18 % | still a mostly locked camera; the ELEMENTS move |
| flashes | median 2/s, IQR 1–3 | 1.5 | 6 of the 27 new videos go over 3/s (up to 8/s) — learn the move, never the rate |
| music | 129 BPM (110–157), beat strength 0.54 | 131, 0.47 | more beat-driven (lyric edits) |

Scores against kiblat v2 (`replay.py`, 2026-10-29 21:18): video-2 88 (unchanged), video-3 60 (was 64; its slow pacing now loses more), kiblat members median 76. The lowest member is 20.47.56 (1) at 48, the dark glass "who is vertex?" teaser: the eye still reads it as the video-3 look (one black field, 93 % mud, hue-cycling accent). See "Dark-neon outliers" below.

## The two pillars (read from `kiblat_board.jpg` and the 41 breakdowns)
**Pillar 1 — premium product / UI promo (20 of 41).** Light or off-white fields alternating with lit black; tiny centred copy fragments that set up a reveal; UI components as heroes (pills, input bars, cards, toggles, icons, phones, glass panels) floating in 2.5D with soft shadows; one brand accent per film; gradient blobs as section fields; a wordmark resolve. v2 added: monochrome AI-chat promos where light itself is the accent; a maximal fintech piece (3D cards, rays — hype-leaning); a dark glass portfolio teaser.

**Pillar 2 — editorial collage / music-poster motion (15 of 41, new in v2).** Mostly lyric or fan edits, a studio brand film, a zine and travel montages: paper fields (cream, oxblood, light grey) with B/W or film-photo cut-outs, halftone, tape, stickers, hand marker, ransom-note letters, newspapers, maps and Japanese poster type. Accents are FLAT and matte (signal red, magenta, cobalt, a primary trio), never glow. Type pairs a heavy extended grotesk (caps on label blocks) with a script or serif counterpoint; monospace typewriter lines with a caret; "UI-native" type that borrows the host UI's own font. Rhythm: a shot every 0.4–0.9 s on the beat, often on twos with a paper boil. Four of these come from one creator and two from another.

**Also in the kiblat:** two kinetic-type pieces (one brutal light-on-dark from v1, one dark-neon 3D lyric edit), and four making-of screen recordings (process content, measured on the canvas where possible; not style targets).

## Craft seen frame by frame (per-video notes in `my-ref/_eye/<video>/breakdown.md`)
### Kept from v1 (still true, now seen in more videos)
- **One persistent object carries the film** across cuts and becomes or completes the logo (ball, light ribbon, app icon, playhead, glass orb, a dot that opens and closes a loop).
- **Match-morph instead of transitions** (7–8 frames, small element → next hero over a fixed anchor), **grid hub**, **ring-expand**, **word slot**, **tint-to-truth**, **colour-bomb cut**, **"arrive hot, settle cool"** (tinted + soft → ink + sharp in 5–8 frames, ≈ 0.1 s apart).
- **Blur is the glue**: defocus, zoom blur, rack focus or whiteout over ~4–8 frames instead of preset wipes.
- **Type is calm in pillar 1**: one sans, sentence case, set-ups at 2–6 % of frame height, emphasis by colouring or boxing the active word.
- **Camera locked on holds**; hits last 2–6 frames.

### New in v2 — pillar 1 (UI promo)
- **Value flip under a fixed anchor**: every cut flips white ↔ black while the centre object keeps its place and changes identity (logo → send button → dot → orb → logo). Variants: a grey dip (L ≈ 50, 2–3 frames of directional blur, 7–9 frames total), a map switching light → dark mode under a pin that stays put (5–9 frames), a horizon band sliding down in 4 frames, a 0.3 s black beat with blurred debris of the old shot carried 2 frames into the new one.
- **The word becomes the UI**: the middle word of a sentence turns into an input pill in 4 frames, then text is typed into it; a pill stretches into the input bar in 3 frames; a button is a portal (3-frame push until its fill is the next field, label kept as the headline); an icon stretches into a card in 10 frames with its glyph sliding into the corner as a badge; the whole frame shrinks into a rounded square → circle → map pin (11–12 frames).
- **Click chain**: each click pales the component for 1–2 frames, then it blurs and reshapes in 3–6 frames into the next component in the same spot; six states in a row, no cut.
- **The cursor is the actor**: a hand cursor triggers every change (a drag stretches a button into a pill over 14 frames, the fill colour follows the value); a selection box sweeps the key word in 6 frames; a typing cursor deletes the line while a warm light floods up from below in 5 frames; the film ends as a selected word shrinking into an I-beam.
- **Type entrances**: words fly in on curved paths dragging a thin accent arc trail (accent + blurred → ink + sharp in 10–13 frames, stagger 2–4); jumpy typing (each new word lands from ±½ x-height in ≈ 3 frames); tracking collapse (letters arrive wide and blurred, tighten and sharpen in 11 frames); decode in ≈ 4 frames; caret type-on at 1–2 frames per letter.
- **Collapse, then bang**: problem cards defocus into dots while the field dims (8 frames), the dots orbit and shrink to one point (14), a light disc bursts to fill the frame (13). Also a "variant fan": one card opens into 5 colour variants in 9 frames and folds back into the next line (5 colours for those frames only).
- **Power-on**: flat UI turns into lit glass in 1 frame and its bloom settles over 4; a device rises from the bottom and covers the frame in 8.
- **Screen dive / portal loop**: a slow ~30-frame push on a laptop, then an 8-frame acceleration into its screen with an 8° roll and no cut; a window at the end grows and turns 45° over ~31 frames until it is the frame, looping to frame 1.
- **No-cut board**: every fact sits at its own spot on one board; the camera trucks between spots in ≈ 6 frames with motion blur and drifts on holds.

### New in v2 — pillar 2 (editorial collage)
- **Paper boil on twos**: held elements jitter (±2° per frame, tape letters rebuilt one stroke per frame), the motion animated on 2s (50–62 % held frames), a 1-step scale pop of ×1.15–1.3 before a cut. Keep the brightness boil ≤ 2 L: one reference's 10–14 L paper boil produced 3 impacts and 5 flashes per second.
- **Strip accordion / word-bar sandwich**: every 2 beats (≈ 0.9 s) each of 4 photo strips slides 15–20 % of the frame in ≈ 6 frames (expo-out) and the strip heights change; word bars split apart in ≈ 5 frames so photo strips slide into the gaps.
- **Organic colour flood**: a soft paint bloom, a brush/liquid wipe in the next field's colour (4 frames), colour flooding up from the bottom, a word turning into spray dust that grows into the next field (7 frames).
- **Type melts and gathers**: a word block melts into an ink blob in 3 frames and the blob becomes the next word; scattered letters gather into a word over ≈ 17 frames; labels land 1 frame each with blur and leave one letter per frame, then a 4-frame smear.
- **Pull-back to the board**: 4 frames of analog jitter synced to an SFX roll, 1 fully defocused frame, then 3 frames zooming out to the page tilted ≈ 15°; the screen turns out to be a printed photo on a table (7–8-frame pull-back, then a 4-frame whip inside the newspaper).
- **Rotation as a cut**: cut in the middle of a 45° rotation, the new scene spins back to level in 4 frames while foreground pieces stay through the cut; a 2-frame blurred whip onto a collage wall curved like a cylinder.
- **The UI acts out the line** (lyric edits): each lyric line lives in a rebuilt UI — a calendar event, a search box, a newspaper headline, map callouts — and the UI performs it (a checkbox + strikethrough 2 frames after typing ends; ring text rotating slowly around a pin on holds; a brightness slider dragged down dims the whole frame in 3 frames).
- **Chapter frame + hourglass pacing**: calm minimal type at the start and end (shots 4–9 s), a very fast middle (clips 0.2–0.8 s) held inside a rounded "screen" card with a chapter tag and a thin progress bar, so the eye has a frame while the content races. 1–2 black frames between clips like film splices.
- **Logotype from merging words**: three words slide together over ≈ 38 frames, 0.85 s of silence, then three accent stripes slide behind and thicken in 8 frames.
- **Seamless loops**: open and close on the same dot or the same four grid lines (lines move on the beat, become gutters, cells fill in 7 frames).
- **World-driven transitions**: a theatre window drops in 3 frames with squash & stretch (1.12× → 0.92× → settle), a curtain opens over 16 frames, a dolly through the window in 6, "house lights up" from black to cream in 14.
- **Mosaic and decode**: a 3-step pixel-mosaic outro, mosaic-to-sharp reveals, captions that decode letter by letter.

### Sound (measured, not heard)
No boomy onsets in any of the 41. Cuts land on onsets 60–96 % of the time (the studio brand film 96 %). Collage/lyric pieces are song-driven, 2.4–4.1 onsets per second and only 5–8 % silence, but they still leave 0.6–1.2 s gaps right before big changes; one opens on a soft bed ≈ 17 dB under the song and drops the full track exactly as the curtain opens. UI promos cluster SFX per UI action with ≈ 1 s gaps, or ride a 110–180 BPM bed with 0.15 s silences before reveals. Several references are mastered very loud (RMS p95 −3.5 to −4 dB, 11–12 dB range) — that is their mastering, not a target; ours stays at −14 LUFS (motion-sound-design).

## Dark-neon outliers (open question for Ikhsan)
Two liked videos are exactly the look the eye punishes: 20.47.56 (1), the "who is vertex?" portfolio teaser (one black field, 93 % mud, a keyword cycling hue on every beat, violet glass UI with outline glow), and 20.47.59, a 3D lyric edit (L median 3.8, 17 % neon, every white word glowing). The breakdowns say: borrow the moves (search bar typed then "powered on" into lit glass, a 13.6 s one-shot showreel inside a device, an echo caption typed beside the hero, extrusion stretched ×3 as a smear on exit, a stepped picture-in-picture shrink), not the look. Until Ikhsan says he loves the look itself, the video-3 lesson ("neon sampah") stands and these two are learned for their moves only.

## The default formula when Ikhsan only gives a concept
Pick the pillar from the brief first:
- **Product, app, SaaS, AI tool, company → pillar 1 (recipe 1, clean tech)** with the kiblat's numbers.
- **Music, culture, fashion, a person, an event, a studio's own brand → pillar 2 (recipe 2's editorial-collage variant)**, still under the signatures (1 accent per frame, type contrast ≈ 80 L, no booms, no glow).

Shared:
- **Tempo**: a visual change about every 1.5 s (1.0–2.2), bursts ≈ 35 %, no slow phases; a longer film means more beats, not longer holds.
- **Colour script**: two extreme value fields (near-white vs near-black) plus ONE accent per section; 3 colours per frame (4 allowed in collage); flat accents, light only from real light sources.
- **Type**: pillar 1 — one clean grotesk (2 weights), short centred fragments at 2.5–6 % of frame height, then a big hero; pillar 2 — heavy extended grotesk + one script/serif counterpoint, label blocks, caret or decode type-on.
- **Spine**: one persistent object (dot, pill, icon, cursor, a frame) that carries the eye across cuts and resolves as the logo or closes the loop.
- **Motion**: camera mostly still, elements move; entrances 3–5 frames easing out, stagger 2–6 frames; pillar 1 uses "arrive hot, settle cool", the word-becomes-UI and the value flip under a fixed anchor; pillar 2 uses on-twos boil (≤ 2 L), strip/bar layouts and colour floods.
- **Transitions**: match-morph, value flip under a fixed anchor, zoom into/out of cards or boards, word slot, ring-expand, colour flood, rotation cut — glued by 4–8 frames of blur, focus pull or bloom. Hard 1-frame hits at most a couple per minute, never above 3 flashes per second.
- **Sound**: VO-first when there is narration; otherwise a music bed 110–170 BPM with crisp clicks/pops ≈ 2.7 per second, no booms, cuts on onsets, 0.15–0.3 s micro-pauses before hits and 0.6–1 s before the big reveal, silence ≈ 13 %.
- **Never**: dark-mode neon on one field, more than one accent at a time (except a deliberate few-frame variant fan), glow on type, strobe/invert frames as a crutch, wipes from a preset list, copying a reference's world, copy or edit.

==================================================
## FILE: IKHSAN-YOUTUBE/_demo/demo-style-season3/FORMULA.md
==================================================
# FORMULA RASA · Lab Season 3 (3 tes × ±4–5 detik, satu timeline Studio)

Keputusan Ikhsan 2026-11-20: "gass ketiganyaa", maskot pilihan Ahtor, bahan yang ada dulu, boleh install apa pun
untuk konten. Lalu (di tengah kerja): **maskot dari kode, karakter ASCII yang emosional, lucu tapi keren, muncul dan
hilang dengan animasi kodingan.** Si Piksel (kubus vinyl) diganti: maskot sekarang **Aksa** (nama kerja, dari
"aksara"; nama final keputusan Ikhsan).

Bahan: film `data-kita-dijual-dark-web` (VO `dkd_vo_ahmad_*`, plate Ahpo D01/D06, artikel Kompas, foto stok, hit
`tx/`). Kredit ElevenLabs: 0. Tidak ada render sebelum Ikhsan cek di Studio dan bilang OK.

## DNA yang dikunci (sama di ketiga tes)
Ruang gelap `#0B0C09`, ivory `#F1EFE6`, satu aksen lime `#C8F53C` (tanpa glow neon), abu `#7C7D74`.
Huruf: League Gothic (hero) · Fraunces Italic (editorial) · Space Mono (kode/meta). Grain film halus ±2,6 %.
Hit transisi film dari `tx/` (screen blend, puncak di `at`, suara di `at − peak`). Kamera tidak pernah mati.

## Timeline lab (30 fps, 1920×1080)
| detik | tes | VO (file · rentang) |
|---|---|---|
| 0,0–6,0 | A · Selam Detail | 01 · 16,00–19,95 "Sayangnya, di pasar gelap, rahasia kita diobral murah." (mulai di 0,30) |
| 6,0–10,0 | B · Foto Jadi Ruang | 06 · 153,00–154,70 "Cuma dua persen." (mulai di 7,0) |
| 10,0–15,0 | C · Aksa | 01 · 3,20–6,30 "…Bukan. Itu harga data KTP kita." (mulai di 10,5) |

## A · Selam Detail: "masuk lewat detail, keluar lewat detail"
- **Rasa:** tersedot; dari benda yang kita genggam sampai harga obral, satu tarikan napas tanpa potong.
- **Metafora:** matryoshka bukti. Tiap bukti menyimpan bukti berikutnya di salah satu detailnya.
- **Jalur kamera:** ponsel gelap Ahpo (D06) → menyelam ke layar → artikel Kompas "Peretas Mengobral Data Warga"
  full-bleed (sumber terbaca) → stabilo lime menyapu "Mengobral" di "rahasia kita" → di "diobral" kamera menyelam
  ke lubang huruf **o** (hit `shD`) → keluar mundur dari angka **0** di **Rp0,49 / warga** (match-cut o → 0).
  Harga tahan ≥ 1,5 s.
- **Fisika:** speed ramp terintegrasi (posisi = ∫ r dt, r 1 → 0,15 → 1) untuk rush → hang → rush; ghost trail
  hanya saat rush; zoom blur radial saat kencang (preview K = 1 tetap kelihatan cepat). Snap 85 % dalam 4 f, cushion 20 f.
- **Ledger:** `speed-ramp-integrated`, `ghost-trail-rush-hang` (kandidat) + stabilo/`markLine` (DNA).

## B · Foto Jadi Ruang: "berdiri di dalam fotonya"
- **Rasa:** kagum lalu sunyi. Lorongnya besar, yang selamat cuma sedikit.
- **Metafora harfiah:** lorong server (foto stok + depth map Depth Anything V2 Small) jadi ruang 3D. Saat
  "Cuma dua persen", **gelombang padam menyapu kedalaman lorong**: semua rak gelap, hanya satu irisan kedalaman ±2 %
  yang tetap menyala. "2%" berdiri sebagai huruf fisik di lorong, kena kabut dan DOF, dengan pantulan di lantai.
- **Kamera:** dolly maju di jalur lorong (racing line), sedikit orbit, rack focus dari rak depan ke "2%".
- **Ledger:** `thin-lens-accum-dof`, `horizon-matched-fog`, `defocus-dust-energy` (kandidat). Mesin: three.js
  (MIT, dipasang di lab), mesh dipindah oleh depth, kabut dan padam dihitung dari depth.

## C · Aksa: maskot ASCII yang lahir dari kode
- **Rasa:** "teman yang ikut kaget". Lucu karena wajahnya emotikon, keren karena tubuhnya patung ASCII 3D yang
  diterangi lampu studio (huruf dipilih dari bentuk tinta 2×3, mesin `bacaMesin` pustaka, bukan rampa terang biasa).
- **Desain:** tubuh gumdrop bulat (SDF 3D, squash & stretch pegas ζ 0,6), huruf ivory diarsir lampu kunci kiri atas +
  rim; wajah emotikon Space Mono besar, **lime: satu-satunya aksen saat Aksa di layar** (`o_o` netral, `O_O` kaget,
  `T_T` sedih, `^_^` lega, `>_<` sakit, `-_-` kesal). Bayangan kontak di lantai, ikut cahaya scene.
- **Muncul (kodingan):** caret berkedip → mengetik `aksa.bangun()` → baris kode itu menggembung jadi tubuh (sel
  di-decode dari huruf acak, gelombang dari bawah) → mata boot `- -` → `o o`.
- **Hilang (kodingan):** `aksa.tidur()` → tubuh kempis jadi satu baris → caret menghapus (backspace) → caret padam.
- **Akting di tes:** muncul di "Bukan." → menoleh ke label harga di "Itu harga" → kaget lompat di "KTP" (antisipasi
  3 f, "!" muncul, tepi huruf gemetar acak, label harga berayun kena angin lompatan) → `T_T` di "kita" → pergi.
- **Aturan tampil (usulan):** 5–7 kali per film, ≤ 4 s per kemunculan, hanya momen emosi; tidak bicara.
- **Ledger:** teknik baru `aksa-ascii-mascot` (ditambah setelah verdict), mesin bentuk-huruf dari `bintang.mata`
  (cooldown dihormati: transisi Mata Mesin tidak dipakai).

## Motif lock Season 3 (kalau ketiganya lolos)
1. Selam Detail (transisi hero antarbukti) · 2. Foto Jadi Ruang (dunia) · 3. Aksa (emosi). Lainnya hanya penunjang.

## Yang sengaja tidak dipakai
Kubus vinyl Si Piksel (diganti ide Ikhsan), neon/glow pada huruf, lebih dari satu warna aksen, transisi Mata Mesin
(cooldown), dunia kertas/prop, look jadul.

==================================================
## FILE: IKHSAN-YOUTUBE/_demo/demo-style-season3/USULAN.md
==================================================
# Usulan Season 3: bahasa visual baru, DNA channel tetap (USULAN, menunggu pilihan Ikhsan)

Ditulis Ahtor, 2026-11-20. Permintaan Ikhsan: penonton bilang mulai jenuh. Dia minta visual baru yang lebih wow (kamera
3D, zoom-in, tipografi lebih kuat, artikel lebih manteb, mungkin maskot ala Kurzgesagt yang muncul di momen tertentu),
tapi ciri khas tetap: ruang gelap, hit transisi film, kolaborasi Ahpo. Ini masih tahap arah. Belum ada kode atau render.

## 1. Diagnosis: kenapa jenuh (diukur cepat + dilihat)
Sampel: 8 frame per film (12–88 % durasi), dari AGI v1, Batam v1, dan AI Pura-pura Patuh v2. Total 24 frame. Lembar
sampelnya ada di scratchpad sesi. Ini hitungan cepat. Belum menjalankan `eye.py dna` penuh.

| Ukuran | AGI (dia merinding) | Batam | AI Pura-pura Patuh |
|---|---|---|---|
| Massa terang (median porsi piksel luma > 0,30) | **17,3 %** | 7,4 % | 7,1 % (1 frame 0,0 %) |
| Luma rata-rata | 39,7 | 25,7 | 11,5 |
| Frame dengan lockup sama (judul League Gothic / italic Fraunces + 1 kata di slab lime + label mono kecil) | 5/8 | 7/8 | 4/8 |

Bacaan (sinyal, bukan vonis):
1. **Yang bikin jenuh bukan kurang efek.** Season 2 sudah menambah 13 jurus. Masalahnya ada di *tata bahasa default*
   yang mengisi sekitar 80 % durasi dan sama di setiap film. Polanya: layar gelap, satu prop kecil di tengah
   (timbangan, perisai, buku, HP), lockup judul+italic+slab, label mono di atas, sumber di kiri bawah, kamera frontal.
   Lockup ini muncul di 16 dari 24 frame.
2. **Gelapnya sudah jadi "kosong", bukan "ruang".** AGI masih punya massa terang 17 % karena foto full-bleed dan
   tangga putih. Dua film sesudahnya turun ke 7 %. Penonton kita kebanyakan nonton di HP, jadi elemen kecil di
   tengah layar gelap hampir tidak terlihat.
3. **Belum ada wajah atau perasaan.** Isinya label, prop, dan bukti. Belum ada "seseorang" yang ikut kaget atau sedih
   bareng penonton.
4. **Kamera masih frontal.** Kedalaman cuma ada di momen bintang (tangga AGI, intro RNC). Stasiun biasa tetap datar.

## 2. Tiga pertanyaan saringan (disimpulkan dari kata-kata Ikhsan dan kiblat)
1. **Siapa yang menonton, di mana:** penonton awam Indonesia, termasuk lansia (§8.4). Long-form 16:9, kebanyakan di HP.
   Sebagian sudah nonton beberapa episode, jadi templatenya sudah mereka hafal.
2. **Satu rasa setelah menonton:** *merinding + penasaran* (rasa AGI / AI Bubble), ditambah *ikut merasakan*.
3. **Kepadatan informasi:** tinggi (angka, artikel, hukum), tapi wajib terbaca (bukti tahan ≥ 2,5 s).

## 3. DNA yang DIKUNCI (tidak berubah di arah mana pun)
Warna `#0B0C09` / gading `#F1EFE6` / lime `#C8F53C` dengan satu aksen per frame. Font League Gothic, Fraunces dan
Space Mono. Intro RNC Satu Baris. Hit transisi film `tx/` (S8, wajib). Portal orisinal per film. Stabilo blok bersih.
Foto dokumenter full-bleed. VO ramah awam. Jurus Season 2 tetap jadi senjata khusus.
Yang berubah cuma **tata bahasa default**: cara foto, kata dan artikel tampil di 80 % durasi.
Satu catatan: gelap tetap gelap, tapi diperlakukan sebagai **ruang** (cahaya jatuh, kabut, kedalaman), bukan latar kosong.

## 4. Tiga arah (Aman · Berani · Eksperimental)

### A · Aman: "SELAM DETAIL" (kamera nggak pernah reset)
- **Ide:** setiap jawaban sembunyi di dalam detail adegan sebelumnya. Ini evolusi zoom RNC: Satu Baris zoom ke
  belakang, Selam Detail zoom ke depan.
- **Kamera:** satu tarikan panjang per bab dengan pola *rush-hang-rush*. Kamera ngebut di antara stasiun, lalu berhenti
  ≥ 2,5 s di setiap stasiun supaya terbaca. Hit film mendarat tepat saat kamera menembus ambang. Contoh: foto warga
  pegang HP → layar HP → artikel Kompas "Rp0,49" → stabilo menyapu → kamera masuk ke lubang angka "0" → lorong server
  PDNS.
- **Lapisan:** FG = kata-kata di titik cek kedalaman yang melesat lewat lensa (blur kecepatan). MG = stasiun. BG =
  stasiun berikutnya yang sudah terlihat di dalam "jendela" detail.
- **Codrops/menu:** `speed-ramp-integrated`, `ghost-trail-rush-hang`, `curved-smear-taper` (kandidat),
  ditambah `world-fold-bend` (sudah terbukti).
- **Ahpo:** pelat bersarang (4000 px). Wilayah jendela di pelat N disejajarkan dengan pelat N+1. Artikel ditempel ke
  layar HP/laptop/TV di foto dokumenter dengan perspektif, pantulan dan cahaya layar.
- **Risiko:** jadi gimik kalau tiap stasiun menyelam. Batasnya 1 rantai selam per bab. Zoom makro butuh aset beresolusi
  tinggi.
- **Biaya render:** sama seperti sekarang (Canvas 2D).

### B · Berani: "FOTO JADI RUANG" (penonton berdiri di dalam fotonya)
- **Ide:** foto dokumenter berubah jadi ruang 3D sungguhan. Rasanya seperti efek Spatial Scene di iPhone, tapi
  digrade dokumenter.
- **Kamera:** dolly dengan paralaks asli, orbit 8–12°, crane, dan rack focus dari FG ke BG. Setelah itu snap ke
  ruang berikutnya.
- **Lapisan:** FG = benda depan hasil potongan Ahpo (blur/bokeh). MG = subjek (tajam). BG = latar dengan kabut tipis,
  ditambah debu dan sinar volumetrik dari sumber cahaya fotonya sendiri (fisika cahaya).
- **Tipografi:** kata raksasa berdiri di dalam ruang, di antara MG dan BG. Kata itu tertutup bahu subjek dan menjatuhkan
  bayangan ke latar.
- **Artikel:** lempeng kaca/HP melayang di ruang itu dan memantulkan cahaya ruangan. Stabilo tampil sebagai cahaya.
- **Codrops/menu:** `thin-lens-accum-dof`, `defocus-dust-energy`, `horizon-matched-fog`,
  `glass-slab-spectral-rim`, `racing-line-rail`, `agx-desat-tpdf-finish` (semua kandidat, belum pernah dipakai).
  `softbox-card-studio` sudah terbukti.
- **Ahpo:** setiap foto kunci dipotong jadi 3–4 lapis. Latar di belakang subjek diisi ulang, lalu digrade dokumenter.
- **Peta kedalaman:** cukup potongan manual Ahpo untuk tes. Untuk produksi 13 menit, usul memasang **Depth Anything
  V2 Small** secara lokal (Apache-2.0; varian Base/Large NC jadi tidak boleh). Paketnya onnxruntime + model ~100 MB.
  **Perlu izin dulu.**
- **Risiko:** kulit "melar" di tepi kedalaman, jadi amplitudo kamera dibatasi dan latar diisi Ahpo. Biaya render di
  laptop Vega **belum diukur**. Usulan teknisnya: akumulasi sub-frame motion blur di dalam GL, lalu satu readback per
  frame. Tes 3 detik yang membuktikan apakah ini jalan.

### C · Eksperimental: "SI PIKSEL" (ada teman yang ikut kaget)
- **Ide:** maskot orisinal yang lahir dari aksen lime channel. Bentuknya kubus lime kecil, bahan vinyl matte, bevel
  lembut, dua mata tinta `#11120E`, tanpa mulut. Dia adalah *kita sebagai data*: wakil penonton di dunia digital.
- **Aturan muncul:** 5–7 kali per film, ≤ 4 s per kemunculan, hanya di momen emosi. Contohnya kaget di angka `Rp0,49`,
  sedih di kursi kosong, lega di solusi, dan menunjuk di CTA. Dia tidak bicara; VO tetap manusia. Aktingnya lewat mata
  dan kelopak, squash & stretch, antisipasi, dan diam.
- **Hidup di dunia dokumenter:** kena cahaya scene, punya bayangan kontak, ikut DOF. Bukan stiker kartun.
- **Kontras skala:** Piksel kecil di depan data center atau KTP raksasa. Pelajaran dari Kurzgesagt, tanpa mengambil gaya
  flat pastel atau burungnya.
- **Aturan aksen:** saat Piksel di layar, dia satu-satunya lime. Saat dia tidak ada, lime adalah jejaknya (stabilo,
  slab).
- **Thumbnail:** ekspresi Piksel jadi pengenal channel (Ahpo).
- **Alternatif untuk distyleframe:** **Sorot** (ujung stabilo bermata, hidup di artikel) dan **Kursor** (panah mouse
  tanpa wajah yang berakting seperti lampu Pixar).
- **Risiko:** ini keputusan identitas jangka panjang (sekali masuk, ikut di setiap video). Bisa jadi kekanakan kalau
  terlalu sering atau terlalu imut, jadi aturan muncul harus ketat.

## 5. Upgrade bersama (berlaku di arah mana pun)
- **Tipografi, 3 register baru:**
  1. Kata raksasa di dalam ruang (B).
  2. Kata yang dilewati kamera (A).
  3. Huruf yang menempel di permukaan foto (dinding, layar), dengan perspektif dan oklusi.

  Lockup judul+italic+slab dipakai hanya sebagai tanda baca, targetnya ≤ 30 % stasiun. Kedatangan per huruf mengikuti
  ketukan VO.
- **Artikel, "Bukti di Tangan":**
  1. Artikel muncul di tempat aslinya: HP di tangan, laptop, TV warung di foto dokumenter.
  2. Kamera menyelam ke layar.
  3. Halaman dibaca makro dengan rack focus per kata.
  4. Stabilo menyapu.
  5. Judul terangkat 3D dengan bayangan.

  Artikel di-capture ulang di 3× DPR supaya zoom makro tetap tajam. Saat bukti menumpuk, artikel jatuh bertumpuk
  memakai fisika `season2.gravityBake`. Tab "Sumber:" tetap ada.

## 6. Rekomendasi Ahtor
**B jadi tulang punggung, A jadi jurus zoom per bab, C dites dulu sebagai styleframe.**
Motif lock-nya 3: Foto Jadi Ruang, Selam Detail, dan Piksel (kalau disetujui).

Alasannya:
1. Film yang bikin merinding (AGI) itu film paling imersif: foto penuh dan kamera naik. B meneruskan arah itu ke 3D
   sungguhan dan mengubah ±50–60 % durasi (semua stasiun foto). A cuma mengubah sambungan antar stasiun.
2. A adalah "teknik zoom-in" yang Ikhsan minta, sekaligus kelanjutan alami dari intro RNC.
3. Maskot adalah keputusan identitas. Ikhsan harus lihat dulu sebelum memutuskan.

## 7. Target terukur (usulan, di atas target §6)
- Massa terang median ≥ 15 % per bab (ukuran cepat dari §1; levelnya AGI).
- Lockup judul+italic+slab ≤ 30 % stasiun.
- Setiap stasiun foto punya paralaks asli (≥ 2 lapis kedalaman). Ken Burns datar tidak boleh.
- 1 rantai Selam Detail per bab.
- Maskot ≤ 7 kemunculan per film (kalau disetujui).
- Target §6 tetap berlaku: burst ≥ 20 %, tanda baca ≤ 8 s, ΔE ≥ 18, kontras ≥ 40.

## 8. Rencana tes (Lab Season 3, `aset/demo-style-season3/`)
Tiga tes 3 detik, dibangun di Super Motion dan ditinjau live di Motion Studio. Tidak ada render sebelum Ikhsan bilang
OK. Bahannya aset film dark-web yang sudah ada di disk (foto, artikel, pelat Ahpo `D01`–`D07`, VO dan SFX yang sudah
jadi), jadi **tidak memakai kredit ElevenLabs**.

| Tes | Isi 3 detik |
|---|---|
| Tes A | Foto warga + HP → layar → artikel → kata ber-stabilo → masuk lubang "0" → foto berikutnya, dengan hit film di ambang. |
| Tes B | Satu foto dokumenter jadi ruang (dolly + orbit + rack focus). Kata raksasa di belakang subjek, ada bayangannya. Lempeng artikel kaca. Hasil ukur ms/frame di laptop. |
| Tes C | 3 styleframe desain maskot (Piksel / Sorot / Kursor) di adegan dokumenter, plus 2 detik reaksi Piksel ke "Rp0,49". |

Setelah Ikhsan memberi putusan:
- Jalankan `ledger.py verdict` dengan kata-kata Ikhsan.
- Tulis standar §11 di `standar-kasta-tinggi.md`.
- Masukkan kit ke `_template-longform` / `_pustaka`.

## 9. Status
Menunggu Ikhsan memilih:
1. Arah (atau ketiganya dites).
2. Maskot: ya/tidak, dan desain mana yang dibuat styleframe-nya.
3. Topik video berikutnya; kalau belum ada, tes pakai aset dark-web.
4. Izin memasang Depth Anything V2 Small, hanya kalau B dipilih.

==================================================
## FILE: IKHSAN-YOUTUBE/_demo/demo-style-season3/src/aksa.js
==================================================
```js
// Aksa · maskot ASCII Season 3 (lab; ide Ikhsan 2026-11-20 "maskot dari codingan… asci karakter"; nama kerja dari "aksara").
// Tubuh: patung gumdrop 3D (superellipse + medan tinggi, lampu kunci kiri-atas + rim kanan) yang DITULIS dengan huruf: tiap sel
// 12×20 memilih huruf yang bentuk tinta 2×3-nya paling mirip cahaya setempat (pencocok dari pustaka bintang.mata; transisi Mata
// Mesin tidak dipakai, cooldown). Huruf "mendidih" pelan 10 fps (line boil). Wajah: emotikon Space Mono lime di visor gelap,
// satu-satunya aksen saat Aksa tampil. Lengan: 3 goresan huruf (- / \ |) yang menunjuk, terangkat kaget, lunglai sedih.
// Masuk: caret → ketik `aksa.bangun()` → baris itu menggembung jadi tubuh (decode dari bawah) → mata boot -_- → o_o.
// Keluar: -_- + z → tubuh kempis jadi satu baris yang terbaca `aksa.tidur()` → caret backspace → caret padam.
// makeAksa(B).draw(ctx, t): waktu lokal (detik) dari B, koordinat layar, kaki di (B.x, B.y).
import { clamp, inv, lerp, E, spring, IVORY, LIME, GREY, MONO, mk, rnd } from './kit.js';

export const CW = 18, CH = 30;                                             // sel (px)
const HURUF = ' .,:;\'"-_=+*^~!/\\|()[]<>ilIjtfrcxvzoaeumnwOQ0#%@', NG = HURUF.length, AS = 2;   // atlas 2× → tajam saat zoom
const SCRI = [...'#%@0QOxz=+*<>/\\'].map(c => HURUF.indexOf(c)), SCRF = 'o0O@#%?!<>^-T';
let ATL = null; const VEC = [];
function atlas() {                                                         // satu strip huruf ivory + vektor tinta 2×3 per huruf
  if (ATL) return ATL;
  const w = CW * AS, h = CH * AS, [C, g] = mk(w * NG, h);
  g.font = `400 ${h * .85}px "${MONO}"`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = IVORY;
  [...HURUF].forEach((c, i) => g.fillText(c, (i + .5) * w, h / 2));
  const d = g.getImageData(0, 0, C.width, h).data;
  for (let i = 0; i < NG; i++) { const v = [0, 0, 0, 0, 0, 0];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) v[(x * 2 / w | 0) + 2 * (y * 3 / h | 0)] += d[4 * (y * C.width + i * w + x) + 3] / 255;
    VEC.push(v); }
  for (let k = 0; k < 6; k++) { const m = Math.max(...VEC.map(v => v[k])) || 1; VEC.forEach(v => v[k] /= m); }
  return ATL = C;
}
const Q = new Float32Array(6);
function match(s) {                                                        // 6 sampel cahaya → huruf terbaik | runner-up << 8
  let pk = 0; for (let k = 0; k < 6; k++) if (s[k] > pk) pk = s[k];
  if (pk < .03) return 0;
  for (let k = 0; k < 6; k++) Q[k] = Math.pow(s[k] / pk, 1.5) * pk;
  let b = 0, be = 1e9, b2 = 0, be2 = 1e9;
  for (let i = 0; i < NG; i++) { const v = VEC[i]; let e = 0; for (let k = 0; k < 6; k++) { const d = v[k] - Q[k]; e += d * d; }
    if (e < be) { b2 = b; be2 = be; b = i; be = e; } else if (e < be2) { b2 = i; be2 = e; } }
  return b | b2 << 8;
}
const LD = (() => { const v = [-.5, -.72, .62], n = Math.hypot(...v); return v.map(x => x / n); })();   // lampu kunci (y ke bawah)
function light(u, v) {                                                     // gumdrop: kubah atas (eksp 2), alas rata (3,6) → 0..1, −1 di luar
  const au = Math.abs(u), av = Math.abs(v), q = v < 0 ? 2 : 3.6, d = Math.pow(au, 2.3) + Math.pow(av, q);
  if (d >= 1) return -1;
  const h = Math.sqrt(1 - d) + 1e-3, du = 2.3 * Math.pow(au, 1.3) * Math.sign(u), dv = q * Math.pow(av, q - 1) * Math.sign(v);
  let nx = du / (2 * h) * .55, ny = dv / (2 * h) * .55, nz = 1; const n = Math.hypot(nx, ny, nz); nx /= n; ny /= n; nz /= n;
  const lam = Math.max(0, nx * LD[0] + ny * LD[1] + nz * LD[2]), rim = Math.pow(1 - nz, 2.2) * clamp(.3 + .7 * (.8 * nx - .5 * ny));
  let L = .1 + .8 * lam + .6 * rim;
  if (v > .55) L *= 1 - .5 * Math.pow((v - .55) / .45, 2);                  // oklusi dekat lantai
  return clamp(L);
}
const stroke = (dx, dy) => { const a = Math.abs(Math.atan2(dy, dx) * 180 / Math.PI) % 180;
  return a < 22.5 || a >= 157.5 ? '-' : a >= 67.5 && a < 112.5 ? '|' : dx * dy > 0 ? '\\' : '/'; };
function track(t, keys, dur = .2) {                                        // [[t, nilai]…] → nilai, outBack dari kunci sebelumnya
  let v = keys[0][1];
  for (let i = 1; i < keys.length; i++) { const [tk, vk] = keys[i]; if (t < tk) break;
    const k = clamp((t - tk) / dur) - 1; v = lerp(v, vk, 1 + 2.7 * k * k * k + 1.7 * k * k); }
  return v;
}

export function makeAksa(B) {
  const RX0 = B.rx || 230, RY0 = B.ry || 240, NR = 2 * RY0 / CH, cps = B.cps || 24, tIn = B.inflate, tOut = B.deflate, inLen = B.cmdIn.length, outLen = B.cmdOut.length;
  const enter = B.type + inLen / cps + .06, tBk = tOut + .5, tGone = tBk + outLen / cps;
  const c0In = -Math.floor(inLen / 2), c0Out = -Math.floor(outLen / 2);
  const gOf = t => t < tIn ? 0 : t < tOut ? spring(t - tIn, .45, .55) : Math.max(0, 1 - E.inCubic(inv(tOut, tOut + .32, t)));
  const rv = (c, r) => tIn + .03 + .3 * Math.min(1, r / NR) + .07 * rnd(c * 31.7 + r * 17.3 + 5);   // decode dari bawah
  const hop = t => { const [j0, j1, hh] = B.jump; if (t <= j0 || t >= j1) return 0; const k = (t - j0) / (j1 - j0); return 4 * hh * k * (1 - k); };
  const lookK = t => E.inOutSine(inv(B.look[0], B.look[0] + .22, t)) * (1 - E.inOutSine(inv(B.antic - .04, B.antic + .08, t)));
  const armR = t => track(t, [[0, 32], [B.look[0], 104], [B.antic, 24], [B.shock, 152], [B.sad, 10], [B.sleep, 22]]);
  const armL = t => track(t, [[0, 32], [B.antic, 24], [B.shock, 152], [B.sad, 10], [B.sleep, 22]]);
  function squash(t) {                                                     // + = gepeng, − = memanjang
    let s = .018 * Math.sin(2 * Math.PI * (t - tIn) / 1.4) * clamp((t - tIn - .5) / .3);
    const [j0, j1] = B.jump;
    if (t < j0) s += .15 * E.outCubic(inv(B.antic, j0, t));
    else if (t < j1) s -= .13 * (1 - .72 * Math.sin(Math.PI * (t - j0) / (j1 - j0)));
    else { const a = t - j1; s += .19 * Math.exp(-10 * a) * Math.cos(27 * a); }          // mendarat, pegas ζ ≈ 0,35
    if (t >= B.shock) s -= .08 * Math.exp(-(t - B.shock) / .09);
    s -= .07 * Math.sin(Math.PI * clamp((t - tOut + .12) / .16));          // meregang dulu sebelum kempis
    return s;
  }
  const smp = new Float32Array(6);

  function draw(ctx, t) {
    if (t < B.caret || t > B.end) return;
    const A = atlas(), f = Math.round(t * 30), g = gOf(t), s = squash(t), sx = 1 + s, sy = 1 - s, jh = hop(t), lk = lookK(t);
    const kx = .09 * lk, gx = B.x, gy = B.y - jh, sh = t >= B.shock && t < B.shock + .16;
    const RX = lerp(RX0 * .48, RX0, Math.min(g, 1) + .35 * Math.max(0, g - 1)), RY = lerp(14, RY0, g), RXs = RX * sx, RYs = RY * sy;
    const cell = (gi, x, y) => ctx.drawImage(A, gi * CW * AS, 0, CW * AS, CH * AS, x - CW / 2, y - CH / 2, CW, CH);
    ctx.save(); ctx.letterSpacing = '0px';
    if (g > .02) {                                                         // bayangan kontak, cahaya dari kiri atas
      const k = clamp(1 - jh / 110), r = RXs * (.8 + .2 * k) * 1.05;
      ctx.save(); ctx.translate(B.x + 22, B.y + 2); ctx.scale(1, .15); ctx.globalAlpha = .62 * k * clamp(g * 1.5);
      const gr = ctx.createRadialGradient(0, 0, 0, 0, 0, r); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(.6, 'rgba(0,0,0,.55)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
      ctx.fillStyle = gr; ctx.fillRect(-r, -r, 2 * r, 2 * r); ctx.restore();
    }
    const fa = t >= B.face[0][0] ? clamp((g - .45) / .3) * clamp((t - B.face[0][0]) / .08) : 0;
    const fy = gy - 1.06 * RYs, fx = gx + kx * 1.06 * RYs + 15 * lk, D = 58 * sx * (1 - .1 * lk), vx = D + 54 * sx, vy = 50 * sy;
    if (g > .001) {
      const ga = clamp((g - .75) / .25);
      if (ga > 0) for (const side of [-1, 1]) {                            // lengan: goresan huruf dari bahu
        const a = (side > 0 ? armR(t) : armL(t)) * Math.PI / 180, dx = side * Math.sin(a), dy = Math.cos(a), gi = HURUF.indexOf(stroke(dx, dy));
        const bx = gx + kx * .92 * RYs + side * .98 * RXs, by = gy - .92 * RYs; ctx.globalAlpha = .9;
        for (let k = 0, n = Math.round(3 * ga); k < n; k++) cell(gi, bx + dx * (13 + 19 * k), by + dy * (13 + 22 * k));
      }
      const rows = Math.ceil(2 * RYs / CH) + 1, cols = Math.ceil(RXs * 1.15 / CW) + 2, topRow = 2 * RYs / CH, step = f / 3 | 0;
      for (let r = 0; r < rows; r++) {
        const yc = gy - (r + .5) * CH;
        const off = sh && rnd(r * 13.1 + f * 7.7) < .35 ? (rnd(r * 3.3 + f * 1.9) < .5 ? -1 : 1) * CW * .5 : 0;   // sobekan baris saat kaget
        for (let c = -cols; c <= cols; c++) {
          const xc = gx + c * CW + off;
          if (fa > 0 && ((xc - fx) / vx) ** 2 + ((yc - fy - 5) / vy) ** 2 < 1) continue;                        // visor wajah
          if (r === 0 && ((t < tIn + .2 && c >= c0In && c < c0In + inLen && t < rv(c, 0)) || t >= tOut + .2)) continue;   // baris kode
          let any = false, sum = 0;
          for (let k = 0; k < 6; k++) {
            const px = xc + ((k & 1) - .5) * CW / 2, py = yc + ((k >> 1) - 1) * CH / 3;
            const L = light((px - gx - kx * (gy - py)) / RXs, (py - gy + RYs) / RYs);
            smp[k] = L < 0 ? 0 : L; if (L >= 0) any = true; sum += smp[k];
          }
          if (!any) continue;
          const rvt = rv(c, r); let gi, al;
          if (t < rvt || (t > tOut && r > topRow - 2.2) || (sh && sum < 3 && rnd(c * 5.1 + r * 9.3 + f) < .18)) {
            gi = SCRI[Math.floor(rnd(c * 7.3 + r * 3.1 + f * 1.7) * SCRI.length)]; al = .9;
          } else {
            const m = match(smp); gi = m & 255;
            if (rnd(c * 12.99 + r * 78.23 + step * 3.17) < .06) gi = (m >> 8) || gi;                        // line boil
            al = t - rvt < .06 ? 1 : clamp(.3 + 1.05 * sum / 6);
          }
          if (!gi) continue;
          ctx.globalAlpha = al; cell(gi, xc, yc);
        }
      }
    }
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    if (fa > 0) {                                                          // wajah emotikon
      let i0 = 0; for (let i = 0; i < B.face.length; i++) if (t >= B.face[i][0]) i0 = i;
      const [tc, str] = B.face[i0], dt = t - tc, scr = i0 > 0 && dt < 2 / 30, pop = 1 + (i0 > 0 ? .3 * Math.exp(-dt / .07) : 0);
      const ch = (c, k) => scr ? SCRF[Math.floor(rnd(f * 7.1 + k * 13.7) * SCRF.length)] : c;
      ctx.save(); ctx.translate(fx, fy); ctx.scale(sx * pop, sy * pop); ctx.globalAlpha = fa; ctx.fillStyle = LIME;
      ctx.font = `700 66px "${MONO}"`; ctx.fillText(ch(str[0], 0), -D / sx, -3); ctx.fillText(ch(str[2], 2), D / sx, -3);
      ctx.font = `700 48px "${MONO}"`; ctx.fillText(ch(str[1], 1), 0, 3);
      ctx.restore();
      for (const [tt, side] of B.tears) { const a = t - tt; if (a < 0 || a > .45) continue;
        ctx.globalAlpha = (1 - a / .45) * fa; ctx.fillStyle = LIME; ctx.font = `700 44px "${MONO}"`;
        ctx.fillText("'", fx + side * D * .96, fy + 40 + 90 * a + 1000 * a * a); }
    }
    if (t >= B.shock && t < B.sad + .15) {                                 // "!" kaget
      const sc = spring(t - B.shock, .38, .3);
      ctx.save(); ctx.translate(gx + .55 * RXs + 14, gy - 2 * RYs - 40); ctx.rotate(.12); ctx.scale(sc, sc);
      ctx.globalAlpha = 1 - inv(B.sad - .04, B.sad + .12, t); ctx.fillStyle = LIME; ctx.font = `700 96px "${MONO}"`; ctx.fillText('!', 0, 0); ctx.restore();
    }
    B.zz.forEach((tz, i) => { const a = t - tz; if (a < 0 || a > .6) return;
      ctx.globalAlpha = Math.sin(Math.PI * a / .6) * .8; ctx.fillStyle = IVORY; ctx.font = `700 ${32 + 12 * i}px "${MONO}"`;
      ctx.fillText(i ? 'Z' : 'z', gx + .5 * RXs + 26 + 60 * a, gy - 2 * RYs + 8 - 96 * a); });
    ctx.font = `400 28px "${MONO}"`;                                        // baris kode di lantai
    const yl = B.y - CH / 2, tint = c => '.()'.includes(c) ? GREY : IVORY, caret = c => { ctx.globalAlpha = 1; ctx.fillStyle = LIME; ctx.fillRect(B.x + c * CW - CW / 2 + 1, yl - CH / 2 + 2, CW - 2, CH - 4); };
    if (t < tIn + .45) {
      const n = t < B.type ? 0 : Math.min(inLen, 1 + Math.floor((t - B.type) * cps));
      ctx.globalAlpha = 1 - inv(enter, enter + .1, t); ctx.fillStyle = GREY; ctx.fillText('>', B.x + (c0In - 2) * CW, yl);
      for (let i = 0; i < n; i++) { const c = c0In + i; if (t >= rv(c, 0)) continue; ctx.globalAlpha = 1; ctx.fillStyle = tint(B.cmdIn[i]); ctx.fillText(B.cmdIn[i], B.x + c * CW, yl); }
      if (t < enter && (t >= B.type || Math.floor((t - B.caret) * 4.4) % 2 === 0)) caret(c0In + n);
    }
    if (t >= tOut + .2) {
      const n = t < tBk ? outLen : Math.max(0, outLen - Math.floor((t - tBk) * cps));
      for (let i = 0; i < n; i++) { const ti = tOut + .2 + .012 * i; if (t < ti) continue; const scr = t < ti + .07;
        ctx.globalAlpha = 1; ctx.fillStyle = scr ? IVORY : tint(B.cmdOut[i]);
        ctx.fillText(scr ? SCRF[Math.floor(rnd(f * 3.3 + i * 7.9) * SCRF.length)] : B.cmdOut[i], B.x + (c0Out + i) * CW, yl); }
      if (t >= tBk - .1 && t < B.end - .03 && (n > 0 || Math.floor((t - tGone) * 8) % 2 === 0)) caret(c0Out + n);
    }
    ctx.restore();
  }
  return { draw, async load() { await document.fonts.ready; atlas(); }, B };
}
```

==================================================
## FILE: IKHSAN-YOUTUBE/cara-rockstar-bikin-gta-6/STATE.md
==================================================
# cara-rockstar-bikin-gta-6 — STATE (fase: build semua bab → cek Studio Ikhsan)

Long-form 16:9 Indonesia, dari `aset/_template-longform`. Playbook: skill `studio-global`. Gaya **Season 3**: Aksa (maskot ASCII), Selam Detail, Foto Jadi Ruang (komponen `kit/s3.js`).

## Brief Ikhsan (2026-11-20)
- "garap video ini … teknik style baru season 3 … aksa maskot narator, tidak muncul terus … sfx aksa-sfx + new-sfx … bikin full semua bab sekaligus, di akhir gue cek di Studio".
- Naskah + aset Ahri: NARASI.md, assets/{kutipan,grafik,rockstar-resmi,cc,peta,vid,stok-situs}.
- VO Ahmad eleven_v4 sudah jadi: `audio/voiceover/gta_vo_ahmad_{01,03..09}` (tanpa 02).

## Keputusan
- Portal bab: "Peta Mini Waypoint" (`kit/portal.js`, minimap + rute lime ke pin bab berikutnya).
- Aksa ≤ 1× per bab, ≤ 4 s: peta (kaget "24 jam?!"), bab-1 cringe 212 GB, bab-2 mikir→sedih, bab-3 smug Spotify, bab-4 lompat Windah #1, puncak kaget→curiga Fire Stick, penutup dadah di CTA.
- Hit baru film ini: stk5, stk6, stk7 (tx/).
- Intro: struktur RNC "Satu Baris" versi ai-data-habis (leadT/tailT), hook = aerial malam Vice City → Deadline → Jason & Lucia "CUMA MAINAN", slab GTA 6, 3 bidang (SEHARI / SULIT DIPERCAYA / US$2,36 MILIAR · 24 JAM.), 6 baris sumber, judul diam "Cara Rockstar membangun MESIN UANG BERNAMA GTA 6". Label EPISODE dihapus (nomor episode = keputusan Ikhsan). Skor intro: pakai ulang ivs_score_intro (hemat kredit).
- Alat cek tanpa render: `tools/cek.py <bab> t… | --every N` → `build/cek/<bab>.jpg`.

## Bab
| Bab | VO | Durasi | Studio port | Status |
|---|---|---|---|---|
| intro | 01 | 47.7 | 8772 | dibangun + mix (cek still OK) |
| bab-peta | 03 | 44.2 | 8774 | dibangun + mix (Selam BIOSKOP→jam, Ruang MESIN UANG, peta Leonida 4 pin) |
| bab-1 | 04 | 185.2 | 8775 | SELESAI — siap cek Studio (0 error, mix OK; skyline dipakai 2×, 3 transisi buka gelap 0.1–0.5 s) |
| bab-2 | 05 | 123.15 | 8776 | SELESAI — siap cek Studio (0 error, mix OK) |
| bab-3 | 06 | 123.3 | 8777 | SELESAI — siap cek Studio (0 error, mix OK; klip klub ±80 s ada logo merek, hit ldr1 88.3 putih sesaat) |
| bab-4 | 07 | 181.3 | 8778 | SELESAI — siap cek Studio (0 error, mix OK; catatan: box S15 gelap, paket 212 GB kecil) |
| puncak | 08 | 84.2 | 8779 | SELESAI — siap cek Studio (0 error, mix OK; highlight BBC belum pas) |
| penutup | 09 | 40.9 | 8780 | SELESAI — siap cek Studio (0 error, mix OK; frame lime 0.0 = portal masuk kit) |

## Catatan terbuka
- Intro 6.5 s: "HOLLYWOOD" sedikit menimpa ujung judul Deadline (2 huruf).
- Hook cut-out papan Vice City (birefnet) bolong → diganti foto aerial malam; file lama di `intro/assets/hook/_lama/`.

## Revisi 1 (Ikhsan 2026-11-21: "benerin 7 catatan" + Aksa tak kelihatan + rupiah)
- **Aksa v2** (`kit/s3.js`, backup `.bak-20261121-aksa`): stay 5.5–7.5 s, s .75–.85, kedip otomatis, 2–3 ganti muka + say-line; say-line pindah ke atas kepala kalau mentok kanan; `tag` hanya di bab-peta ("AKSA · TEMAN NONTON KAMU"). 2× di bab ≥120 s (bab-1/2/3/4), 1× di peta/puncak/penutup.
- **Rupiah di layar (tidak diucap)**: kurs JISDOR BI 17 Nov 2026 Rp18.264/US$ (sumber kontan + databoks 12 Nov 2026). Format "≈ Rp43,1 triliun", ivory/abu (bukan lime), 0.3 s setelah angka US$, ≥2 s. Baris kurs 1× per stasiun.
  - intro: caption layar tetap kanan atas (23.4–26.2), Deadline h 172 (HOLLYWOOD lepas) · peta: counter Rp ikut US$ · bab-2: Rp144 miliar · bab-3: Rp36,5 T di headline Deadline · bab-4: Rp1,46 juta.
- Catatan 4 (logo klub, bab-3): hanya 15 frame bersih dipakai. Catatan 5 (box bab-4): diterangi + label "BOKS FISIK GTA VI".

## Berikutnya
0. Revisi 1 DONE 2026-11-21: 7 catatan + Aksa v2 + rupiah, semua bab 0 error + mix ulang, kit fix muka bangun (backup `kit/s3.js.bak-20261121-wake`). Usulan sisa: bab-1 176.8 klip logo di belakang 98 masih ramai (dim .74→.8); puncak 28–31 tanda "!" Aksa menimpa thumbnail S3; puncak S3 "US$5 JUTA" kini masuk 0.6 s sebelum diucap (perlu OK Ikhsan). MENUNGGU cek Studio Ikhsan.
1. DONE 2026-11-21 01:40 — semua bab 0 error + mix, 8 Studio nyala (8772, 8774–8780). Usulan perbaikan kecil di laporan: bab-1 166–169 teks Aksa "// tidak muat" mepet tepi kanan; bab-1 172 kartu 99 menimpa "hasil kerja keras itu"; bab-1 157–161 frame kosong ±3.5 s sebelum 212 GB.
2. Setelah OK Ikhsan: `sh tools/render_safe.sh` (render utama saja), captions.
3. Ledger: DONE 2026-11-21 (selam-detail-dive, foto-jadi-ruang, peta-mini-waypoint-portal, leonida-waypoint-flight, hits-stk5-7). Panen pustaka saat delivery.
4. Odoo: tanya project untuk catatan sesi; edig-prd (dokumentasi) setelah delivery.

## Render master 2026-11-21 — DONE 13:09
- out/cara-rockstar-bikin-gta-6_v1.mp4 (13:49, 1920×1080, 24 Mb/s) + build/captions_full.srt (211 cue). Fix: bab-4 film.js:401 arc radius Math.max(0,…) (backup .bak-20261121-render). Belum review/QA (tanya Ikhsan).
