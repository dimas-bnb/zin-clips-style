# Gaya HOOK-TYPOGRAPHY (gaya utama)

Untuk klip momen bicara/reaksi dari livestream atau video panjang, terutama
brief yang mewajibkan teks campaign tampil di layar. Angka di bawah adalah
angka produksi nyata pada frame 1080×1920 — tiru angkanya, bukan kira-kiranya.

## Spek dasar

- 1080×1920, 30 fps, **14–23 detik**, satu momen satu payoff.
- **Tanpa musik.** Audio dialog asli saja, loudnorm **-14 LUFS / TP -1**.
- Grade ringan: saturasi 1.15, kontras 1.05.
- Buka langsung di detik paling mengejutkan, setup seketat mungkin, tutup
  tepat setelah punchline. Kalimat terakhir harus utuh, tidak menggantung.

## Hook dua baris (dari frame 0)

Posisi lower-third, di atas gradasi hitam feather:

- Gradasi: band y=1060, tinggi 460, alpha puncak ~210/255, naik di 32%
  pertama, datar, turun di 28% terakhir.
- Baris atas: putih, condensed black, **66 px**, uppercase, letter-spacing 3,
  stroke hitam 10 px, y=1160. Isi: setup pendek ("HE DROPPED IT").
- Baris bawah: **merah #FF1E1E, black italic 168 px**, uppercase, stroke
  hitam 16 px, y≈1245. Isi: punch-nya ("STEPPED ON IT") — curiosity, jangan
  membocorkan payoff, jangan mengulang kata pertama yang diucapkan.
- Hook tampil dari frame 0 (bukan detik 0.5), hilang di **detik 4.6**
  (fade 0.35 dtk sebelumnya). Varian Remotion aslinya menambah pop-in
  scale 0.92→1 dalam 0.18 dtk dan satu shining sweep diagonal 0.3–1.1 dtk
  (duplikat putih hook ter-masking miring bergerak kiri→kanan); renderer
  ffmpeg+Pillow di repo ini tidak meniru dua animasi itu — sisanya sama.
- Teks hook auto-shrink kalau tidak muat lebar 1000 px; jangan sampai
  menyentuh tepi frame.

## Subtitle tipografi dinamis

Bukan karaoke seragam. Tiap frasa bicara jadi blok tipografi:

- Posisi y=905 saat hook masih tampil, y=1010 setelah hook hilang — tidak
  pernah menimpa hook dan tidak menutup wajah.
- Token per kata boleh beda ukuran/warna/font: kata kunci besar (110–140 px,
  merah #FF1E1E atau kuning #FFD21E), kata penghubung kecil serif italic
  lowercase (80–90 px), sisanya condensed black uppercase putih.
- Maksimal 2 font, stroke hitam ±ukuran/11, bayangan lembut.
- Warna caption dicek melawan latar di timestamp itu: merah di atas kostum
  merah = ganti warna. Semua kata terbaca sekilas di ukuran HP.
- Frasa yang ASR-nya tidak pasti tidak dibakar ke caption.

Di job JSON: `captions: [{start, end, lines: [[{t, s, c, i}, ...], ...]}]`,
atau bentuk polos `{start, end, text}` untuk caption seragam 92 px.

## Pill sponsor + watermark (persisten)

- Pill: rounded rectangle gelap (rgba 18,18,18,242), teks putih bold 46 px,
  padding 44×20, tengah bawah, tepi bawah pill 118 px dari dasar frame,
  opacity ~0.95, drop shadow. Tampil sepanjang video, tidak menutup wajah
  dan tidak menimpa hook. Teks pill = nama campaign persis seperti brief.
  Emoji di pill butuh font emoji berwarna; tanpa itu render jadi kotak —
  pakai teks polos atau aset PNG pill dari brief.
- Watermark handle dua titik, persisten:
  - pojok kiri atas (48, 58), bold 46 px, putih 95%, shadow hitam;
  - bawah tengah, bold 38 px, di bawah pill (tepi bawah ~56 px dari dasar).
- Keduanya terbaca di ukuran HP dan tidak bertabrakan dengan UI platform
  (kolom tombol kanan, caption bawah) lebih dari yang perlu.

## Judul & caption

- Judul Inggris curiosity + 1 emote ekspresif, <70 karakter, tidak
  membocorkan payoff. Contoh pola: `Who Dropped the Toothpaste? 🤨`.
- Caption TikTok = judul + emote + hashtag campaign + tepat 1 hashtag bebas.
- Deskripsi pendek: tanpa nominal prize pool, tanpa CTA join, tanpa janji
  hadiah/kunjungan.

## Kesalahan yang pernah kejadian (jangan diulang)

- Hook baru muncul di detik 0.5 → penonton sudah scroll. Frame 0 atau gagal.
- Dua lapis caption mengulang kata yang sama dan bertumpuk berantakan.
- Caption menimpa gradasi hook sampai susah dibaca.
- Profanity lolos QA visual+level karena tidak ada yang mentranskrip file
  final. Transkripsi file final itu wajib, bukan opsional.
- Musik bed mati di tengah klip (detik 9) tapi total level terlihat normal —
  alasan gaya ini akhirnya tanpa musik sama sekali.
