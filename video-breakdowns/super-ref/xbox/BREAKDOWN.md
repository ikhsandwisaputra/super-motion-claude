# Bedah Teknis Super-Detail: `xbox` — "Why Xbox is Dying" (ColdFusion Style)

> **Kode Bukti Kejujuran Audit:**
> - `📏 terukur` = data eksak dari skrip analisis (`meta.json`, `cuts.json`, `audio_dna.json`, `eye_intro/dna.md`, `audio_spec_*.jpg`)
> - `👁 diamati frame` = inspeksi visual langsung pada 5 `intro_sheet`, 9 `macro_sheet`, 11 `strip` frame-by-frame, dan 18 `crop` resolusi penuh (`1280×720`)
> - `🎬 ditonton klip` = pengamatan gerak riil & audio langsung dari 5 klip MP4 bersuara (`clip_*.mp4`) via `read_file`
> - `💭 inferensi` = interpretasi teknis reverse-engineering AE/produksi & rekomendasi adaptasi studio

---

## 1. Ringkasan Eksekutif & Identitas DNA ColdFusion

### 1.1 Metadata & Metrik Terukur (`📏 terukur`)
- **Sumber video:** `YTDown.com_YouTube_Media_qV-JDd4V41k_Why-Xbox-is-Dying_002_720p.mp4` (`meta.json`)
- **Durasi total:** `1470.89 s` (`24 menit 30.89 detik`) · **Ukuran:** `138.26 MB`
- **Resolusi & Frame Rate:** `1280×720` @ `29.97 fps` · **Audio:** `44100 Hz`, Stereo (`2 ch`)
- **Catatan transparansi data:** Folder `eye_intro/` tersedia penuh (`dna.md`, `dna.json`, `dna_sheet.jpg`, `0–60 s @ 5 fps`), sedangkan `eye_mid/` **tidak ada** pada direktori sumber (`ls -la` mengonfirmasi tidak ditemukan). Analisis tengah & akhir video tetap dilakukan penuh lewat 9 `macro_sheet` (00:00–24:31), `cuts.json` (`mid_cv2` & `late_cv2`), 6 strip mid/late, 11 crop mid/late, serta 3 klip MP4 bersuara dari segmen bab 1 dan bab 4.

| Dimensi | Metrik Terukur (`eye_intro/dna.md`, `cuts.json`, `audio_dna.json`) | Makna Kreatif ColdFusion |
|---|---|---|
| **Ritme Intro (0–60 s)** | `28 shot`, median `1.0 s`, `3.67 cut/10 s`, `5 transisi` (`eye_intro`) | Hook pembuka rapat & padat bukti, tanpa potongan kacau |
| **Ritme 3 Menit Awal (`intro_cv2`)** | `64 cut`, `21.3 cut/menit`, median `1.0 s`, mean `2.77 s`, min `0.24 s`, max `16.0 s` | Campuran cepat di cold-open + napas baca saat masuk bukti/sponsor |
| **Ritme Pertengahan (`mid_cv2`, 10:18–12:18)** | `21 cut`, `10.5 cut/menit`, median `3.19 s`, mean `5.45 s`, `under_0_5s = 1` | **Sangat tenang & dokumenter** — tiap bukti diberi waktu cerna 3–6 detik |
| **Ritme Akhir (`late_cv2`, 19:07–21:07)** | `22 cut`, `11.0 cut/menit`, median `0.5 s`, mean `5.22 s`, max `23.12 s` | Kontras ekstrem: interview panjang (`23 s`) diselingi burst data/transisi |
| **Nilai & Kontras (`eye_intro`)** | `L median 25.2`, `kontras Δ59.4`, `rentang L 99.1`, `lumpur 22%` | **Dual-polarity sejati:** Obsidian gelap + ledakan White-Room bersih |
| **Warna & Disiplin Aksen (`eye_intro`)** | `6 field warna`, `ΔE antar shot 28.4`, `4 warna/frame`, **`1 aksen/frame`**, **`neon 0%`**, `halo 0.93%` | Anti-norak: maksimal 1 warna aksen fungsional per adegan, nol neon murahan |
| **Komposisi Ruang (`eye_intro`)** | `ruang kosong 36%`, `kosong melompong 4%`, `sesak 27%`, **`satu-bintang 69%`** | Fokus tunggal per layar — mata penonton langsung tahu apa yang harus dibaca |
| **Jejak Mata (`eye_intro`)** | `lompatan median 0.139`, `lompatan besar 11%` | Transisi titik fokus tetap terkunci di zona tengah-aman |
| **Dinamika Gerak (`eye_intro`)** | `burst 29%`, `hold 34%`, `punch 18.2×`, **`kamera hidup saat hold 63%`** | **Rumus Impulse → Hold murni:** masuk tegas, lalu melayang halus (tidak beku) |
| **Optik & Kebersihan (`eye_intro`)** | **`impact 1-frame = 0`**, **`strobo = 0`**, `kedip maks 2/s`, `pecah RGB 0.7px diam / 1.1px cepat` | **Anti-dar-der-dor:** kemewahan datang dari DOF, easing quintic, & grid presisi |
| **Audio Loudness (`audio_dna.json`)** | **`-15.9 LUFS`**, **`LRA 3.2 LU`**, `RMS median -20.6 dB`, `p95 -14.4 dB`, `silent <-48dB = 0.44%` | Broadcast-grade terkendali ketat; bed musik konsisten (`16.74%` di -48..-30 dB) |
| **Sinkronisasi Audio (`eye_intro`)** | `cut pas onset 59%`, `sub booms 189`, `hi transients 289` (0–180 s) | Lebih dari separuh perpindahan tepat di aksen kata / ketukan musik |

### 1.2 Mengapa Gaya ColdFusion Terasa "Mahal & Berwibawa"? (`👁` `🎬` `💭`)
Berbeda dari dokumenter hype bergaya *cut-paper* cepat atau editan viral yang mengandalkan *scale-slam* tiap 0.5 detik, **ColdFusion ("Why Xbox is Dying")** memancarkan aura **jurnalisme teknologi kelas Bloomberg/Netflix/Apple Keynote** melalui lima pilar ketat:
1. **Dual-Polarity Spatial World:** Dunia gelap obsidian (`#060709–#18191B`) dipakai untuk investigasi, krisis finansial, timeline PHK, dan arsip; sementara **Gallery White-Room** (`#ECEEEF–#FFFFFF`) dipakai untuk komparasi hardware, silsilah pendiri, pohon PHK, dan tabel keuangan. Pergantian gelap ↔ terang memberi *reset* perhatian biologis tanpa butuh efek ledakan.
2. **Evidence-First UI & OS Grammar:** Artikel berita, tweet, thread Reddit, hingga file gambar tidak dibuang ke kotak kartu generik — semuanya hadir sebagai **jendela sistem operasi tajam (`gta6_cd.jpg`, `rockstar.png`)**, halaman web **dimmed-focus dengan kursor stabilo coral**, atau **bidang 3D miring full-bleed** dengan *shallow depth-of-field*.
3. **Minimalist Kinetic Data Viz:** Angka bisnis tidak disajikan dalam paragraf atau chart Excel kaku, melainkan **metafora visual langsung**: glyph `$1` yang menguras habis 64% menjadi `-$0.64`, transisi komparasi `$20 Billion → -$500 Million` langsung di atas artikel Bloomberg redup, hingga *orthogonal org-tree* `20% workforce reduction` yang tergambar hidup searah kalimat narator.
4. **Uniform Chapter Portal Motif:** Kelima bab diikat oleh satu bahasa arsitektur identik — **Grid Perspektif 3D dengan Aberasi Kromatik RGB halus** membingkai *footage* hidup (atau kosong penuh di *Conclusion*), memberi struktur buku/film yang jelas sepanjang 24,5 menit.
5. **Restrained Easing + Warm Downtempo Audio:** Nihil *overshoot* memantul (`spring` berlebihan) dan nihil *1-frame strobe flash*. Semua pergerakan menggunakan `easeOutQuint` / `easeInOutCubic` yang mulus, dipadu narasi baritone tenang dan musik elektronik/Rhodes hangat yang memberi ruang napas di setiap pergantian bab.

---

## 2. Arsitektur Makro 24:31 (Peta Bab, Struktur Narasi & Ritme)

Hasil pemindaian penuh seluruh 5 `intro_sheet` (`00:00–02:59`) dan 9 `macro_sheet` (`00:00–24:30`) (`👁 diamati frame` + `🎬 ditonton klip`):

| Segmen / Bab | Rentang Waktu | Durasi | Motif Visual & Teknik Kunci yang Muncul | Karakter Pacing |
|---|---|---|---|---|
| **Cold Open Hook** | `00:00–01:55` | `1:55` | Iklan Xbox Alligator + panah putus-putus (`00:04`), artikel scroll + kursor stabilo coral (`00:08–00:12`), **OS-Window 3D stack** (`00:12–00:17`), Kotaku dark-mode headline (`00:22–00:26`), White-room gallery GTA VI (`00:31–00:41`), **Horizontal DOF Timeline** (`01:03–01:13`), **`$1` liquid-drain `-$0.64`** (`01:26–01:31`), paten iklan Xbox (`01:40–01:43`), **ColdFusion Volumetric Light-Beam Title** (`01:50–01:55`) | Cepat & padat bukti (`~21 cut/mnt`, median `1.0 s`) |
| **Bridge / Thesis Setup** | `01:55–02:16` | `0:21` | Kilas sejarah Xbox (`Nov 15`, Xbox One reveal), tombol `Subscribe` close-up, tablet pricing — transisi mulus ke topik langganan AI | Transisi naratif halus (cross-dissolve `0.4–0.6 s`) |
| **Sponsor (Mammouth.ai)** | `02:17–03:48` | `1:31` | Logo Mammouth cream canvas (`02:17`), screen-recording UI dark/light + cursor demo + CTA akhir | Clean SaaS demo |
| **Bab 1: *The Rise of a Legend*** | `03:49–07:53` | `4:04` | **Chapter Portal RGB-CA Grid + Halo live inset** (`03:49–03:51`), tanggal serif *March 1st, 1999* + **3D Tabletop Magazine Drop** (`Newsweek` → `PSM PS2`, `03:53–04:02`), **Doc Serif Quote** kutip amber (`04:50–04:55`), **4-Founder Isometric Grid Lineup** (`TED/OTTO/KEVIN/SEAMUS`, `05:05`), **Vertical White-Room Camera Pan → `DirectXbox` wordplay** (`05:08–05:15`), angka raksasa `1.5 Million` (`05:40`), badge kotak merah `1` (`06:05`), Xbox Live & sejarah akuisisi Bungie (`06:30–07:50`) | Sejarah dokumenter mengalir (`10–14 cut/mnt`) |
| **Bab 2: *Growing Pains*** | `07:54–10:13` | `2:19` | **Chapter Portal RGB-CA Grid** bernuansa merah (`07:55`), B-roll Xbox 360 & RRoD, Doc Serif Quote perpanjangan garansi (`09:15–09:20`), angka raksasa **`$1 Billion`** di atas 360 RRoD (`09:30`), angka raksasa coral **`$300 Million`** di atas kerumunan launch (`10:00`) | Dramatis & fokus narasi krisis |
| **Bab 3: *Faith Starts to Slip*** | `10:14–15:18` | `5:04` | **Chapter Portal RGB-CA Grid** (`10:15`), **White-Room 3-Console Lineup** (`360 / Slim / E`, `10:20–10:30`), Kinect & wawancara Don Mattrick (`10:35–11:25`), Doc Serif Quote (`11:30–11:40`), checklist merah `X No backwards capability` (`13:05`), **3D Tilted Article** Kinect (`13:20`), **3D Surface-Mapped Prices** (`$399` biru di atas PS4 / `$499` hijau di Xbox One, `13:30`), **Behind-Subject Name Reveal** (`Phil Spencer`, `14:40–14:45`), **Radial Studio Logo Galaxy** (`15:00`), quote ikonik *"We lost the worst generation to lose"* (`15:10–15:15`) | Ritme investigatif tenang (`mid_cv2`: `10.5 cut/mnt`, median `3.19 s`) |
| **Bab 4: *Introducing Asha Sharma*** | `15:19–22:39` | `7:20` | **Chapter Portal RGB-CA Grid** (`15:20`), **3D Tilted Dark-Mode The Verge** (`15:35`), lower-third gelap transparan (`15:50`), Reddit dark-mode coral highlight (`16:05–16:10`), **Forensic Monitor-Scanline Gamertag Callout** (`AMRAHSHSA ← Asha Sharma Gamerscore`, `16:15–16:25`), stempel tanggal `March 4th, 2026` (`16:30`), multi-beat Serif Quotes (`17:20–17:35`), OS-window comment card (`17:45`), Polygon 3D dark tilt (`17:50`), light-mode tweet highlight (`18:00–18:05`), kata tunggal `JUST` dengan lens flare (`18:30`), **Financial Comparison Glide `$20 Billion → -$500 Million`** (`18:56–19:07`), wawancara Bloomberg panjang (`19:20–20:22`), **Frosted White-Room Org-Tree `20% workforce reduction`** (`20:30–20:40`) → **Corporate Divested Studios Data Table** (`20:41–20:50`), artikel dark-mode highlight (`21:10–21:15`), angka coral `4%` (`21:25`), nama `Helen Chiang` (`22:20`) | Klimaks data & korporasi (`late_cv2`: `11.0 cut/mnt`, lonjakan bukti tajam di antara interview) |
| **Bab 5: *Conclusion* & Outro** | `22:40–24:31` | `1:51` | **Pure RGB-CA Perspective Grid Chapter Card** tanpa footage (`Conclusion`, `22:40`), montase *visual callback* (Xbox asli + Dreamcast `22:45`, **Alligator Xbox callback `22:50`** menutup lingkaran hook!), kartu tier Game Pass (`23:25`), artikel The Guardian (`23:40`), **Aerial Dusk Landscape + Logo `[3-bar] ColdFusion` Outro** (`24:05–24:31`) | Reflektif, simetris & sinematik |

---

## 3. Sistem Dual-Polarity Warna, Pencahayaan & Color Script

Data terukur `eye_intro/dna.md` (`📏`) mengonfirmasi karakter optik yang sangat disiplin: `L median = 25.2` (dominan gelap), `rentang L antar shot = 99.1` (kontras polaritas gelap ↔ putih penuh!), `kontras Δ59.4`, `4 warna/frame`, **`1 aksen/frame`**, dan **`neon 0% frame`**.

### 3.1 Palet Estimasi Hex per Polaritas (`👁 diamati frame` dari 18 crop penuh)

| Peran Warna | Estimasi Hex | Dipakai Di Mana | Fungsi Psikologis & Visual |
|---|---|---|---|
| **Void Obsidian (Portal / Outro)** | `#060709` – `#090A0B` | Grid bab, timeline, studio galaxy | Panggung kedalaman 3D tanpa distraksi |
| **Charcoal Surface (UI Dark)** | `#101113` – `#18191B` | BG OS-window, The Verge dark, Bloomberg scrim | Latar gelap "mahal" tidak rata hitam mati |
| **Dark Grid Hairline** | `#22252A` (plus RGB split `#D9483B`/`#36C96B`/`#3098E6`) | Latar timeline & portal bab | Memberi struktur ruang & perspektif 3D |
| **Warm Editorial Alabaster** | `#EBECEE` – `#ECEEEF` | Artikel web highlight, org-tree PHK | Alternatif putih anti-silau untuk bacaan panjang |
| **Gallery White-Room** | `#F7F7F8` – `#FFFFFF` | Lineup konsol 360, `DirectXbox`, tabel divested studios | Aura katalog Apple/museum produk & laporan resmi |
| **OS Chrome Grey** | `#D5D7DA` / `#D8D8D8` | Bezel & title bar `gta6_cd.jpg`, `rockstar.png` | Material netral tegas (0px radius) membingkai media |
| **Teks Utama Gelap / Terang** | `#111214` (on light) · `#F4F5F7` / `#FFFFFF` (on dark) | Seluruh headline, data, & label | Kontras baca >12:1, anti-buram |
| **Teks Redup / Dimmed Context** | `#B8B9BC` (light dim) · `#7A7F88` (dark sublabel) | Paragraf non-highlight & tahun di spoke galaxy | Mengarahkan mata 100% ke elemen aktif |
| **Aksen 1 — Crisis Coral / Alert Red** | `#EBAC99` (stabilo) · `#F05A28` (node timeline) · `#EF5350` / `#E84C3D` (kerugian) | Stabilo artikel, token timeline PHK, `-$0.64`, `-$500 Million`, panah `AMRAHSHSA` | **Aksen naratif utama** untuk masalah, penurunan, & investigasi |
| **Aksen 2 — Xbox / Financial Emerald** | `#5CD62B` (`$499`) · `#2EE85A` (`$20 Billion`) · `#1F8A3B` (tabel revenue) | Nilai investasi, harga Xbox, revenue studio | Penanda topik Xbox & angka positif/modal besar |
| **Aksen 3 — PlayStation Blue / Tech Cyan** | `#2389E8` (`$399`) · `#5AE2B8` (aksen Verge) | Harga PS4, aksen kompetitor & UI tech | Kontras instan melawan hijau Xbox |
| **Aksen 4 — Editorial Amber Quote** | `#E68A38` / `#F5A623` | Tanda kutip `“` `”`, nama pendiri `TED/OTTO` | Hangat & manusiawi di tengah dokumen dingin |

### 3.2 Teknik Pencahayaan & Atmosfer Khas ColdFusion (`👁` `🎬`)
- **80–87% Dynamic Documentary Scrim (Bukan Latar Hitam Polos):** Setiap kali angka besar (`$1`, `$20 Billion`) atau headline (`Kotaku`) muncul, footage/artikel di belakangnya **tidak dipotong hilang**, melainkan diredupkan ke luminansi `13%–20%` + blur ringan (`4–6 px`) sehingga gerakan/konteks dokumen asli tetap terasa hidup di balik data.
- **Frosted Ghost Backdrop di White-Room:** Pada `crop_layoff_branch_t1239.00s.jpg`, latar `20% workforce reduction` menyimpan bayangan buram banner Xbox sebelumnya (`opacity ~0.18`, `blur ~18px`) di balik alabaster `#ECEEEF`. Hasilnya terasa organik & berlapis, bukan slide PowerPoint putih kosong.
- **Vignette Spot Studio:** Pada adegan `March 1st, 1999` + drop majalah (`clip_ch1_open`), latar abu-abu hangat memakai *radial spotlight gradient* (`#EBEAE6` tengah → `#B0AEA8` pinggir) yang mensimulasikan meja foto studio sungguhan.
- **Warm Edge Glow + Chromatic Grid Dispersion:** Di portal bab (`crop_ch1_card`, `crop_ch5_conclusion`), sudut kiri atas grid memancarkan cahaya hangat redup (`#5A2810` subtle bleed) sementara garis grid memecah ke kanal R/G/B `±2.5–4 px` — menghasilkan nuansa optik lensa anamorfik tanpa melanggar batas `neon 0%`.

---

## 4. Anatomi Tipografi, Grid & Hirarki Editorial

Hasil pemeriksaan 18 full-res crop (`👁 diamati frame`):

| Kelas Tipografi | Estimasi Font / Padanan Studio | Berat & Gaya | Contoh Penggunaan | Perlakuan & Detail Khas |
|---|---|---|---|---|
| **1. Condensed Display (Hero & Bab)** | `DIN Condensed Bold` / `Oswald` / `Barlow Condensed SemiBold-Bold` | Bold (bab) · Light/Regular (angka & timeline) | `The Rise of a Legend`, `Conclusion`, `3,200 people fired`, `$20 Billion`, `-$500 Million`, `20%`, `Slim / E` | Tracking ketat (`-0.01em` s/d `0em`), leading rapat (`1.05–1.10`), tinggi huruf ramping agar angka miliaran muat megah tanpa memakan lebar layar |
| **2. Clean Neo-Grotesk / Geometric Sans** | `Inter` / `Helvetica Neue` / `SF Pro Display` / `Plus Jakarta Sans` | SemiBold–Bold (judul) · Regular (UI) | Headline `Kotaku`, `gta6_cd.jpg`, `rockstar.png`, logo `ColdFusion`, tabel `Divested Xbox Studios` | Legibilitas UI maksimal; pada `Kotaku`, kata judul game (*`GTA 6`*) diberi *italic* halus untuk ritme editorial |
| **3. Classical Editorial Serif (Quote)** | `Playfair Display` / `EB Garamond` / `Libre Baskerville` | Regular (utama) · Italic (tanggal `March 1st, 1999`) | `"They just laughed their asses off..."`, `"We lost the worst generation..."` | Tanda kutip `“` `”` diwarnai **amber `#E68A38`**, badan teks `#FFFFFF`, `text-shadow: 0 2px 12px rgba(0,0,0,0.85)`, rata tengah di safe-zone `65%` lebar layar |
| **4. Technical Micro-Annotation** | `Barlow Condensed Light/Italic` / `IBM Plex Sans` | Light / Italic, kecil (`11–18 px` di 720p) | `-$0.64`, `Xbox's investment in 5 years`, `est. 2010`, `Asha Sharma Gamerscore`, `Game Informer` | Selalu dipasangkan dengan garis petunjuk tipis (`1px` caliper bracket, jari-jari hub, atau panah brush merah) |

### Aturan Disiplin Tipografi ColdFusion (`👁` `💭`)
- **Zero Bordered Text Boxes:** Tidak ada satu pun judul bab, kutipan, atau angka stat yang dikurung dalam kotak ber-border / *rounded pill card*. Pemisahan dari latar murni lewat **scrim gelap terukur** atau **ruang putih luas**.
- **Kontras Skala 3:1 hingga 5:1:** Lihat `20%` (`~96px`) vs `workforce reduction` (`~32px`), atau `$20 Billion` (`~84px`) vs `Xbox's investment in 5 years` (`~24px`) — hierarki angka vs konteks langsung terbaca dalam 200 milidetik.
- **Line-Accurate Highlighting:** Stabilo coral (`crop_cursor_highlight_t0010.60s.jpg`) membungkus presisi hanya kalimat target (`This November, XBOX is heading to Florida`), **diperkuat oleh reduksi kontras teks sisanya menjadi ~32%** agar fokus visual mutlak.

---

## 5. Bedah Presisi Frame-by-Frame: 11 Resep Motion Ikonik

Seluruh resep di bawah diamati langsung dari contact sheet frame-by-frame (`strip_*`, stride 2 = tiap 2 frame pada `29.97 fps`, label `f00` = frame absolut dari `t0`) dan diverifikasi dengan pemutaran klip MP4 (`👁 diamati frame` + `🎬 ditonton klip`).

### Resep #1 — Web Scroll + Dimmed Focus + Cursor-Driven Coral Highlight
- **Timestamp:** `00:08.50 – 00:11.24` · **Bukti:** `deep/strip_cursor_hl_t0008s.jpg`, `deep/crop_cursor_highlight_t0010.60s.jpg`, `deep/clip_intro_hook_t0000s.mp4`
- **Resep per frame:**
  - `f00–f10 (+0.00s..+0.33s)`: Halaman press release Xbox Wire melakukan **vertical scroll ke atas** (`easeOutQuart`), menggeser foto hero Alligator keluar ke tepi atas sehingga paragraf pembuka masuk ke tengah layar (`y ≈ 38%`).
  - `f12–f22 (+0.40s..+0.73s)`: Lapisan hero atas tertutup **dim mask abu-abu translucent (`opacity 0 → 0.55`)**, sementara teks paragraf non-target sudah diredupkan (`#B8B9BC`). Kamera mulai slow dolly-in (`scale 1.00 → 1.15`).
  - `f18 (+0.60s)`: Kursor tangan putih ber-stroke hitam (`#FFF / 2px #111`) mendarat di huruf `T` pada *"This November..."*.
  - `f20–f54 (+0.67s..+1.80s, durasi 1.13 s = 34 frame)`: Kursor meluncur lurus ke kanan (`easeInOutQuad`) menarik kotak stabilo coral (`#EBAC99`, `mix-blend-mode: multiply` atau layer di belakang teks hitam tajam `#1D1D1F`): `f20` *"This"*, `f26` *"This November,"*, `f32` *"This November, XBOX"*, `f40` *"...is heading"*, `f48` *"...to Florida"*, `f54` penuh 100%.
  - `f54–f82 (+1.80s..+2.74s)`: **Active Hold (`0.94 s`):** Kursor diam di ujung kata *"Florida"* sementara kamera melanjutkan micro-zoom ~3% agar layar tetap bernapas.

### Resep #2 — Seamless Light-to-Dark Transition + OS-Window 3D Cascade Stack
- **Timestamp:** `00:12.20 – 00:14.74` · **Bukti:** `deep/strip_oswin_stack_t0012s.jpg`, `deep/crop_oswin_cards_t0014.50s.jpg`, `deep/clip_intro_hook_t0000s.mp4`
- **Resep per frame:**
  - `f00–f12 (+0.00s..+0.40s, 12 frame)`: Saat halaman artikel masih terlihat terang, **Window 1 (`gta6_cd.jpg`)** berbingkai abu-abu `#D5D7DA` sudut `0px` (title bar 38px, kontrol `— □ X`) **meluncur NAIK dari bawah layar** (`translateY: +420px → 0`, `easeOutQuint`, tanpa pantulan) ke posisi kiri-tengah. Tepat sinkron dengan kata VO *"Grand Theft Auto"* + bunyi micro-pop lembut (`🎬`).
  - `f08–f24 (+0.27s..+0.80s, 16 frame)`: Secara paralel, latar belakang artikel **cross-dissolve ke scrim obsidian `#18191B` (`opacity 0 → 0.93`)**, menyisakan siluet samar artikel (~7%) di belakang jendela agar ruang tetap berdimensi.
  - `f14–f28 (+0.47s..+0.93s)`: Window 1 melambat halus dan bergeser mikro ke kiri-atas (`-18px X, -12px Y`) memberi ruang komposisi.
  - `f28–f44 (+0.93s..+1.47s, 16 frame)`: Tepat pada kata VO *"or Rockstar"*, **Window 2 (`rockstar.png`, berisi video neon R★ hidup!)** meluncur naik dari tepi bawah (`easeOutQuint`) dengan offset kaskade desktop (`+75px X, +65px Y` relatif terhadap Window 1) + drop shadow lembut (`0 18px 40px rgba(0,0,0,0.55)`) yang menimpa Window 1.
  - `f44–f76 (+1.47s..+2.54s)`: Kedua jendela melayang bersamaan dengan zoom kamera super halus (`1.00 → 1.04×`).

### Resep #3 — Dark-Mode Blurred Headline Reveal (Kotaku — Zero-Box Scrim)
- **Timestamp:** `00:21.20 – 00:23.34` · **Bukti:** `deep/strip_kotaku_card_t0021s.jpg`, `deep/crop_kotaku_headline_t0023.50s.jpg`
- **Resep per frame:**
  - `f00–f22 (+0.00s..+0.73s)`: Footage penuh expo GTA VI berjalan normal dengan dolly-in lambat.
  - `f24–f36 (+0.80s..+1.20s, 12 frame = 0.40 s)`: Scrim gelap naik halus (`opacity 0 → 0.80`) + blur ringan di latar; bersamaan, grup tipografi **Kotaku** (logo kuning `#F4C424` + headline putih bold 2 baris + subjudul abu `#A0A4AA`) melakukan **editorial fade-in + settle skala halus** (`opacity 0 → 1`, `scale 0.98 → 1.00`, `easeOutCubic`).
  - `f36–f64 (+1.20s..+2.14s+)`: Hold baca bersih ~4 detik; kerumunan expo tetap bergerak redup di belakang teks (`kamera hidup saat hold`).

### Resep #4 — Horizontal Dark-Grid Timeline + Traveling Orange Token + Shallow DOF
- **Timestamp:** `01:02.50 – 01:13.00` · **Bukti:** `deep/strip_timeline_pan_t0062s.jpg`, `deep/crop_timeline_ui_t0067.50s.jpg`, `deep/clip_timeline_flow_t0062s.mp4`
- **Resep per frame:**
  - `f10–f24 (+0.33s..+0.80s, 14 frame)`: Cross-dissolve mulus dari footage *Gears of War* ke panggung timeline obsidian `#090A0B` ber-grid perspektif diagonal + rel horizontal `2px #E8EAEE`.
  - `f24–f40 (+0.80s..+1.33s)`: Node 1 (`New Xbox CEO Joins` + video Bloomberg hidup di atas rel) aktif ditandai **kotak oranye `#F05A28` di dalam bingkai garis putih `34×34px` sedikit offset**.
  - `f42–f56 (+1.40s..+1.87s, 14 frame = 0.47 s)`: **Mekanisme Traveling Token (`🎬`):** Kotak oranye `#F05A28` **melepaskan diri dari soket Node 1 dan meluncur cepat di sepanjang garis rel ke kanan** (`easeInOutCubic`), lalu mengunci tepat di dalam soket kosong Node 2 (`3,200 people fired`) tepat pada `f56` (kata VO *"3,200 jobs"*).
  - `f42–f74 (+1.40s..+2.47s, 32 frame = 1.07 s)`: Kamera 3D ikut melakukan **panning horizontal ke kanan (`world.x` bergeser kiri)** sehingga Node 2 tiba di pusat zona tajam, sementara Node 1 di kiri dan Node 3 (`4 Studios Closed`) di kanan mengalami **blur lensa DOF progresif** (`crop_timeline_ui_t0067.50s.jpg`).
  - Pola terulang identik pada `01:06.1` (Node 2 → Node 3 `4 Studios Closed`) dan `01:08.0` (Node 3 → Node 4 `COO leaves in 3-months` + foto Sarah Bond di atas rel).

### Resep #5 — Giant Typographic Liquid-Drain Stat Gauge (`$1` → `-$0.64`)
- **Timestamp:** `01:25.20 – 01:28.34` · **Bukti:** `deep/strip_dollar_drain_t0085s.jpg`, `deep/crop_dollar_gauge_t0088.50s.jpg`
- **Resep per frame:**
  - `f16–f28 (+0.53s..+0.93s, 12 frame)`: Footage wawancara Asha Sharma diredupkan drastis ke luminansi ~13% (`scrim 0 → 0.87`) + blur ~4px.
  - `f28–f42 (+0.93s..+1.40s, 14 frame)`: Glyph raksasa **`$1`** (`fill #D4D4D8` perak-putih + `stroke 1.5px #D6D8DC`) dan kaliper siku kanan `-$0.64` muncul lewat fade-in bersih (`opacity 0 → 1`).
  - `f44–f54 (+1.47s..+1.80s, 10 frame = 0.33 s)`: Warna isi `$1` berubah halus dari perak `#D4D4D8` → merah bahaya `#EF5350` (sinyal peringatan sebelum turun).
  - `f54–f76 (+1.80s..+2.54s, 22 frame = 0.74 s)`: **Liquid Drain Top-Down Wipe:** Masker horizontal turun dari `100%` tinggi huruf menuju `36%` tersisa (`easeOutExpo` — jatuh cepat di `f54–f62`, melambat presisi di `f64–f76`), mengosongkan 64% bagian atas menjadi **outline wireframe kosong `#D6D8DC`** sementara 36% bagian bawah tetap terisi padat `#EF5350`, sejajar persis dengan kurung siku `-$0.64`.

### Resep #6 — ColdFusion Volumetric Light-Beam + Anamorphic Chromatic De-Blur Title
- **Timestamp:** `01:49.50 – 01:52.44` · **Bukti:** `deep/strip_cf_title_t0109s.jpg`
- **Resep per frame:**
  - `f22–f28 (+0.73s..+0.93s, 6 frame)`: Footage arsip eskalator turun cepat ke hitam pekat `#050608`.
  - `f28–f40 (+0.93s..+1.33s, 12 frame = 0.40 s)`: Wordmark `ColdFusion` masuk dari kondisi **directional horizontal blur berat + pemisahan kanal RGB anamorfik (`cyan -14px`, `red +14px`)** di `f28`, lalu menyatu cepat ke fokus tajam putih `#FFFFFF` di `f40` (`easeOutQuart`).
  - `f32–f88 (+1.07s..+2.94s+)`: Tiga pilar cahaya volumetrik diagonal (putih hangat di atas, pantulan biru navy lembut di lantai bawah) **menyapu lambat dari kiri ke kanan** di belakang logo — memberi kesan panggung sinema teknologi modern.

### Resep #7 — RGB-CA Perspective Grid Chapter Portal + Living Inset & Cross-Dissolve Exit
- **Timestamp:** `03:48.50 – 03:51.44` (plus `07:55`, `10:15`, `15:20`, `22:40`) · **Bukti:** `deep/strip_ch1_portal_t0228s.jpg`, `deep/crop_ch1_card_t0230.50s.jpg`, `deep/crop_ch5_conclusion_t1360.00s.jpg`, `deep/clip_ch1_open_t0227s.mp4`
- **Resep per frame:**
  - `f00–f70 (hold 3.5 s total dengan musik breather tanpa VO, 🎬)`: Grid perspektif 3D dengan aberasi kromatik RGB (`±3px`) bergeser super pelan di sekeliling bingkai 80%×81%; di dalamnya footage Halo tetap hidup bergerak lambat dengan tag sumber `Game Informer` (kiri atas) dan judul bold putih `The Rise of a Legend` di tengah.
  - `f72–f88 (+2.40s..+2.94s, 16 frame = 0.54 s)`: Cross-dissolve mulus ke kanvas studio abu-abu hangat (`#EBEAE6` radial vignette) memunculkan stempel tanggal italic serif **`March 1st, 1999`** tepat saat VO masuk kembali.

### Resep #8 — 3D Tabletop Magazine Z-Drop (Physical Paper Slap)
- **Timestamp:** `03:52.00 – 03:59.00` · **Bukti:** `deep/clip_ch1_open_t0227s.mp4` (`🎬 ditonton klip`)
- **Resep gerak (diamati langsung di klip 30fps):**
  - `03:52.0–03:53.0`: Tanggal `March 1st, 1999` bertahan di meja studio *radial spotlight*.
  - `03:53.0–03:53.3 (~0.25 s = 7–8 frame)`: Pada kata *"Bill Gates"*, sampul majalah **Newsweek** jatuh dari ketinggian kamera Z ke atas meja (`scale 1.55 → 1.00`, `rotateZ -24° → -14°`, motion blur vertikal nyata saat jatuh, mendarat di atas teks tanggal dengan bayangan jatuh realistis, `easeOutQuart`), lalu bergeser/melayang amat halus (`scale 1.00 → 1.04`).
  - `03:56.8–03:57.1 (~0.25 s = 7–8 frame)`: Pada kata *"PlayStation"*, sampul **PSM PlayStation 2** jatuh menimpa tepat di atas Newsweek (`rotateZ +6° → -2°`, bayangan bertumpuk di atas Newsweek) disertai **SFX tepukan kertas/majalah organik (`paper slap`)** yang tajam namun tidak memekakkan telinga!

### Resep #9 — Continuous White-Room Vertical Camera Pan (Founders → `DirectXbox`)
- **Timestamp:** `05:08.50 – 05:11.64` · **Bukti:** `deep/strip_directxbox_t0308s.jpg`, `deep/crop_founder_lineup_t0305.00s.jpg`
- **Resep per frame:**
  - `f00–f18 (+0.00s..+0.60s, 18 frame)`: Alih-alih *cut* patah, seluruh kanvas White-Room bertekstur kertas/grid halus melakukan **panning vertikal ke atas (`world.y` turun ke bawah)** dengan kurva `easeInOutCubic`: ke-4 potret pendiri (`TED, OTTO, KEVIN, SEAMUS`) terdorong mulus keluar tepi bawah sementara logotype **`Microsoft DirectXbox`** (dengan `box` berwarna hijau lime Xbox) masuk dari tepi atas dan mengunci di tengah layar pada `f20`.
  - `f20–f94 (+0.67s..+3.14s)`: Hold baca bersih dengan drift mikro kamera.

### Resep #10 — Financial Contrast Glide (`$20 Billion` → `-$500 Million` over Live Evidence)
- **Timestamp:** `18:56.00 – 19:07.00` · **Bukti:** `deep/strip_fin_compare_t1138s.jpg`, `deep/strip_fin_arrow_t1141s.jpg`, `deep/crop_fin_20b_500m_t1144.00s.jpg`, `deep/clip_fin_climax_t1136s.mp4`
- **Resep per frame:**
  - `18:56.8–18:57.3 (~14 frame)`: Artikel Bloomberg India diredupkan (`scrim 0 → 0.84`) tepat pada kata *"20 billion dollars"*; **`$20 Billion` (`#2EE85A`) + `Xbox's investment in 5 years`** fade-in di pusat layar (`x = 50%`).
  - `f20–f62 di strip_fin_arrow (19:02.17–19:03.57, 42 frame = 1.40 s)`: Saat narator masuk ke *"annual hardware revenue fell by..."*, blok `$20 Billion` **meluncur anggun ke kiri (`x: 50% → 21%`, `easeInOutCubic`)** membuka ruang kanan secara dramatis tanpa memotong latar Bloomberg.
  - `f82–f92 (19:04.24–19:04.57, 10 frame = 0.33 s)`: Tepat pada *"nearly 500 million dollars"*, panah merah **`→`** (`#E84C3D`) + **`-$500 Million`** + **`Xbox's revenue fall`** fade-in di sisi kanan.
  - `19:06.5`: Setelah *"unavoidable"*, scrim terangkat kembali (`0.84 → 0`) menampilkan artikel Bloomberg semula — menutup narasi secara elegan.

### Resep #11 — Frosted Branching Org-Tree (`20%`) → Smooth Dissolve ke Corporate Data Table
- **Timestamp:** `20:30.00 – 20:44.00` · **Bukti:** `deep/strip_layoff_tree_t1232s.jpg`, `deep/crop_layoff_branch_t1239.00s.jpg`, `deep/crop_studio_table_t1245.00s.jpg`, `deep/clip_layoff_orgtree_t1230s.mp4`
- **Resep per frame:**
  - `20:30.0–20:31.2`: `20% / workforce reduction` tampil di tengah kanvas alabaster `#ECEEEF` berlatar *ghost blur* banner Xbox.
  - `20:31.2–20:32.2 (~30 frame = 1.0 s)`: Blok `20%` naik ke atas (`translateY: 0 → -115px`, `easeOutQuart`) sambil garis vektor hitam `1.5px` menggambar **bracket T ortogonal dari tengah ke kiri & kanan** (`stroke-dashoffset` progresif).
  - `f48–f62 di strip_layoff_tree (20:33.60–20:34.07, 14 frame = 0.47 s)`: Cabang kiri **`3,200 roles (FY 2027)`** fade-in sinkron dengan ucapan *"3,200 roles over fiscal year 2027"*.
  - `20:36.2–20:37.0 (~24 frame)`: Cabang kanan **`1,600 roles (Immediate)`** fade-in sinkron dengan ucapan *"1,600 employees would be axed... immediately"*.
  - `20:39.5–20:41.0 (1.5 s)`: Cross-dissolve lembut ke tabel korporasi putih **`Divested Xbox Studios: Notable Titles & Performance`** (header navy `#0C1F38`, logo studio asli, revenue hijau `#1F8A3B`) yang melakukan **slow horizontal camera pan** melintasi kolom tabel!

---

## 6. Katalog Arketipe Visual Layer-by-Layer (7-Layer Stack Blueprint)

Setiap arketipe visual utama ColdFusion dipecah ke standar **7 lapis produksi** agar mudah direplikasi 1:1 antara **Ahpo** dan **Ahtor**:

### Arketipe A: OS-Window 3D Cascade Stack (`00:12–00:17`, `17:45`)
1. **BG:** Scrim obsidian `#18191B` (`opacity 0.93`) di atas layar sebelumnya (artikel web tersisa ~7% sebagai tekstur kedalaman).
2. **Atmosfer/Particles:** Nihil partikel bising; kedalaman murni dari lapisan bayangan & sisa latar redup.
3. **Midground:** Window 1 (`gta6_cd.jpg`), bingkai abu `#D5D7DA` (`0px` radius, 12px bezel, 38px header bar, teks bold kiri + ikon `— □ X` kanan).
4. **Cutout/Subjek:** Media foto/video hidup di dalam viewport tiap jendela (video neon Rockstar di Window 2 tetap bergerak!).
5. **Teks/Evidence:** Nama file deskriptif kecil (`gta6_cd.jpg`, `rockstar.png`) bertindak sebagai label konteks organik (menggantikan caption kaku!).
6. **Foreground Blur/Shadow:** Multi-pass soft drop shadow (`0 18px 40px rgba(0,0,0,0.55)`) jatuh dari Window 2 ke atas Window 1.
7. **Post-Grade:** Micro dolly-in `1.00 → 1.04×`, kontras bersih tanpa vignette berlebih, watermark `ColdFusion` kanan bawah.

### Arketipe B: Cursor-Driven Dimmed-Focus Article (`00:08–00:12`, `16:05–16:10`, `18:00–18:05`, `21:10–21:15`)
1. **BG:** Halaman web/artikel asli beresolusi tinggi (mode terang `#EBECEE` atau mode gelap `#121417` di atas pola logo samar).
2. **Atmosfer/Particles:** Lapisan veil/masker lembut meredupkan seluruh area non-target (teks sekitar turun ke ~32% kontras di light mode, atau tertutup vignette gelap di dark mode).
3. **Midground:** Elemen artikel (foto hero di atas digelapkan `opacity 0.55` saat scroll selesai).
4. **Cutout/Subjek:** Lapisan teks kalimat kunci yang dipertahankan 100% tajam (`#1D1D1F` / `#FFFFFF`) di atas pita stabilo.
5. **Teks/Evidence:** Pita stabilo coral `#EBAC99` (light) atau `#E86F51` (dark) yang memanjang dari kiri ke kanan presisi per baris (`clip-path` / `scaleX`).
6. **Foreground:** Kursor tangan/panah vektor tajam (`#FFF` fill, `2px #111` stroke) mengikuti ujung depan pita stabilo dengan bayangan mikro.
7. **Post-Grade:** Slow camera push-in `1.00 → 1.15×` + subtle 3D tilt (opsional pada varian dark mode `21:10`).

### Arketipe C: Horizontal DOF Timeline + Traveling Token (`01:03–01:13`)
1. **BG:** Void obsidian `#090A0B`.
2. **Atmosfer/Grid:** Bidang 3D perspektif diagonal tipis (`#22252A`) dengan bias hangat oranye samar di tepi kiri & dingin abu di kanan.
3. **Midground:** Rel horizontal `2px #E8EAEE` dengan *tapered glow* halus di sekitar titik simpul + kotak soket hollow `28×28px`.
4. **Cutout/Subjek:** Video/foto peristiwa (Asha Sharma Bloomberg, Sarah Bond Web Summit) terpasang tepat di atas/bawah rel tanpa bingkai tebal.
5. **Teks/Evidence:** Label condensed light `#F4F5F7` + outer glow halus (`6px rgba(255,255,255,0.22)`), ditambah **Token Oranye `#F05A28`** yang meluncur antar soket.
6. **Foreground DOF:** Kamera 3D dengan *shallow Depth-of-Field* menjaga node tengah 100% tajam dan memburamkan node kiri/kanan secara alami.
7. **Post-Grade:** Vignette tepi halus, `0%` strobo, panning sinematik `easeInOutCubic`.

### Arketipe D: RGB-CA Perspective Grid Chapter Portal (`03:50`, `07:55`, `10:15`, `15:20`, `22:40`)
1. **BG:** Pitch black `#060709`.
2. **Atmosfer/Grid:** Lantai/dinding wireframe 3D miring (`rotateX ~58°`, `rotateZ ~-18°`) dipisah ke 3 kanal RGB (`R -2.5px`, `G 0`, `B +2.5px`) + radial edge blur + warm amber glow samar di kiri atas (`#5A2810`).
3. **Midground:** Jendela footage 16:9 terpotong rapi (`80% × 81%` viewport, sudut `0px`) dengan video hidup bergerak pelan (dihilangkan total di bab `Conclusion` agar terasa final).
4. **Cutout/Subjek:** Subjek video di dalam jendela diredupkan ~20–30% dan diberi tint tematik per bab (netral/hijau di Bab 1, merah krisis di Bab 2).
5. **Teks/Evidence:** Judul bab bold condensed `#FFFFFF` tepat di pusat + kredit sumber kecil (`Game Informer`) kiri atas inset.
6. **Foreground:** Drop shadow halus di bawah teks judul (`0 4px 20px rgba(0,0,0,0.65)`).
7. **Post-Grade:** Hold tenang `3–3.5 s` dengan musik breather penuh, keluar lewat cross-dissolve `0.54 s`.

### Arketipe E: Typographic Liquid-Drain Gauge & Financial Contrast (`01:26–01:31`, `18:56–19:07`)
1. **BG:** Footage dokumenter atau artikel sumber (wawancara CEO / Bloomberg).
2. **Atmosfer/Scrim:** Scrim hitam `84%–87%` + Gaussian blur `4px` agar latar tetap hidup secara subliminal.
3. **Midground:** Glyph wireframe stroke `1.5px #D6D8DC` (untuk `$1`) atau angka utama `#2EE85A` (`$20 Billion`).
4. **Cutout/Subjek:** Lapisan fill `#EF5350` ter-klip ke siluet huruf yang turun dari 100% → 36% (`easeOutExpo`), atau pasangan kontras `→ -$500 Million` di kanan.
5. **Teks/Evidence:** Kaliper siku teknis `1px #A0A4AB` + label `-$0.64` / sublabel condensed putih `Xbox's investment in 5 years`.
6. **Foreground:** Nihil distraksi; fokus 100% tunggal.
7. **Post-Grade:** Scrim dapat diangkat kembali ke 0% untuk menutup kembali ke artikel sumber.

### Arketipe F: White-Room Product Lineup, Tabletop Drop & Org-Tree (`03:55–04:02`, `05:05–05:15`, `10:20–10:30`, `20:30–20:50`)
1. **BG:** Alabaster `#ECEEEF` / White-Room `#FFFFFF` dengan *radial studio spotlight* atau *isometric light-grid* (`rgba(0,0,0,0.045)`) atau *frosted ghost blur* (`opacity 0.18, blur 18px`).
2. **Atmosfer:** Bayangan lantai elips realistis di bawah hardware (`radial-gradient` blur `22px`, `rgba(0,0,0,0.28)`) atau bayangan melayang `40px` di bawah kartu potret pendiri.
3. **Midground:** Garis pohon ortogonal `1.5px #1C1D20` (org-tree) atau tabel zebra korporat (`#0C1F38` header + `#F6F8FA` baris genap).
4. **Cutout/Subjek:** Cutout konsol super bersih (`360 / Slim / E`), sampul majalah utuh jatuh dari Z-height (`Newsweek`, `PSM`), atau logo studio resmi beresolusi vektor.
5. **Teks/Evidence:** Label condensed tipis hitam (`Slim`, `E`, `20%`, `3,200 roles`) atau angka revenue hijau `#1F8A3B`.
6. **Foreground:** Motion blur natural pada fase turun majalah (`7–8 frame`).
7. **Post-Grade:** Transisi antar ide di dunia terang memakai **Continuous Camera Pan** (vertikal atau horizontal) atau **slow dissolve `1.2–1.5 s`**.

### Arketipe G: 3D Surface-Mapped Hardware Callout & Forensic Monitor UI (`13:30`, `15:00`, `15:35`, `16:15`)
1. **BG:** Foto produk hardware penuh (PS4 bertumpuk di atas Xbox One), atau gelap pekat (`#0C0D0F` untuk Radial Studio Galaxy), atau artikel dark-mode full-bleed (`The Verge`).
2. **Atmosfer/Texture:** Pada `AMRAHSHSA` (`16:15`), overlay **vertical RGB aperture-grille scanlines** (`2px` repeating dark vertical stripes `~25%` + tint teal-indigo) mengubah screenshot biasa jadi layar monitor forensik hidup!
3. **Midground:** Jari-jari radial `1px rgba(255,255,255,0.14)` + label tahun miring (`2002`, `2014`, `2020`) di hub galaxy.
4. **Cutout/Subjek:** Teks harga `$399` (biru `#2389E8`, `rotateX 58°, rotateZ -14°`) & `$499` (hijau `#5CD62B`, `rotateY -8°`) diproyeksikan langsung menempel pada bidang plastik konsol!
5. **Teks/Evidence:** Panah brush merah `#E8452A` + italic `Asha Sharma Gamerscore`, atau bidang 3D artikel The Verge (`rotateY -16°, rotateX 8°, rotateZ 4°`).
6. **Foreground:** Shallow DOF halus di ujung bidang miring.
7. **Post-Grade:** Sedikit penurunan saturasi/kontras pada teks 3D-mapped agar menyatu dengan pencahayaan matte fisik foto.

---

## 7. Fisika Kamera, Transisi & Rahasia "Anti-PPT / Anti-Dar-Der-Dor"

Data terukur `eye_intro/dna.md` (`📏`) dan observasi klip (`🎬`) menjelaskan mengapa menonton ColdFusion selama **24,5 menit tidak membuat mata lelah sama sekali**:

1. **Rasio Impulse → Hold Ideal:** `burst 29%` · `hold 34%` · `punch 18.2×` · **`kamera hidup saat hold 63%`** (`📏`). Setiap elemen masuk dengan tegas (`0.25–0.50 s`, `easeOutQuart`/`easeOutQuint`), lalu langsung masuk ke fase *hold* yang **tetap hidup** lewat micro-dolly (`1.00 → 1.04×`), video latar di balik scrim, atau pergerakan grid halus.
2. **Katalog Transisi Terukur (Tanpa Template Norak):**
   - **~60% Straight Clean Cut on Speech Beat:** Potongan tajam tepat di awal frasa atau ketukan musik (`cut pas onset 59%` `📏`), tanpa transisi artifisial.
   - **~25% Silky Cross-Dissolve (`0.40–0.60 s`):** Dipakai saat berpindah antar polaritas (artikel terang → gelap OS-window, gameplay → timeline, bab → tanggal serif, org-tree → data table).
   - **~10% Spatial Camera Travel (Continuous Pan / Dolly):** Kamera tidak memotong panggung, melainkan menggeser kanvas secara fisik (4 pendiri → `DirectXbox` lewat pan vertikal 18 frame; timeline 4 node lewat pan horizontal DOF; tabel divested studios lewat pan horizontal lambat).
   - **~5% Physical Object Entrance (Z-Drop / Slide-Up):** Majalah jatuh ke meja studio (`7–8 frame` dengan motion blur + *paper slap*), jendela OS meluncur dari bawah (`12–16 frame`).
   - **0% Template Murahan:** Nihil *whip-pan 26px* tiap detik, nihil *glitch spam*, **`impact 1-frame = 0`**, **`strobo = 0`** (`📏`).
3. **Kesesuaian 100% dengan Aturan `impulse-hold-no-dar-der-dor` Ikhsan:** Angka-angka ColdFusion membuktikan bahwa **anti-dead-view TIDAK dicapai lewat animasi banting-memantul**, melainkan lewat *living background* + *progressive reveal* searah ucapan narator (`20%` naik → garis tergambar → `3,200` muncul → `1,600` muncul).

---

## 8. Bedah Desain Suara & Ritme Audio-Visual (VO-First Tech Documentary Mix)

### 8.1 Profil Terukur (`📏 terukur` dari `audio_dna.json` & `audio_spec_000_060.jpg` / `060_120.jpg`)
- **Integrated Loudness:** **`-15.9 LUFS`** · **Loudness Range (LRA):** **`3.2 LU`** (sangat rapi & rata sepanjang 24,5 menit — penonton tidak pernah perlu menaik-turunkan volume).
- **Dinamika RMS:** Median **`-20.6 dB`**, P95 **`-14.4 dB`**.
- **Distribusi Lantai Audio:** `silent < -48 dB` hanya **`0.44%`**, sementara `bed floor (-48 s/d -30 dB)` sebesar **`16.74%`** — membuktikan **musik latar selalu hadir lembut mengisi jeda napas VO**, bukan jeda hening kaku.
- **Keseimbangan Spektrum (0–180 s):** `sub 20–80 Hz: 7.8 dB` · `low 80–300 Hz: 25.6 dB` (kehangatan suara baritone + bass synth lembut) · `mid 300–3000 Hz: 23.2 dB` (kejelasan vokal VO) · `high 4000–7900 Hz: 7.2 dB` (sangat halus di kuping, anti-menusuk/anti-sibilance!).
- **4 Titik Silence Drop Strategis di Intro (0–180 s):**
  - `2.2–2.7 s` (`0.5 s`): Jeda dramatis tepat setelah kalimat pembuka *"Take a look at this advertisement by Xbox"* sebelum logo Xbox menyala di TV!
  - `114.3–115.7 s` (`1.4 s`): **Drop paling dalam** (terlihat jelas sebagai jurang hitam vertikal di `audio_spec_060_120.jpg` tepat di `114–115s`!) tepat mengakhiri **ColdFusion Title Card (`01:50–01:55`)** sebelum masuk jembatan narasi sejarah!
  - `153.1–153.4 s` (`0.3 s`) & `159.7–160.3 s` (`0.6 s`): Micro-breath di jeda segmen sponsor.

### 8.2 Hasil Dengar Langsung 5 Klip MP4 (`🎬 ditonton klip`)
1. **Karakter Narator (Dagogo Altraide):** Baritone hangat, tempo stabil (~145–160 kata/menit), artikulasi tenang dan persuasif — nyaris tanpa intonasi teriak atau hiperbola. Identik dengan aturan **`vo-tag-profesional.md`** studio kita (`thoughtful / curious / serious / warm`).
2. **Musik Latar (Signature ColdFusion Sonic Identity):**
   - *Cold Open (`00:00–00:15`):* Pulsa synth elektronik minimalis + sub-drone hangat lembut (`-22 dB` di bawah VO), naik perlahan membangun rasa penasaran.
   - *Timeline PHK (`01:02–01:14`):* Groove *downtempo chillhop / deep synth* (kick empuk teredam + akor Rhodes hangat + rimshot lembut), menjadikan daftar berita buruk terasa seperti investigasi elegan, bukan film horor gaduh.
   - *Chapter Portal Breather (`03:47–03:51`):* **3.5 detik penuh TANPA VO** — akor electric piano Rhodes & pad hangat naik ke permukaan sebagai "palate cleanser" antar bab sebelum merunduk halus (*ducking*) ketika narator mengucapkan *"It's March 1st, 1999"*.
   - *Klimaks Finansial & Org-Tree (`18:56–19:08`, `20:30–20:44`):* Deep house/minimal tech beat yang kering & ketat + pluck marimba-synth halus yang masuk tepat di `20:38` saat cerita beralih dari PHK ke divestasi 4 studio — pergantian instrumen menandai eskalasi tanpa butuh *riser* lebay.
3. **Penggunaan SFX (Ultra-Restrained & Organik):**
   - Nihil bunyi "ting/bell/chime" melengking (100% selaras aturan `no-ting-sfx.md` kita!).
   - SFX hanya muncul untuk aksi fisik/UI bermakna: soft bass bloom saat TV menyala (`00:02`), soft swish saat kursor menyeret stabilo (`00:09`), 2× soft UI-pop saat jendela `gta6_cd.jpg` & `rockstar.png` naik (`00:12–00:13`), dan **real organic paper slap** saat majalah PSM menimpa Newsweek (`03:57`). Estimasi kepadatan jauh lebih rendah dari gaya hiperaktif (~12–25 event SFX halus/menit), duduk manis di `-18 s/d -22 dB` di bawah VO.

---

## 9. Perbandingan dengan Standar Studio Ikhsan (Kiblat, GTA 6 Bar & Adaptasi Indonesia)

| Aspek | Referensi `xbox` (ColdFusion) | Standar Studio Ikhsan (`Studio Teknologi Indonesia` / GTA 6 Bar) | Keputusan Adopsi |
|---|---|---|---|
| **Pacing & Anti-Dead-View** | `mid_cv2` median `3.19 s`, interview panjang sampai `23 s`, `kamera hidup 63%` | Wajib `deadscan ≤ 15%`, span statis `≤ 2.5 s`, event visual baru tiap `≤ 2 s`, `impulse→hold` tanpa dar-der-dor | **ADAPTASI:** Ambil fisika *easing* & *living hold* ColdFusion 100%, tapi **percepat progresi visual** di segmen tengah (pecah interview/penjelasan >4 s menjadi sub-event: highlight garis, token bergerak, data muncul bertahap). |
| **Dual-Polarity + Full-Bleed** | Obsidian dark + Gallery White-Room; zero boxed cards; scrim `80–87%` di atas footage | `standar-agi-full-bleed` + `v2-spatial-vox-anti-ppt` (nol slide PPT, nol kotak generik) | **ADOPSI PENUH:** Sangat cocok! Tambahkan aksen rumah studio kita **`#C8F53C` (lime)** + **`#EF5350` (coral krisis)** agar tetap punya identitas channel sendiri (jangan menyalin warna/logo ColdFusion). |
| **Mata Uang & Bahasa** | `$1`, `$20 Billion`, `-$500 Million` (English) | Bahasa Indonesia baku-santai; wajib tambah ekuivalen **`≈ Rp…`** (`rupiah-on-screen.md`, ivory bukan lime, `≥ 2 s`) di samping tiap angka US$ | **ADAPTASI WAJIB:** Pada Liquid-Drain Gauge & Financial Contrast Glide, selipkan sub-caption `≈ Rp320 Triliun` (kurs JISDOR + tanggal) tepat di bawah sublabel utama. |
| **Chapter Portal** | RGB-CA Perspective Grid + living footage inset (`3.5 s` breather) | Dark-first theme-native portal (`accurate-hl-and-theme-craft.md`, no flat bright lime slab) | **ADOPSI KONSEP:** Pakai struktur *living inset + chromatic perspective shader* ini sebagai pola dasar portal dark-first (ubah motif grid-nya sesuai tema tiap film!). |
| **Audio & SFX** | `-15.9 LUFS`, LRA `3.2 LU`, Rhodes/downtempo calm bed, SFX halus & organik, nol "ting" | Target `-14 LUFS`, calm chapter bed (`chapter-music-calm-quiet`), `HITDB -7 dB`, SFX `-20..-22 dB`, nol "ting", VO `eleven_v4` profesional | **ADOPSI PENUH:** Blueprint emas untuk mix audio long-form 8–15 menit studio kita! |
| **Struktur Sponsor & Outro** | Sponsor 90 detik di menit 02:17; outro landscape + logo saja | Tanpa sponsor panjang; End Screen foto bersih + tombol `SUBSCRIBE → SUBSCRIBED` + lonceng (`outro-subscribe-only-no-rec`) | **TIDAK DITIRU:** Tetap ikuti standar End Screen & RNC Hook milik channel kita. |

---

## 10. Pembagian Kerja Presisi: Ahpo (PhotoCraft Live) vs Ahtor (Super Motion Engine)

Agar replikasi di pipeline satu-mesin kita (`Super Motion` + `PhotoCraft Live` + `Asset Hunter`) sekelas ColdFusion tanpa OOM dan tanpa tampilan template:

| Arketipe / Komponen | Peran **Ahpo (PhotoCraft Live + Asset Hunter)** | Peran **Ahtor (Super Motion: HTML/Canvas/SVG/Three.js/WebGL2/GSAP)** | Format Bridge (`assets/`) |
|---|---|---|---|
| **1. OS-Window 3D Stack** | Kurasi/bersihkan foto & video media isi jendela (`gta6_cd.jpg`, klip logo); grading warna seragam agar kontras enak di bingkai abu | Bangun komponen UI chrome `#D5D7DA` (`0px` radius, `— □ X`) secara prosedural (Canvas/SVG), animasi `translateY` `easeOutQuint`, kaskade bayangan, & cross-dissolve scrim 93% | PNG/WebP/MP4 sumber bersih (`1080p` proporsional) |
| **2. Cursor-Driven Dimmed Highlight** | Ambil screenshot artikel utuh resolusi 2× (bersih dari popup iklan/cookie banner) atau siapkan *high-res crop* + verifikasi koordinat grid `0.05` (`accurate-hl-and-theme-craft`) | Render lapisan veil redup (kontras 32%) + punch-out kalimat target + animasi `clip-path`/`scaleX` pita stabilo coral + jalur kursor SVG & micro-dolly kamera | PNG 2× lossless (`article_*.png`) + JSON koordinat `hl` terverifikasi |
| **3. Horizontal DOF Timeline** | Siapkan thumbnail/klip video peristiwa terpotong rapi 16:9, konsisten *color grade* dokumenter | Bangun panggung 3D/2.5D grid perspektif, rel `2px`, animasi **Traveling Orange Token** antar soket, panning kamera `easeInOutCubic`, dan **Half-Res Scratch Canvas DOF** (`O(1)` RAM!) | MP4 pendek / PNG 16:9 ter-grade |
| **4. RGB-CA Chapter Portal** | Siapkan footage bab paling ikonik (3–5 detik, dipotong bersih tanpa watermark) + grading tint per bab | Tulis **WebGL2 fragment shader** untuk grid perspektif 3D dengan *chromatic RGB offset* (`±3px`) + warm corner glow + komposit jendela footage 80%×81% + tipografi condensed | MP4 footage bab (`babN_portal.mp4`) |
| **5. Liquid-Drain Gauge & Financial Contrast** | Siapkan foto/artikel bukti latar (Bloomberg/wawancara) bersih untuk di balik scrim | Render angka vektor presisi tinggi (SVG/Canvas), masker animasi liquid-drain `easeOutExpo`, kaliper siku `1px`, konversi `≈ Rp…`, serta glide `$20B → -$500M` | PNG artikel / MP4 footage latar |
| **6. White-Room Product Lineup & Tabletop Drop** | **KRUSIAL:** `hapus_bg` hardware/konsol dengan tepi super bersih + normalisasi pencahayaan studio; scan/bersihkan sampul majalah utuh (tanpa sudut cacat) + cutout potret pendiri | Render latar studio *radial spotlight* / *light isometric grid*, bayangan lantai elips dinamis, fisika Z-drop majalah (skala + rotasi + motion blur 7–8 frame + SFX *paper slap*), & vertical camera pan | PNG transparan alpha bersih (`console_*.png`, `mag_*.png`, `founder_*.png`) |
| **7. 3D Surface-Mapped Hardware Callout** | Pilih foto hardware berbidang datar jelas (perspektif bersih) + siapkan mask permukaan bila ada objek tumpang-tindih | Proyeksi matriks homografi/CSS3D/Three.js plane menempelkan teks harga (`rotateX/Y/Z`) + match blend mode (`soft-light`/`screen` + slight opacity/blur) agar menyatu dengan plastik matte | JPG/PNG foto hardware 1920×1080 |
| **8. Radial Studio Logo Galaxy** | **Asset Hunter + Ahpo:** Kumpulkan seluruh **logo SVG/PNG resmi** studio & IP (latar transparan, versi *white/color-balanced* untuk latar `#0C0D0F` — dilarang ikon kotak palsu!) | Tata layout polar matematis (Ring 1 studio, Ring 2 IP), gambar jari-jari `1px` dengan animasi `stroke-dashoffset` radial keluar + label tahun sejajar sudut + slow orbit/dolly 3D | Folder `assets/logos/*.svg` & `*.png` |
| **9. Forensic Scanline UI & 3D Tilted Dark Article** | Ambil screenshot dark-mode asli (The Verge / profil Xbox) beresolusi 2× tanpa UI browser sampah | Terapkan shader/pattern *vertical RGB aperture-grille scanline* + tint teal-indigo + animasi panah brush SVG (`stroke-dashoffset`) + transformasi bidang 3D miring (`perspective 900px`) | PNG dark-mode 2× (`verge_dark.png`, `profile_ui.png`) |
| **10. Frosted Org-Tree & Corporate Data Table** | Kumpulkan logo studio resmi warna asli (untuk latar putih tabel) + siapkan gambar banner latar yang akan di-frost | Bangun backdrop frosted ghost (`blur 18px, opacity 0.18`), animasi garis T ortogonal progresif sinkron VO, serta tabel korporat `#0C1F38` HTML/Canvas dengan *smooth horizontal pan* | Logo PNG/SVG transparan + data JSON angka terverifikasi Ahri |

---

## 11. Blueprint Replikasi Kode di Super Motion (`aset/_pustaka`)

Seluruh teknik ColdFusion di atas dapat dikemas menjadi **5 modul reusable** di `aset/_pustaka/` (memenuhi aturan `v2-spatial-vox-anti-ppt.md` tentang `O(1)` RAM Canvas & nol OOM):

### 11.1 Modul `portal_rgb_grid.js` (WebGL2 Fragment Shader → 2D Canvas Bridge)
- **Mekanisme:** Satu shader WebGL2 ringan (`< 1 ms/frame` di GPU headless Edge) menghitung proyeksi ray-plane grid miring (`rotateX 58°`, `rotateZ -18°`), memanggil fungsi jarak garis 3× dengan offset UV merah (`-0.0025`), hijau (`0`), biru (`+0.0025`), mengalikan *radial vignette* + *warm corner tint* `#5A2810`, lalu dikomposit di bawah jendela footage 80%×81% dan judul condensed bold.
- **Keamanan RAM:** Satu canvas WebGL2 tunggal dipakai ulang di seluruh bab, dibersihkan saat keluar segmen portal.

### 11.2 Modul `os_window_stack.js` (2D Canvas / DOM-to-Canvas)
- **Mekanisme:** Parameter `{ title, mediaEl, x, y, w, h, tIn, cascadeOffset }`. Menggambar chrome `#D5D7DA` sudut `0px` + header `38px` + ikon vektor `— □ X` + shadow `ctx.shadowBlur = 36` + klip media video/foto di dalam viewport.
- **Easing:** `outQuint(p)` (`1 - Math.pow(1 - p, 5)`) selama `0.45 s` (`13–14 frame`), diikuti *micro-drift* `scale = 1 + 0.03 * tHold` dan latar artikel diredupkan `alpha = clamp((t - t0) / 0.53, 0, 0.93)`.

### 11.3 Modul `dof_timeline_token.js` (Traveling Square + Half-Res Scratch DOF)
- **Mekanisme:** Daftar node `[{ label, tFocus, media, side }]`. Posisi kamera `camX` diinterpolasi antar `node[i].x` memakai `inOutCubic`, sementara **Token Oranye `#F05A28`** memiliki fase meluncur tersendiri (`0.47 s`, *lead* 0.15 s sebelum kamera selesai berhenti) sehingga tampak "menarik" kamera!
- **Proteksi OOM (`v2-spatial-vox-anti-ppt`):** Node yang aktif (`|screenX - cx| < 0.20 * W`) digambar tajam langsung ke canvas utama (`filter = 'none'`); semua node luar digambar ke **satu scratch canvas setengah resolusi (`640×360`)** lalu di-blit 1× dengan `ctx.filter = 'blur(5px)'` — nol kebocoran RAM!

### 11.4 Modul `cursor_dim_highlight.js` (Line-Accurate Dimmed Stabilo)
- **Mekanisme:** Menggunakan PNG artikel + koordinat grid `hl: [{ x, y, w, h, t0, t1 }]` yang sudah diaudit grid `0.05`.
  1. Gambar artikel penuh di canvas utama.
  2. Tutup seluruh artikel dengan veil off-white `rgba(235, 236, 238, 0.68)` (untuk light mode) agar teks non-target langsung turun ke kontras ~32%.
  3. Untuk setiap baris `hl`, klip persegi panjang selebar `w * inOutQuad(p)` lalu gambar ulang potongan artikel asli (`100%` tajam) + tumpuk pita stabilo `rgba(235, 172, 153, 0.55)` dengan `globalCompositeOperation = 'multiply'`.
  4. Gambar kursor SVG vektor di koordinat `(x + w * inOutQuad(p), y + h * 0.85)`!

### 11.5 Modul `liquid_drain_gauge.js` & `frosted_org_tree.js`
- **Liquid-Drain Gauge:** Gambar `ctx.strokeText("$1")` tipis (`1.5px #D6D8DC`), lalu buat clipping region `ctx.rect(0, topY + H * drainPct * outExpo(p), W, H)` untuk mengisi `ctx.fillText("$1")` dengan `#EF5350`, plus garis kaliper siku `1px` dan teks `-$0.64` + `≈ Rp…`.
- **Frosted Org-Tree:** Cache 1× versi buram banner sebelumnya ke canvas offscreen kecil (`320×180`, blur 1-pass), gambar naik ke `#ECEEEF` dengan `alpha 0.18`; animasikan pergeseran vertikal judul `20%` (`outQuart`) bersamaan dengan animasi `lineTo` progresif untuk bracket T `1.5px #1C1D20`, lalu fade-in cabang kiri & kanan tepat pada timestamp `words_edit.json` narator!
