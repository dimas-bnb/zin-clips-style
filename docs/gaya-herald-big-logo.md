# Gaya HERALD big-logo — campaign esports ber-banner

Untuk campaign clipping esports/gameplay yang menyediakan banner/logo resmi
dan mewajibkannya tampil sepanjang video.

## Aturan nomor satu: banner SANGAT besar

- Banner resmi diskalakan ke **~1000 px, ±93% lebar frame**, tengah bawah,
  tepi bawah banner 96 px dari dasar frame, tampil **sepanjang video**.
- Ukuran kecil (±25% lebar frame, seperti panduan logo generik) pernah
  dipakai dan koreksinya tegas: **logo terlalu kecil = pembayaran ditolak**.
  Jangan mengecilkan banner demi estetika; brief pembayaran mengalahkan selera.
- Pakai aset banner resmi dari folder brief. Pilih varian yang tetap terbaca
  di lebar 1000 px; varian yang teksnya pecah di ukuran itu jangan dipakai.
- **Watermark handle di bawah banner**: tengah, bold 40 px, tepi bawah
  ~36–56 px dari dasar frame. Urutan layer: banner dulu, watermark di atasnya
  supaya tidak tertutup banner yang tinggi.

Di job JSON: `style: "herald"`, `banner_image: "<banner-resmi>.png"`.

## Layout & teks

- 1080×1920, 30 fps, durasi ikut brief (produksi nyata 14–22 dtk).
- Hook di atas: putih condensed black **94 px**, uppercase, stroke hitam
  tipis + shadow berlapis, y=46, maksimal 2 baris, dari frame 0 sampai
  ~3.5 dtk. Pola judul/hook: kejadian + reversal
  ("ONE STUN AWAY", "HE'S JUST FARMING").
- Caption momen besar di tengah-bawah (y≈1180–1320), 100–134 px, uppercase,
  stroke 10 px, berganti mengikuti beat caster/aksi (±tiap 2 dtk).
- Grade: saturasi 1.18, kontras 1.06, brightness +0.02.
- Crop foreground membuang caption bakar bawaan source dan HUD band bawah
  (produksi nyata: crop di y≈1330–1400 dari 1920) supaya tidak ada baris
  caption kedua di bawah caption kita. Sisa caption bakar yang mengintip di
  tepi frame = crop gagal, render ulang.
- Nama hero/pemain/istilah game diverifikasi ke caption bakar source —
  ASR mengacaukan istilah game; kata yang tidak bisa dipastikan jangan
  dibakar ke caption.

## Audio

- **Senyapkan saat edit lalu tempel watermark** berlaku juga di sini bila
  brief memakai sound platform; kalau brief memakai audio caster asli,
  loudnorm -14 LUFS dan profanity di-beep seperti gaya lain.
- Potong akhir sebelum kata sponsor/promo yang tidak boleh masuk, dan
  pastikan kalimat terakhir caster utuh.

## Deskripsi: tepat 20 hashtag

- Deskripsi berisi **tepat 20 hashtag** — hitung, jangan kira-kira.
  Kurang/lebih dari 20 adalah pelanggaran brief gaya ini.
- Judul tetap Inggris curiosity + 1 emote ekspresif.
- Tanpa kalimat promo panjang, tanpa nominal hadiah, tanpa CTA join.

## Audit khusus gaya ini

- Banner terbaca di semua frame, tidak tertutup caption/watermark/UI.
- Tidak ada logo sponsor lain yang dominan selain banner resmi.
- Platform tujuan dicek per brief: sebagian campaign esports melarang
  platform tertentu — jangan asumsikan semua platform boleh.
- Submit saat video masih terjadwal/belum publik terbaca durasi 0:00 di
  checker: tunggu publik, retry maksimal 2 kali, jangan re-upload.
