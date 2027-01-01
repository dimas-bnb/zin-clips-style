# Clipster Edit Style — cara render & edit klip vertikal

Repo ini berisi **gaya edit + workflow + renderer** yang dipakai untuk memproduksi
klip vertikal 1080×1920 untuk campaign clipping (Clipster dan sejenisnya),
ditulis supaya **AI/agent lain bisa meniru persis** tanpa harus menebak angka.

Isinya bukan footage dan bukan akun siapa pun: semua handle adalah placeholder
`@yourhandle`, contoh render memakai source sintetis yang digenerate sendiri.

## Tiga gaya

| Gaya | Buat apa | Ciri khas | Panduan |
|---|---|---|---|
| **HOOK-TYPOGRAPHY** | klip momen bicara/reaksi (gaya utama) | hook 2 baris putih kecil / merah besar italic dari frame 0, subtitle tipografi dinamis, tanpa musik, pill sponsor + watermark persisten | [docs/gaya-hook-typography.md](docs/gaya-hook-typography.md) |
| **CORE EDIT** | campaign musik + bola | render **silent** (sound resmi ditambah saat upload dari 0:00), satu era/satu story gagal→fokus→bangkit, lyric di atas shadow bawah maks 30% | [docs/gaya-core-edit-musik-bola.md](docs/gaya-core-edit-musik-bola.md) |
| **HERALD big-logo** | campaign esports ber-banner | banner campaign **sangat besar ~93% lebar frame** persisten di bawah, watermark di bawah banner, deskripsi tepat 20 hashtag | [docs/gaya-herald-big-logo.md](docs/gaya-herald-big-logo.md) |

## Cara AI lain memakainya

1. Baca [SKILL.md](SKILL.md) — itu kontrak workflow-nya: intake Mode A/Mode B,
   audit duplikat, audit risiko, render, QA, deliver. Jangan lompat ke render.
2. Pilih gaya dari brief campaign, baca panduan gaya-nya di `docs/`.
3. Tulis job JSON (contoh di `examples/job-*.json`), render:
   ```bash
   pip install -r requirements.txt   # Pillow; ffmpeg harus ada di PATH
   python3 examples/make_example_source.py          # source sintetis 16 dtk
   python3 renderer/render_clip.py examples/job-hook-typography.json
   ```
4. QA hasil render pakai [docs/qa-checklist.md](docs/qa-checklist.md) —
   frame padat detik awal, transkripsi file final, caveat per klip.
5. Deliver file + judul + caption. **Tidak posting/upload/submit tanpa yes
   eksplisit pemilik akun.**

Di GitHub, workflow [.github/workflows/render.yml](.github/workflows/render.yml)
me-render tiga contoh gaya dari source sintetis di Actions, memverifikasi
1080×1920 dengan ffprobe, lalu mengupload hasilnya sebagai artifact.

## Struktur folder

```
SKILL.md                        kontrak workflow untuk agent (Mode A/B, audit, QA)
docs/
  gaya-hook-typography.md       angka & aturan gaya utama
  gaya-core-edit-musik-bola.md  silent render, lyric, shadow 30%, caption persis
  gaya-herald-big-logo.md       banner 93%, 20 hashtag
  qa-checklist.md               QA frame padat + transkripsi file final
renderer/
  render_clip.py                renderer generik ffmpeg + Pillow (3 gaya, 1 file)
examples/
  make_example_source.py        generate source sintetis + banner contoh
  job-hook-typography.json      contoh job per gaya
  job-core-edit.json
  job-herald.json
.github/workflows/render.yml    render contoh di Actions + verifikasi ffprobe
```

## Skema job JSON

| Field | Arti |
|---|---|
| `style` | `hook-typography` / `core-edit` / `herald` |
| `source`, `output` | path relatif terhadap file job |
| `start`, `end` | range potong dalam detik (Mode A: persis seperti diperintah) |
| `focus_x` | 0–1, posisi jendela crop horizontal (0.5 = tengah; geser mengikuti subjek) |
| `handle` | watermark, mis. `@yourhandle` |
| `hook_top`, `hook_bottom` | teks hook (hook-bottom hanya hook-typography) |
| `hook_off` | detik hook hilang (default 4.6 hook-typography, 3.0 gaya lain) |
| `captions` | `[{start, end, text}]` atau token tipografi `[{start, end, lines: [[{t, s, c, i}]]}]` (`t`=teks, `s`=ukuran px, `c`=warna hex, `i`=serif italic) |
| `pill_text` | teks pill sponsor persisten (hook-typography; kosongkan kalau brief melarang) |
| `lyrics` | `[{start, end, text}]` baris lirik sesuai urutan lagu (core-edit) |
| `banner_image` | PNG banner campaign resmi (herald) |
| `mute` | `true` = render silent (default core-edit) |
| `beeps` | `[{start, end}]` range profanity yang di-mute + nada beep 1 kHz |

Audio non-mute dinormalisasi loudnorm **-14 LUFS / TP -1**. Output selalu
1080×1920, 30 fps, H.264 CRF 19 + AAC 160k, faststart.

## Aturan yang tidak bisa ditawar

- Hook dari **frame 0**, buka di detik paling mengejutkan, tutup tepat setelah punchline.
- Judul Inggris curiosity + **1 emote ekspresif**, tidak membocorkan payoff.
- Audit duplikat **per akun**: judul baru ≠ konten baru.
- Wajah/nama/alamat/nominal pemenang dan logo sponsor lain = potong bersih atau drop momen.
- Profanity di-beep dan dibuktikan dengan transkripsi file final.
- Render saja tidak sama dengan izin posting.
