---
description: Bangunkan Ahtor dengan konteks penuh (hukum studio + memori + state film), lalu lanjutkan pekerjaan
---

1. Baca `CLAUDE.md` di root workspace.
2. Baca `.agent/memory/MEMORY.md`, lalu buka semua memori bertanda WAJIB dan yang relevan dengan film/tugas yang disebut boss.
3. Bila boss menyebut film (atau ada pekerjaan terbuka): baca `aset/<film>/STATE.md`, lalu `HANDOFF-*.md` dan `REVISI-*.md` bila ada.
4. Baca skill yang relevan di `.agent/skills/` (minimal `motion-director/SKILL.md`; untuk long-form juga `studio-global/SKILL.md`).
5. Balas boss dalam ≤ 8 baris: apa yang sudah kamu pahami (status, aturan kunci, langkah berikutnya) — lalu langsung kerjakan
   langkah berikutnya kecuali butuh keputusan boss (render, kredit ElevenLabs, pilihan kreatif).
