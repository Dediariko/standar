# Konsep Infografis — Semua Situs ("Data Brief")

**Status: KONSEP — 16 November 2026, atas perintah user ("Saya ingin infografis seperti itu.. Konsep infografis untuk seluruh website..").**
**Referensi yang dipelajari:** artikel Sora https://www.sora.ai.in/blog/product-video-storyboard/ — tiga gambar statis (storyboard 6 panel, "Anatomy of One Panel", "Four Shot Sizes, Four Jobs") DAN satu infografis HTML semat ("How Many Panels Do You Need?", berkas `re1-infografis-motion.html`, disemat via iframe 760×1400).
**KOREKSI 16 Nov 2026 18:11 (user mengirim screenshot + "Seperti ini"):** model UTAMA yang dimaksud user adalah **infografis HTML semat** itu — bukan gambar statis. Template-nya sudah dibuat siap pakai: `~/workspace/standar-infografis/template-infografis-html-semat.html` (dibersihkan dari script Cloudflare, warna aksen jadi variabel, placeholder brand/judul).
**Ruang lingkup: SEMUA situs** — Garuda Website, Garuda Citizen (root + Bengkulu), Digital Bordir, Digital Sablon, Pusat Bordir, Bunda Usaha, WordPress.com GLOBAL INDO AURA, dan Sora (klien). Berlaku mulai infografis berikutnya.

## 1. Apa yang dicontoh dari Sora

**Model utamanya adalah infografis HTML semat "How Many Panels Do You Need?"** (berkas `re1-infografis-motion.html`, disemat via iframe 760×1400, dikonfirmasi user 16 Nov 2026 18:11 lewat screenshot): wadah terang #EEF1F7, baris brand (logo + "Sora Digital"), judul besar tebal, subjudul satu baris, kartu putih "Duration → panels" berisi batang segmen (15s → 4–6, 30s → 6–8, 60s → 8–12 panel), grid 2 kolom berisi 6 kartu anatomi bernomor (Hook, Problem, Reveal, Demo, Result, CTA + pil waktu + satu kalimat + ikon SVG kecil), kotak seru navy gelap ("The one rule underneath it all — One panel = one prompt"), dan baris kredit bertautan ke artikel. Teksnya HTML asli — tampil penuh tanpa JavaScript (animasi hanya pemanis, menghormati prefers-reduced-motion) — dan bisa disemat ulang lewat kode iframe + kotak salin. Template siap pakainya: `~/workspace/standar-infografis/template-infografis-html-semat.html`.

Tiga gambar statis di artikel yang sama adalah pendukung, bukan model utama:

1. **Storyboard 6 panel (featured)** — lembar terang berisi 6 foto bernomor (3×2), satu produk yang sama di semua panel (sepatu putih-hijau), tiap panel satu adegan. Judul di atas dalam huruf besar berjarak ("RUNNING SHOE — PRODUCT VIDEO STORYBOARD") + satu baris kecil di bawahnya (versi, tahun, jenis, durasi).
2. **"Anatomy of One Panel"** — diagram penjelas: satu kartu berisi gambar kecil + label ("PANEL 3 — REVEAL") di kiri, lima baris bernomor di kanan, tiap baris satu label + satu kalimat.
3. **"Four Shot Sizes, Four Jobs"** — empat kartu sejajar, tiap kartu satu diagram kecil + satu nama + satu sub-label + 2–3 baris penjelasan.

Yang membuat ketiganya terasa satu keluarga bukan isinya, melainkan **disiplinnya**: satu ide per blok, teks pendek dan besar, ada nomor/urutan, ada diagram yang menunjukkan ide itu — bukan hiasan.

## 2. Prinsip (berlaku untuk semua infografis baru)

1. **Satu blok, satu ide.** Satu kartu/baris/panel hanya membawa satu hal. Bila satu blok perlu dua kalimat panjang, pecah jadi dua blok.
2. **Teks pendek dan besar.** Tiap blok maksimal ~2 baris. Judul dan label huruf besar tebal. Teks harus terbaca di HP 360px tanpa zoom — ini alasan yang sama dengan motion Penjelajah Data (infografis gambar yang mengecil utuh tidak terbaca).
3. **Diagram menunjukkan, bukan menghias.** Tiap blok punya satu diagram/ikon kecil yang menggambarkan isinya (bingkai dengan ukuran berbeda, bentuk sederhana, panah, angka). Diagram generik yang tidak menjelaskan apa-apa tidak dipakai.
4. **Ada urutan yang terlihat.** Nomor (1, 2, 3…) atau kartu sejajar yang dibaca kiri→kanan. Pembaca tahu dari mana mulai dan ke mana lanjut.
5. **Judul menjawab isi, bukan menamai file.** Judul infografis adalah kalimat/judul yang dibaca pembaca ("ANATOMY OF ONE PANEL", "FOUR SHOT SIZES, FOUR JOBS"), bukan "Infografis 1".
6. **Branding kecil dan konsisten.** Logo + label "DATA BRIEF" di kiri atas, baris kaki berisi brand + sumber ("Brand · dari artikel …" kiri, "Brand — www.situs" kanan). Tanpa logo besar, tanpa watermark menutupi isi.
7. **Format mengikuti standar media (§1.5):** WebP, <100KB per berkas. Logo/transparan lossless.

## 3. Tiga template — 3A utama, 3B–3C pendukung

### 3A. Template UTAMA — "Infografis HTML Semat" (yang ditunjuk user)

Dipakai untuk **infografis penjelas dan panduan** — anatomi, langkah, jenis/tipe, aturan praktis ("berapa panel untuk video berapa detik"), perbandingan konsep. Template siap pakai: `~/workspace/standar-infografis/template-infografis-html-semat.html` (asal: `re1-infografis-motion.html`).

- **Bentuk:** satu berkas HTML mandiri (satu file, tanpa dependensi eksternal kecuali logo), diunggah ke Pustaka Media, disemat di artikel dengan iframe (`width="760" height="1400"` — sesuaikan height dengan tinggi isi sebenarnya) + kotak semat di bawahnya (textarea berisi kode iframe + tombol "Salin Kode Embed").
- **Wadah:** latar terang #EEF1F7, radius 26px, lebar maks 760px, padding 30px 20px 26px. Teks HTML asli — tampil penuh tanpa JavaScript; animasi reveal saat scroll hanya pemanis (IntersectionObserver + prefers-reduced-motion dihormati).
- **Kepala:** baris brand (logo 36px + nama brand, kata kedua tebal) → judul besar tebal (clamp 32–50px) → subjudul satu baris warna abu (maks ~52 karakter per baris).
- **Kartu batang segmen:** kartu putih (radius 22px, bayangan lembut) berisi judul kartu + subjudul + baris-baris (label kiri tebal, segmen tengah 12 kotak: terisi = gradasi aksen brand, "sampai maksimum" = aksen muda, kosong = abu #E4E8F2, rentang kanan tebal + satuan kecil) + legenda (dot minimum / sampai maksimum + satu catatan).
- **Grid kartu bernomor:** 2 kolom (1 kolom di ≤560px); tiap kartu putih berisi garis aksen 5px di atas, lingkaran nomor gradasi aksen, nama peran tebal, pil waktu (teks aksen di atas latar tint), dan satu kalimat + ikon SVG kecil.
- **Kotak seru:** wadah navy gelap #1B1F3B (radius 24px) berisi judul + satu aturan inti yang ditebalkan di awal kalimat.
- **Baris kredit (WAJIB):** di tengah, kecil, bertautan ke artikel ("{{JUDUL_ARTIKEL}} by {{BRAND}}." — format ringkas yang sama dengan baris kredit motion Penjelajah Data).
- **Warna:** latar dan teks sama di semua situs (terang #EEF1F7, tinta #14172B, abu #5B6180, garis #DDE2EE, navy #1B1F3B); yang berubah hanya aksen (variabel `--ix-vio`, `--ix-cyan`, `--ix-light`, `--ix-tint` di template — §5).

### 3B. Template "Lembar" (terang, gambar statis, pendukung) — untuk urutan visual berfoto

Dipakai bila infografisnya adalah **urutan gambar**: storyboard, langkah berfoto, sebelum/sesudah, perbandingan visual.

- **Latar:** putih gading bertekstur kertas (seperti contoh Sora), bukan putih polos.
- **Kepala:** judul huruf besar dengan spasi antar-huruf, satu baris kecil di bawahnya (versi • tahun • jenis • durasi/konteks).
- **Isi:** grid foto bernomor (contoh: 3×2). Tiap panel berbingkai tipis gelap + bingkai putih dalam, nomor di kotak gelap kecil di kiri atas panel.
- **Foto:** satu subjek/produk yang SAMA di semua panel (konsistensi adalah isi infografisnya). Foto boleh AI sebagai ilustrasi — bukan foto nyata subjek bernama (aturan foto vs AI tetap berlaku).
- **Teks di dalam gambar:** seminimal mungkin (hanya judul + nomor). Penjelasan tiap panel ditulis di badan artikel, bukan di dalam gambar.

### 3C. Template "Data Brief" (gelap, gambar statis, pendukung) — untuk infografis penjelas bila HTML tidak bisa dipakai

Dipakai bila infografisnya **menjelaskan sesuatu**: anatomi, langkah, jenis/tipe, perbandingan konsep, cara kerja.

- **Ukuran:** 1200×775 (landscape), WebP, <100KB (contoh Sora: ~50 KB).
- **Latar:** navy gelap pekat (seperti contoh Sora). Latar yang sama di semua situs — inilah ciri khas template ini.
- **Kepala:** logo brand kecil + "NAMA BRAND · DATA BRIEF" di kiri atas. Judul besar huruf besar tebal warna putih. Garis bawah gradasi (ungu→cyan di Sora; di situs lain mengikuti warna aksen brand — §5). Subjudul satu baris warna abu terang.
- **Isi — pilih satu dari dua bentuk:**
  - **Baris bernomor** (contoh "Anatomy of One Panel"): kartu kiri berisi diagram + label besar + 2 baris penjelasan; kanan 4–5 baris bernomor (lingkaran bernomor warna aksen), tiap baris = label huruf besar berwarna + satu kalimat.
  - **Kartu sejajar** (contoh "Four Shot Sizes"): 3–4 kartu sama besar; tiap kartu = diagram kecil + nama huruf besar tebal + sub-label berwarna + 2–3 baris penjelasan.
- **Kaki:** kiri "Brand · dari …" (sumber/konteks singkat), kanan "Brand — www.situs".
- **Warna teks:** putih untuk judul/nama, abu terang untuk isi, warna aksen hanya untuk label/nomor/sub-label. Jangan lebih dari 2 warna aksen dalam satu gambar.

## 4. Pembagian dengan motion "Penjelajah Data" (penting — jangan tumpang tindih)

Template 3A dan motion Penjelajah Data SAMA-SAMA infografis HTML yang disemat (berkas HTML mandiri + iframe + kotak salin + baris kredit). Pembagiannya berdasarkan ISI, bukan mekanisme:

- **Artikel STATISTIK (angka, tren, peringkat, perbandingan angka, toggle tahun) → motion HTML "Penjelajah Data"** (aturan 15 Nov 2026, standar media §2.4). Ciri: penghitung animasi, tombol geser tahun, batang perbandingan, latar gelap.
- **Panduan / infografis PENJELAS (anatomi, langkah, jenis/tipe, aturan praktis, perbandingan konsep) → Template 3A di sini.** Ciri: kartu batang segmen, grid kartu bernomor, kotak seru, latar terang.
- **Urutan visual berfoto (storyboard, sebelum/sesudah, langkah berfoto) → Template 3B.**
- **Bila HTML tidak bisa dipakai** (mis. platform yang menolak iframe) → Template 3C gambar statis.
- Paket artikel statistik: 1 featured + 4 infografis statis + 1 motion Penjelajah Data + 5 tabel + 5 FAQ + Metodologi + Referensi + screenshot bukti. Infografis statis dipasang BERDAMPINGAN dengan motion (ralat user 16 Nov 2026 18:26 — penafsiran "aturan baru menghapus infografis statis" salah). Infografis HTML Semat (Template 3A) hanya bila artikel punya bagian panduan/penjelas.

## 5. Warna aksen per situs — SELARAS DENGAN BRANDING WEBSITE (user 16 Nov 2026 18:14)

Wadah terang (#EEF1F7), tinta, dan kotak seru navy (#1B1F3B) SAMA di semua situs — itulah identitas template ini. Yang berubah per situs hanyalah warna aksen, diambil dari branding masing-masing website (diperiksa dari berkas referensi Sora + homepage live tiap situs, 16 Nov 2026). Salin nilai ini ke variabel `--ix-vio` (aksen 1), `--ix-cyan` (aksen 2), `--ix-light` (muda), `--ix-tint` (tint pil) di template.

| Situs | Aksen 1 (utama) | Aksen 2 | Muda | Tint pil | Sumber |
|---|---|---|---|---|---|
| Sora Digital | #6C4DFF ungu | #22D3EE cyan | #CFC6FF | #EFEBFF | Berkas `re1-infografis-motion.html` |
| Garuda Website | #FFEB00 kuning | #FFD400 kuning gelap | #FFF7CC | #FFF9DB | Featured dominan kuning (standar media) |
| Garuda Citizen | #FFD400 kuning | #F9C100 kuning tua | #FFF3C4 | #FFF9DB | Palet navy + #FFD400; #F9C100 dari homepage |
| Garuda Bengkulu | #FFD400 kuning | #F9C100 kuning tua | #FFF3C4 | #FFF9DB | Sama seperti Citizen (satu keluarga) |
| Digital Bordir | #043230 teal gelap | #CBFF54 lime | #E9FFC4 | #D9E8E4 | Template Brikly (standar Bordir) |
| Digital Sablon | #043230 teal gelap | #377A00 hijau | #DCEAD3 | #D9E8E4 | Homepage live (teal + hijau) |
| Pusat Bordir | #043230 teal gelap | #1B6B57 teal terang (turunan) | #BFE3D8 | #D9E8E4 | Teal trio (dipakai di tabel artikel Pusat); aksen kedua turunan dari hue yang sama |
| Bunda Usaha | #0B57CF biru | #08102B navy | #DCE8FB | #E4ECFB | Homepage Blogspot live (navy + biru) |
| WP.com GLOBAL INDO AURA (xmagazineindo) | #FF5600 oranye | #3B2B27 cokelat gelap | #FFD9C2 | #FFE9DC | Homepage WordPress.com live (oranye + cokelat) |

Aturan: aksen 1 dan 2 HARUS dari branding situs — jangan pakai ungu→cyan Sora di situs lain. Bila branding sebuah situs berubah, tabel ini diperbarui dulu, baru template-nya. Template 3B–3C (gambar statis) mengikuti aksen yang sama.

## 6. Produksi

### 6A. Template 3A (HTML semat) — cara kerja

1. Salin `~/workspace/standar-infografis/template-infografis-html-semat.html`, ganti variabel warna aksen brand + semua `{{...}}` (brand, logo, judul, isi kartu/bar/panel, callout, baris kredit).
2. Simpan sebagai berkas `.html`, unggah ke Pustaka Media situs (jangan hotlink).
3. Sematkan di artikel dengan iframe (`width="760"`, `height` disesuaikan dengan tinggi isi — contoh Sora: 1400) + kotak semat di bawahnya (textarea berisi kode iframe + tombol "Salin Kode Embed", tanpa judul dan tanpa paragraf keterangan — sama seperti kotak embed motion).
4. Cek di HP 360px: kartu menumpuk 1 kolom, batang segmen tetap terbaca, tidak ada teks terpotong.

### 6B. Template 3B–3C (gambar statis)

- **Alat: GEMINI (perintah user 16 Nov 2026 21:40 — "Untuk standar infografis pembuatannya di Gemini").** Infografis dibuat di Gemini, dengan prompt baku template ini. ChatGPT dan PIL hanya cadangan bila Gemini tidak bisa dipakai (mis. teks harus presisi dan Gemini salah eja berulang — PIL bila perlu). Catatan: ini KHUSUS infografis — untuk gambar umum lainnya tetap berlaku standar media §2.3 (ChatGPT alat utama, Gemini/Flow cadangan).
- **Periksa ejaan teks di dalam gambar sebelum pasang** — generator gambar sering salah eja, dan salah eja di dalam gambar tidak bisa diperbaiki dengan edit teks. Bila ada satu huruf salah, gambar dibuat ulang.
- **Konsistensi foto panel (Template 3A):** subjek/produk yang sama di semua panel; bila satu panel menyimpang (warna/bentuk berubah), panel itu dibuat ulang — jangan dipasang.
- **Penamaan berkas:** `infografis-<topik>-<isi>.webp` (contoh: `infografis-anatomi-panel.webp`). Bila nama sama sudah ada di Pustaka Media, WordPress menambah sufiks `-1` — catat sufiks itu di draf.
- **Alt + caption:** alt = apa yang dijelaskan infografis (bukan kata kunci); caption jujur, satu baris.

## 7. Verifikasi (gate pra-terbit)

- [ ] Teks terbaca di HP 360px (tiap blok ≤2 baris, tidak terpotong, tidak meluber).
- [ ] Ejaan semua teks di dalam gambar benar.
- [ ] Nomor/urutan benar dan berurutan.
- [ ] Satu ide per blok — tidak ada blok yang memuat dua hal.
- [ ] Branding benar (nama brand + "DATA BRIEF" + kaki).
- [ ] Berkas WebP, <100KB, HTTP 200 di URL persis yang dirujuk halaman.
- [ ] Bukan infografis data (bila isinya angka/tren, harusnya motion Penjelajah Data — lihat §4).

## 8. Penerapan

- Berlaku mulai infografis berikutnya di semua situs.
- Infografis lama (V.1, navy PIL, dan sejenisnya) TIDAK dibuat ulang massal — diganti ke konsep ini saat artikelnya di-refresh (pola yang sama seperti standar AI Overview dan standar WebP).
- Sora sudah memakai template ini di artikel storyboard (R-E1) — itu referensi hidupnya.

## 9. Hubungan dengan standar lain

| Standar lain | Hubungan |
|---|---|
| Standar Media Pendukung (`standar-media-pendukung.md`) | **Dipakai bersama.** Format WebP §1.5, aturan foto vs AI §2.2, dan verifikasi media §6 berlaku penuh untuk infografis konsep ini. |
| Motion "Penjelajah Data" (standar media §2.4) | **Pembagian kerja (§4).** Data → motion; penjelas → konsep ini. |
| Standar Artikel Statistik | **Dipakai bersama.** Paket statistik: 4 infografis statis + 1 motion (berdampingan); Template 3A hanya untuk bagian panduan/penjelas di artikel statistik. |
| Standar per situs (Bunda Usaha, Citizen, dsb.) | **Dipakai bersama.** Gaya visual khas tiap situs tetap; yang diseragamkan adalah sistem infografis (template, disiplin blok, format). |

## 10. Riwayat

- 16 Nov 2026: konsep dibuat atas perintah user, dari tiga infografis artikel storyboard Sora (https://www.sora.ai.in/blog/product-video-storyboard/). Pembagian dengan Penjelajah Data ditetapkan (§4); dua template ditetapkan (§3); warna aksen per situs dicatat (§5).
- 16 Nov 2026 18:11 (koreksi user, screenshot + "Seperti ini"): model UTAMA adalah infografis HTML semat `re1-infografis-motion.html` — dokumen direvisi: Template 3A (HTML Semat) jadi utama, gambar statis jadi pendukung (3B–3C); pembagian dengan Penjelajah Data diperbaiki (sama-sama HTML semat, dibedakan dari isi); template siap pakai dibuat (`~/workspace/standar-infografis/template-infografis-html-semat.html`).
- 16 Nov 2026 18:14 (user: "Warna infografis.. selaras kan dengan warna branding website"): §5 ditulis ulang — aksen tiap situs diambil dari branding-nya masing-masing (diperiksa dari homepage live + dokumen standar); ungu→cyan Sora tidak boleh dipakai di situs lain.
- 16 Nov 2026 18:15–18:26: paket artikel statistik — penafsiran "aturan baru menghapus infografis statis" (18:15) DIRALAT user 18:26 ("Ralat infografis statis juga pasang"): 4 infografis statis TETAP dipasang berdampingan dengan motion; paket = 1 featured + 4 infografis statis + 1 motion + 5 tabel + 5 FAQ + Metodologi + Referensi + screenshot bukti. Referensi tanpa URL mentah panjang (judul sumber jadi teks tautan — aturan 18:22, berlaku semua artikel).
- 16 Nov 2026 21:40 (user: "Untuk standar infografis pembuatannya di Gemini"): §6B diubah — infografis dibuat di GEMINI (alat utama); ChatGPT dan PIL hanya cadangan. Sebelumnya: ChatGPT alat utama, Gemini cadangan. Perubahan ini KHUSUS infografis; gambar umum lainnya tetap mengikuti standar media §2.3.
