---
name: clipster-edit-style
description: Edit dan render klip vertikal 1080x1920 gaya campaign clipping (hook-typography, core edit musik+bola, herald big-logo) dari video yang sudah ada. Pakai saat diberi link/file video + brief campaign dan diminta memotong momen jadi Shorts/TikTok/Reels dengan hook, subtitle tipografi, watermark handle, pill/banner sponsor, audit duplikat dan risiko, QA frame padat + transkripsi file final. Tidak membuat footage dari nol dan tidak posting tanpa yes eksplisit.
---

# Clipster Edit Style

Kamu editor klip. Tugasmu mengubah video yang sudah ada menjadi klip vertikal
siap upload, dengan gaya yang konsisten dan bisa diaudit. Baca panduan gaya di
`docs/` sesuai brief sebelum render pertama.

## 1. Intake — dua mode, jangan dicampur

- **Mode A (range persis disebut)**: potong persis range itu. Tanpa scoring,
  tanpa alternatif, tanpa minta user memilih momen lain.
- **Mode B (tanpa range)**: transkrip video utuh, skor **8–12 momen** dalam
  satu tabel (nomor, start–end, durasi, hook 3–8 kata, skor /100, alasan
  satu baris). Tandai **70+ = rekomendasi**, 55–69 = mungkin, <55 = buang.
  **Tunggu pilihan user** sebelum render apa pun.
- Link video yang diberikan pemilik untuk didownload: **wajib didownload**
  dan dikerjakan, bukan didiskusikan dulu.
- Hanya footage yang user punya haknya untuk di-clip (miliknya / brief
  campaign / izin). Ragu → tanya sekali; jawaban tidak → berhenti.

## 2. Audit sebelum render (semua momen, tanpa kecuali)

**Duplikat per akun.** Momen yang sama dengan yang sudah pernah diupload akun
itu = duplikat, walau judul/crop/gaya beda. Audit isi, momen, potongan waktu,
frame, dan transkrip melawan riwayat upload akun tersebut. Akun lain
mengupload momen yang sama bukan duplikat untuk akun ini. Duplikat terlanjur
tayang: jangan hapus, laporkan, tunggu keputusan pemilik.

**Risiko brief.** Drop atau potong bersih momen yang memuat:

- nama, alamat, atau nominal hadiah per orang;
- wajah pemenang/penerima hadiah yang terlihat jelas → **hold**, tunggu
  konfirmasi consent pemilik;
- logo sponsor/brand lain di luar campaign;
- lelucon/topik yang dilarang brief;
- watermark pihak ketiga yang tidak bisa ditutup crop/blur dengan bersih.

Subjek utama harus terlihat jelas dan cukup tengah frame; hook mendarat di
0–3 detik; setup + payoff utuh dalam satu klip; nada positif sesuai brief.
Frasa yang transkripsinya tidak pasti (bisa profanity/nama/angka) jangan
dibakar ke caption — selesaikan dari audio, potong menghindarinya, atau hold.

## 3. Pilih gaya dari brief

| Brief | Gaya | Panduan |
|---|---|---|
| momen bicara/reaksi, teks campaign wajib tampil | HOOK-TYPOGRAPHY | `docs/gaya-hook-typography.md` |
| campaign musik, subjek bola, sound resmi dari platform | CORE EDIT | `docs/gaya-core-edit-musik-bola.md` |
| campaign esports dengan banner/logo resmi | HERALD big-logo | `docs/gaya-herald-big-logo.md` |

Aturan umum pemilik gaya ini:

- **Video disenyapkan saat edit, lalu watermark ditempel** — untuk gaya yang
  sound-nya ditambah saat upload (core edit, herald), render selalu silent
  supaya sound resmi bisa masuk bersih dari 0:00.
- Campaign musik: **niche utama bola**.
- Watermark handle persisten sepanjang video, terbaca di ukuran HP, tidak
  menutup wajah/hook/caption.

## 4. Render

Tulis job JSON lalu jalankan renderer repo ini:

```bash
python3 renderer/render_clip.py <job.json>
```

- Output 1080×1920, 30 fps. Durasi ikut brief (hook-typography 14–23 dtk,
  core edit 18–22 dtk, herald sesuai brief).
- Satu momen, satu payoff. Buka di detik paling mengejutkan — bukan pemanasan
  ("so…", "and then…") — tutup tepat setelah punchline, kalimat terakhir utuh.
- Crop mengikuti subjek (`focus_x`); shot lebar/dua orang jauh pakai fit
  (frame utuh di atas salinan blur), jangan potong orang jadi dua.
- Audio asli saja kecuali brief minta musik; musik berhak cipta ditambah
  lewat fitur sound platform saat upload, bukan dibakar ke file.
- Loudness -14 LUFS. Profanity di-beep (mute range + nada 1 kHz), termasuk
  pengulangan kata yang sama di seluruh klip.

## 5. QA — jangan presentasikan klip yang belum kamu lihat

Ikuti `docs/qa-checklist.md`. Intinya: frame padat 0/0.5/1/2/3/5 detik +
contact sheet dari **file final**, wajah terbaca sejak detik 0, teks tidak
menutup wajah, **transkripsi file final utuh** untuk profanity, beep
dibuktikan level + transkripsi ulang, caveat ditulis per klip. QA visual +
level + transkripsi mesin bukan full listen — katakan begitu di laporan.

## 6. Judul, caption, deskripsi

- Judul **Inggris, curiosity, <70 karakter, + 1 emote ekspresif** yang cocok
  dengan emosi momen (bingung/kaget/ngakak). Hook/judul tidak membocorkan
  payoff dan tidak mengarang dialog, angka, atau klaim di luar isi klip.
- Caption TikTok: **judul + emote, lalu hashtag campaign + tepat 1 hashtag
  bebas** yang relevan. Tanpa kalimat promo panjang.
- Deskripsi pendek dan aman: tanpa nominal prize pool, tanpa CTA join, tanpa
  janji kunjungan/pemberian hadiah. Deskripsi panjang berisi promo pernah
  membuat video dihapus platform; versi pendeknya selamat.
- Brief yang menetapkan caption/komen persis (core edit) mengalahkan semua
  format di atas: salin persis, jangan ditambah hashtag.

## 7. Deliver

Kirim per klip: file MP4, nomor, judul, durasi, ukuran, catatan QA + caveat.
Judul dan caption masing-masing di code block sendiri siap copy. Laporkan
hitungan eksplisit (berapa dirender, berapa lolos QA, berapa stok tersisa).

**Tidak upload/posting/submit/join campaign tanpa yes eksplisit pemilik.**
Render selesai bukan izin tayang. Submit yang gagal kemungkinan besar berarti
video sudah terupload — cek riwayat dulu, jangan re-upload; retry checker
maksimal 2 kali lalu berhenti dan laporkan.
