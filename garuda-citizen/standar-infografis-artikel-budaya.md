# Standar Infografis Artikel Budaya/Adat — Garuda Citizen

Ditulis 21 November 2026, sesudah gate lolos penuh instalasi ulang infografis Keris (v3).
Perintah user 21 Nov 2026 05:47: "Buat semua.. Lalu jadikan standar untuk artikel sejenis ini."
Berlaku untuk setiap artikel budaya/adat: Batch A/B, Sejarah Kerajaan, Mitos & Legenda,
Kuliner, Jelajah Provinsi — dan artikel sejenis di situs lain dengan penyesuaian warna branding.

## Paket (model: artikel Keris, 21 Nov 2026)

Setiap artikel budaya/adat mendapat TIGA infografis HTML semat:

1. **Remotion penjelajah konsep/anatomi** — motion interaktif bertab CSS
   (contoh Keris: "Anatomi Keris", prefix `ka-`).
   Isi: kartu angka kunci di atas, skema/peta visual di tengah, 6 tab yang
   mengganti panel isi. Dibuat murni HTML + CSS, tanpa JavaScript.
2. **Remotion garis waktu** — motion interaktif bertab CSS
   (contoh Keris: "Jejak Waktu Keris", prefix `kw-`).
   Isi: kartu angka kunci di atas, 6 tab era yang mengganti panel peristiwa.
3. **Infografis statis "dalam Angka"** — HTML semat tanpa tab, tanpa kotak semat
   (contoh Keris: "Keris dalam Angka", prefix `kd-`).
   Isi: 6 kartu angka kunci dengan catatan sumber singkat di bawah tiap angka.

Masing-masing dari kedua Remotion disertai **kotak semat** (embed box) berisi
salinan motion dalam satu baris textarea + tombol "Salin kode semat".
Infografis statis TIDAK punya kotak semat.

## Penempatan

- Motion penjelajah konsep/anatomi: sesudah bagian yang menjelaskan bagian-bagian
  atau konsepnya (Keris: sesudah tabel "Bagian-bagian keris").
- Motion garis waktu: di akhir bagian Sejarah.
- Statis "dalam Angka": di akhir bagian penutup/masa kini ("Keris hari ini").

## Aturan keras — blok Custom HTML (pelajaran wpautop, 21 Nov 2026)

**Setiap blok infografis (motion, kotak semat, statis) WAJIB dibungkus
`<!-- wp:html -->` … `<!-- /wp:html -->` saat dipasang di editor.**

Sebab: WordPress menerapkan filter wpautop pada isi blok Paragraph/Classic.
Filter itu membungkus elemen inline telanjang (`<input>`, `<label>`) dalam `<p>`
dan menyisipkan `<br />` di antaranya — dan itu MERUSAK pemilih saudara CSS
`:checked ~` yang menggerakkan tab. Bukti 21 Nov 2026 (Keris v2): kedua motion
tayang dengan tab MATI — REST menunjukkan 0 blok `wp:html`, 1 `<p>` + 10 `<br />`
di dalam tiap motion. Sesudah dipasang ulang sebagai blok Custom HTML (v3),
tab berfungsi dan REST menunjukkan 0 `<p>` + 0 `<br />` di dalam kedua motion.

Catatan: motion Kriminalitas (Statistik Kriminalitas 2024) TIDAK memakai input
radio/tab CSS sama sekali — ia bukan preseden. Motion Keris adalah widget
tab-radio CSS pertama, dan karena itu yang pertama menabrak wpautop.

## Aturan motion (berlaku bersama standar Penjelajah Data)

- JANGAN PERNAH `<p>` di dalam motion — semua teks `<div>`/`<span>`.
  Tema memaksa `#mvp-content-main p { color:#000 }`, sehingga teks `<p>` tampil
  hitam di atas latar navy dan tidak terbaca. Warna baris catatan terang #dbe4ee,
  ukuran 12px. Berlaku juga di dalam salinan kotak semat (harus identik).
- Radio input: `position:absolute; opacity:0; pointer-events:none` — tetap
  saudara kandung (sibling) dari `.tabs` dan `.panels` di dalam satu wadah,
  supaya `:checked ~` bekerja. Jangan membungkus input dalam `<div>`/`<label>`
  lain yang memutus rantai saudara.
- Kotak semat: textarea `rows="1" wrap="off"`, SATU baris, 0 `<br />`;
  tombol pil "Salin kode semat"; onclick inline TANPA `>`/`&&`, tanpa blok script.
  Isi textarea HARUS sama persis dengan berkas motion sumber (dibandingkan
  karakter per karakter di gate; Keris v3: 9.743 dan 10.130 karakter, identik).
- Baris kredit (SEMUA situs, format baku):
  `"[Judul Artikel] oleh [Brand] — data ini bebas dikutip dan disematkan."`
  Tepat DUA tautan: judul artikel → URL artikel; nama brand → homepage.
  Tanpa branding lain (tanpa logo, tanpa teks brand tambahan).
- Warna Citizen: navy #0A1F33 + kuning #FFD400 → #F9C100 (aksen situs lain
  mengikuti branding masing-masing; ungu→cyan Sora dilarang di situs lain).
- 0 `<script>` di dalam blok mana pun. Semua interaksi murni CSS `:checked`.

## Gate pra-terbit infografis (diperiksa di halaman LIVE, bukan di draf)

Selain gate artikel biasa, untuk artikel yang memakai paket ini:

1. Kedua motion tampil utuh (kartu angka, skema, tab terlihat).
2. **Uji klik tab di halaman publik** — tiap motion: klik satu tab, panel
   harus berganti dan tab tersorot. Tab yang tidak bisa diklik = GAGAL gate.
3. 0 `<p>` + 0 `<br />` di dalam tiap motion (REST dan HTML live).
4. Isi kedua textarea kotak semat identik dengan berkas sumber, 0 `<br />`
   di dalamnya, tanpa spasi ganda artefak tempel.
5. Infografis statis tampil dengan 6 kartu angka yang benar.
6. Baris kredit benar di ketiga infografis (judul + brand, 2 tautan).
7. Jumlah `<!-- wp:html -->` di REST mentah = jumlah blok infografis
   (5 untuk paket lengkap: 2 motion + 2 kotak semat + 1 statis).
   Catatan: `content.rendered` REST dan HTML publik TIDAK menampilkan komentar
   blok — ketiadaan komentar di sana bukan bukti hilang; buktinya adalah
   poin 2–4 (tab berfungsi = pembungkus selamat).

## Berkas kerja

- Tiap artikel: `~/workspace/garuda-citizen/refresh-<topik>/infografis/`
  berisi berkas motion, kotak semat, dan statis.
- Berkas instalasi artikel: `~/workspace/tmp-verif/<topik>-<id>-install-v<N>.html`,
  lalu dibagi menjadi bagian-bagian ≤ ~12,5 KB untuk tugas pemasangan.
- Tempelan TIDAK BOLEH dipotong di tengah baris; tiap bagian ditempel utuh.
