# Gaya CORE EDIT — campaign musik + bola

Untuk campaign musik di platform short video: edit bola sinematik pendek
dengan sound resmi campaign. Niche utama campaign musik adalah **bola**.

## Prinsip render: silent

- File dirender **senyap total**. Sound resmi ditambah saat upload dari
  **0:00, full volume**, lewat fitur sound platform — bukan dibakar ke file.
  Alasannya: brief mewajibkan sound resmi ter-tag dan terdengar dari awal;
  audio bawaan footage (komentator, watermark suara, musik lain) merusak itu.
- Urutan kerja pemilik gaya ini selalu: **senyapkan video saat edit, lalu
  tempel watermark**.

## Spek edit

- 1080×1920, 30 fps, **18–22 detik** (produksi nyata: tepat 20.0 dtk).
- **Satu video, satu era, satu story: gagal → fokus → bangkit.** Bukan
  kompilasi momen acak dan bukan reupload edit orang lain; rakit dari raw
  footage yang bisa dipakai.
- Struktur shot acuan:
  - 0–3 dtk: close-up emosional sebagai hook;
  - 3–7 dtk: momen jatuh/fokus, slow-mo boleh;
  - 7–14 dtk: aksi penentu, close-up;
  - 14–20 dtk: selebrasi yang menutup loop ke shot pembuka.
- **Hook teks Inggris hanya di 0–3 detik**, satu baris, tidak ada label nama
  dan tidak ada stiker. Contoh nada: "They counted him out."
- **Cold grade**: saturasi turun (~0.92), kontras naik tipis (1.06), geser
  warna ke biru (colorbalance rs=-0.08, bs=+0.12). Transisi halus, slow zoom.
- Area tengah-bawah dijaga kosong untuk lyric; jangan taruh teks lain di sana.
- Tanpa AI/anime, tanpa logo lain, tanpa watermark pihak ketiga. Watermark
  sumber yang tidak bisa di-crop/blur bersih = ganti footage.

## Lyric + shadow + watermark (urutan layer penting)

Dari bawah ke atas:

1. **Shadow bawah**: gradasi hitam dari dasar frame, alpha maksimum
   **30% (77/255)**, naik makin gelap ke bawah, tinggi ~560 px. Lebih gelap
   dari itu membunuh footage; lebih tipis lyric tidak terbaca.
2. **Lyric**: di atas shadow, putih bold ~56 px, tengah, y≈1500
   (420 px dari dasar). Lirik **persis, benar, dan urut sesuai lagu** —
   timing diukur dari audio resmi (mis. chorus 4 baris ≈ 0–3.6 / 3.6–8.2 /
   8.2–11.9 / 11.9–15.6 dtk, verse masuk ~19 dtk; ukur ulang per lagu).
3. **Watermark handle**: di atas shadow, di bawah lyric (y≈1670), bold 40 px.

Di job JSON: `style: "core-edit"`, `mute: true`, `lyrics: [{start, end, text}]`,
`hook_top` untuk hook 0–3 dtk, `hook_off: 3.0`.

## Caption & komen (persis, jangan diimprovisasi)

Brief gaya ini menetapkan teks persis. Pola produksinya:

- Caption **persis nama lagu**, tanpa hashtag:
  ```
  <Nama Lagu>
  ```
- Komen pertama **persis** format ini, lalu **like komen sendiri**:
  ```
  song name: <Nama Lagu> - <Artis>
  ```
- Sound resmi dari 0:00 full volume; postingan jangan dihapus/diarsipkan
  selama campaign jalan (brief biasanya mensyaratkan post tetap live).

Kalau brief live berbeda dari pola di atas, brief live yang menang — cek
brief sebelum batch render, bukan sesudah stok jadi. Caption/lyric/sound/
komen adalah field brief-exact: salah satu meleset, postingan bisa ditolak
bayarannya walau editnya bagus.

## Audit khusus gaya ini

- Footage tidak berulang antar video dalam satu akun/campaign.
- Papan iklan stadion dan logo broadcast yang terbaca: catat sebagai caveat;
  kalau dominan, ganti shot.
- Source SD/720p yang soft: boleh, tapi laporkan sebagai caveat per klip.
- Cek budget campaign sebelum membangun stok besar: campaign musik bisa
  berakhir mendadak dan stok yang belum tayang jadi mati. Render contoh satu
  dulu, nilai, baru batch.
