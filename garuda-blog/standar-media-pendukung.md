# Standar Media Pendukung — Semua Situs

**Status: FINAL — 14 November 2026; DIPERLUAS 16 November 2026 (berlaku semua situs); DIREVISI 20 November 2026 (ralat infografis statis berdampingan motion, Gemini alat utama infografis, paket media PR, relevansi featured, bentuk akhir kotak semat + baris kredit).**
**Disusun: 14 November 2026, atas perintah user ("pelajari dan buat standar media pendukungnya").**
**Ruang lingkup: SEMUA situs — Garuda Website, Garuda Citizen (root + Bengkulu), Digital Bordir, Digital Sablon, Pusat Bordir, Bunda Usaha, WordPress.com GLOBAL INDO AURA, dan Sora (klien). Berlaku untuk artikel baru, refresh, dan semua media baru yang dibuat/dipasang. Perluasan diputuskan user 16 Nov 2026 16:51 ("Buat standar gambar yang di update untuk semua situs di kompres dalam bentuk Webp").**
**Acuan tunggal media.** Dokumen ini menggantikan §4 Standar Refresh (`standar-refresh-seo-link-building.md`) dan §7.2 Standar Artikel SEO & Link Building (`standar-artikel-seo-link-building.md`) sebagai acuan media — keduanya tetap berlaku untuk non-media, dan bila bertentangan soal media, yang berlaku adalah dokumen ini.

## 0. Asal-usul standar ini

Standar ini diekstrak dari media yang sudah terbukti live di tangan user, bukan dari teori:

1. **Pilot "Apa itu Backlink" (46474)** — 2 infografis (komprehensif + cara aman), media lama dipertahankan semua; pilot disetujui user 14 Nov 2026 22:59 ("Sudah oke..").
2. **Refresh P0 Batch 1–3 (13 artikel live, 14 Nov 2026)** — 571, 3284, 3467, 3614, 3746, 26086, 26799, 27073, 27616, 28058 (sedang dipasang): pola 2 infografis per artikel (1 komprehensif + 1 praktis/langkah) + screenshot bukti + tabel.
3. **"9 Faktor Ranking Google" (34430)** — saga infografis navy → V.1 → PRO → PRO2 (user: teks lebih besar, penuh warna, desain profesional, spasi lebih lega).
4. **Klaster AI Overviews (48634)** — 2 infografis navy + 1 screenshot nyata hasil pencarian Google ("apa itu backlink") yang dipotong dan diunggah ke Pustaka Media.
5. **Audit SEO & link building (13 Nov 2026)** — 518 artikel: 216 (42%) tanpa gambar isi, 46 artikel dengan 138 URL gambar rusak, 441 (85%) tanpa tabel, 118 artikel dengan ≥1 alt kosong, 11 gambar ber-alt/URL "infografis", 29 artikel menyebut "screenshot".
6. **Franchise Batch 1 & 2 (19 merek)** — pola 1 screenshot resmi sebagai bukti harga + 1 infografis biaya 900×1200 + 5 FAQ.
7. **Pelajaran lapangan 14 Nov 2026** — bot wall (27616: Ahrefs/Seobility/SmallSEOTools terhalang Turnstile, 6 blok gambar rusak tidak terganti → gate QC GAGAL); sufiks ukuran (26086: varian `Backlink-Checker-Gratis-601x1024.webp` 404 padahal berkas dasarnya hidup); hotlink (3614: 12 gambar googleusercontent diunduh dan diunggah ulang ke Pustaka Media); screenshot resmi (3746: 4 screenshot baru Yoast 28.8 dari ps.w.org).

## 1. Prinsip dasar

### 1.1 Media adalah bukti, bukan hiasan

Setiap media baru harus menjawab satu pertanyaan: **"Bukti apa yang ditunjukkannya?"**

- Screenshot menunjukkan angka/fakta itu benar-benar ada di sumber resmi.
- Infografis meringkas data yang tersebar di badan artikel menjadi satu gambar yang bisa dibaca dalam 10 detik.
- Foto nyata menunjukkan subjeknya benar-benar ada dan seperti itu wujudnya.
- Tabel menunjukkan perbandingan/angka yang bisa dicek baris per baris.
- Media yang tidak menjawab pertanyaan itu adalah hiasan — dan hiasan tidak dibuat.

### 1.2 Pertahankan dulu, ganti bila tidak relevan, tambah bila klaim tanpa bukti

Urutan kerja media di setiap artikel, tanpa kecuali:

1. **PERTAHANKAN** semua media yang sudah ada di artikel (aturan global media, user 12 Nov 2026 18:50).
2. **GANTI** media yang rusak atau tidak relevan (lihat §4).
3. **TAMBAH** media untuk klaim data penting yang belum punya bukti visual (aturan user 14 Nov 2026 21:40).
4. **HAPUS** hanya bila user menyetujui secara eksplisit — tidak pernah atas inisiatif sendiri.

### 1.3 Satu media, satu bukti

Jangan dua media menunjukkan hal yang sama. Bila satu infografis sudah meringkas 5 langkah, jangan tambah screenshot yang isinya 5 langkah yang sama. Bila satu screenshot sudah membuktikan harga, jangan tambah infografis harga yang sama. Kelebihan media membuat artikel berat dan pembaca bingung mana yang dipercaya.

### 1.4 Verifikasi live dengan URL persis

Media yang "ada di editor" belum tentu "hidup di halaman". Yang dihitung adalah URL persis yang dirujuk halaman live — termasuk sufiks ukuran (`-359x479`, `-601x1024`, `-1024x303`). Varian ukuran bisa 404 walau berkas dasarnya HTTP 200 (pelajaran 26086). Gate QC gagal bila ada satu gambar 404 di halaman live (preseden 27616).

### 1.5 Semua gambar dikompres ke WebP (aturan global, 16 Nov 2026)

Perintah user 16 Nov 2026 16:51 ("Buat standar gambar yang di update untuk semua situs di kompres dalam bentuk Webp"). Berlaku untuk SEMUA situs, semua media baru:

- **Semua gambar baru WAJIB WebP** — featured, gambar pendukung, foto, screenshot, infografis statis, logo, dan ikon. Tidak ada lagi JPG/PNG baru di artikel, kecuali pengecualian di bawah.
- **Foto / featured / ilustrasi:** WebP lossy, kualitas ~80, target **<100KB per berkas** (featured 1200×675 <100KB — sudah berlaku di cron harian trio Bordir/Sablon/Pusat).
- **Logo / ikon / gambar bertransparansi:** WebP **LOSSLESS** supaya alpha dipertahankan. **JPG DILARANG untuk logo transparan** — JPG tidak bisa transparan; logo transparan yang disimpan sebagai JPG akan berlatar hitam/putih (preseden 16 Nov 2026: logo footer Bengkulu versi JPG berlatar hitam; diganti WebP lossless transparan 9 KB — lebih kecil dari PNG-nya).
- **Screenshot berisi teks:** WebP lossless bila teksnya kecil/rapat; bila lossy, kualitas harus cukup tinggi supaya teks tetap terbaca di HP 360px.
- **Gambar lama yang sudah live (JPG/PNG): TIDAK diganti massal** — dikonversi ke WebP saat artikelnya di-refresh/disenguh (pola yang sama seperti standar AI Overview: diperbaiki saat refresh, bukan sekaligus). Bila satu gambar lama rusak/404, penggantinya WAJIB WebP.
- **PENGECUALIAN TUNGGAL — postingan Google Business Profile (GBP):** komposer GBP **MENOLAK WebP** (terbukti Sablon batch 1, 13 Nov 2026) — gambar yang diunggah ke postingan GBP **WAJIB JPG**. Pengecualian ini HANYA untuk berkas yang diunggah ke GBP, bukan untuk gambar di artikel.
- **Verifikasi:** sebelum pasang, cek format + ukuran berkas di Pustaka Media. Gate QC gagal bila ada gambar baru bukan WebP (kecuali berkas GBP).

## 2. Jenis media pendukung

| # | Jenis | Kapan dipakai | Spesifikasi | Contoh yang sudah live |
|---|---|---|---|---|
| 1 | **Gambar unggulan (featured)** | Setiap artikel; satu-satunya gambar yang boleh ilustrasi sinematik | 1200×675 WebP (master 1600×900); sinematik, dominan kuning 60–70% (#FFFF00/#FFEB00); watermark kecil "GARUDA SEO" kanan bawah; tanpa teks lain; foto asli TIDAK dipakai sebagai featured. **Gambar unggulan HARUS relevan dengan topik artikelnya, bukan sekadar sinematik generik yang bagus (user 18 Nov 2026 14:12).** | 516/518 featured hidup (audit 13 Nov); featured AI Overviews 48631 |
| 2 | **Screenshot bukti** | Klaim angka/fakta yang sumbernya punya tampilan (dashboard, halaman harga resmi, hasil pencarian, panel tool) | Diunggah ke Pustaka Media (jangan hotlink, jangan menumpang layanan screenshot eksternal); potong (crop) ke bagian yang membuktikan klaim; alt + caption menyebut sumber + tanggal | Screenshot AI Overview "apa itu backlink" (48634); 4 screenshot Yoast 28.8 dari ps.w.org (3746) |
| 3 | **Infografis** | Data perlu diringkas/diagram (langkah, perbandingan, cara kerja, piramida nilai, timeline) | 900×1200 WebP; teks isi/deskripsi minimal ~20px pada lebar 900px (versi PRO ~24px); bila tidak muat, pendekkan kalimat — jangan kecilkan font; tanpa baris sumber di dalam gambar; branding "GARUDA SEO" kanan bawah; ikon Garuda SEO asli (kotak kuning + bentuk geometris hitam), bukan burung AI. **Infografis data → motion "Penjelajah Data" + infografis statis berdampingan (§2.4, ralat 16 Nov 2026); infografis penjelas → Template HTML Semat (lihat standar-infografis-semua-situs.md).** | 25+ infografis Batch 1–3 + pilot; 34430 PRO2 |
| 4 | **Foto nyata** | Subjeknya nyata dan bernama (tempat, produk, orang, alat, pemandangan) | Foto asli dari subjeknya; sumber ditulis di caption (nama sumber + tahun/lokasi bila arsip); arsip lama yang nyata tetap dihitung foto asli asal caption jujur; bila tidak ada foto nyatanya, entri dibiarkan tanpa foto — tidak diganti AI/poster/infografis/kartu ucapan | Foto pengelola kanal digital (pilar Digital Marketing Citizen); foto nyata alat di dalam artikel (bukan featured) |
| 5 | **Video / motion** | Ada video resmi yang menjelaskan topik; artikel statistik wajib 1 motion | Embed YouTube resmi; motion 4:3 di blog, 16:9 di YouTube; kotak embed hanya kolom kode + tombol salin, tanpa judul/deskripsi, dengan tautan balik otomatis ke artikel terkait | Embed YouTube dipertahankan di 28058 |
| 6 | **Tabel** | Data tabular: perbandingan, harga, langkah berjangka, status | Warna template default; 14px; satu baris per sel; min-width + scroll horizontal via CSS tema (figure overflow-x:auto); caption jujur di bawah tabel; di HP tabel memang lebih lebar dari layar dan digeser ke kiri — itu desain, bukan rusak | Tabel harga 7 tool (26086); tabel Rencana Belajar 30 Hari (28058); tabel 13 nama algoritma (27073) |

### 2.1 Infografis — palet dan layout

**DICABUT 15 Nov 2026 (user: "ganti semua") — V.1 diganti Penjelajah Data untuk semua infografis (lihat §2.4). Isi bagian ini disimpan sebagai arsip palet/layout lama, bukan standar berlaku.**

**Palet baku: V.1 (teal #26B2D3 + oranye #E96F2C + gelap #2B3A42, latar #F2F2F2).** Diputuskan user 14 Nov 2026 23:17 (mengirim template referensi V.1 + timeline dan bertanya "Bisa infografisnya seperti ini?"). Palet navy + #FFD400 yang dipakai Batch 2–3 + pilot adalah palet kerja sementara dari standar uji coba §7 — konfliknya sudah dicatat sebagai keputusan menunggu user sejak 14 Nov, dan user memutuskan V.1. Infografis navy yang sudah live tetap navy sampai user memerintahkan dibuat ulang ke V.1 (lihat §8).

**Layout menurut isi:**

- **Isi umum** (cara kerja, nilai/dampak, faktor, perbandingan): layout V.1 — donat (INFO1), lingkaran pangsa/market-share, diagram core concept (pusat + node), piramida/prioritas.
- **Urutan waktu / sejarah**: layout timeline — jalur titik-titik menanjak/diagonal, simpul tahun berbentuk lingkaran, tiap tahap pil/kotak warna dengan ikon, palet vibrant (oranye, coral, teal, biru). Contoh: timeline 2011–2026 (26873).
- **Langkah / cara**: daftar bernomor vertikal dengan ikon per langkah (contoh: "5 langkah menilai penjual" 27616, "6 langkah riset keyword" 26799).

**Penyebaran:** infografis disebar merata di sepanjang artikel, tidak bergerombol di satu bagian. Pola kerja yang terbukti: **2 infografis per refresh** (1 komprehensif + 1 praktis/langkah), masing-masing di bagiannya sendiri.

### 2.4 Infografis data — aturan baku "Penjelajah Data"

**Aturan baku (user 15 Nov 2026; DIRALAT 16 Nov 2026 18:26):** infografis yang menyajikan DATA (angka, perbandingan, tren, peringkat) dibuat sebagai motion HTML "Penjelajah Data" — DAN infografis statis tetap dipasang BERDAMPINGAN dengan motion (paket artikel statistik: 1 featured + 4 infografis statis + 1 motion + 5 tabel + 5 FAQ + Metodologi + Referensi + screenshot bukti). Penafsiran sebelumnya ("aturan baru menghapus infografis statis data") SALAH dan sudah diralat — jangan ulangi.

- **Isi:** 3 angka kunci (penghitung animasi), tombol geser tahun bila ada
  data 2 tahun sebanding, batang perbandingan, branding "GARUDA SEO" +
  catatan tambahan bila ada (mis. "Identitas media sosial adalah akun,
  bukan individu unik.") + baris kredit WAJIB — bentuk baku (user 16 Nov 2026 17:16, Opsi 1 ringkas, berlaku semua situs): `"[Judul Artikel] oleh [Brand] — data ini bebas dikutip dan disematkan."` Dua tautan saja: [Judul Artikel] menaut ke halaman statistik terkait, [Brand] menaut ke homepage. Tanpa branding lain (tanpa logo, tanpa teks brand tambahan). TANPA baris
  sumber eksternal — sumber sudah ada di Referensi di bawah artikel
  (aturan user 15 Nov 2026). Baris kredit itu PENTING: itulah tautan yang
  otomatis didapat saat orang melakukan embed (kode embed = motion
  lengkapnya).
- **Teks adalah teks HTML asli** yang me-reflow di HP. Responsif: container
  width:100% (maks 720px), kartu penghitung flex-wrap:wrap
  (flex:1 1 150px, min-width:0), menumpuk ke bawah di ≤560px. Satu file
  mandiri tanpa dependensi eksternal + versi semat Custom HTML;
  menghormati prefers-reduced-motion.
- **Warna teks WAJIB eksplisit** (color di CSS tiap elemen teks) — warna
  tema (mis. h2 gelap) menimpa warna putih warisan dari container; judul
  motion sempat tampil gelap di atas latar gelap di halaman live
  (pilot Internet 2026, 15 Nov 2026). Periksa judul di halaman live,
  bukan hanya di pratinjau editor.
- **Kotak semat di bawah motion — BENTUK AKHIR (18 Nov 2026 06:36–06:39):** kolom kode SATU baris saja (textarea rows="1" wrap="off", white-space:pre, overflow-x:auto, ~40px), TANPA teks judul; hanya kolom + tombol pill "Salin kode semat" (aksen brand; inline onclick, tanpa `=>`, tanpa blok script). TANPA judul H3 dan TANPA paragraf keterangan (perintah user 11 Nov 2026). Preseden live: kotak embed motion TikTok 2025 (11 Nov 2026).
- **Alasan:** infografis gambar mengecil utuh di HP — landscape 1200px
  tampil skala 0,26, teks ~7px, tidak terbaca (inventaris 34 artikel
  statistik Garuda, 15 Nov 2026,
  `~/workspace/garuda-blog/inventaris-statistik-penjelajah-data.md`).
- **V.1 DICABUT** (keputusan user 15 Nov 2026, "ganti semua"): Penjelajah Data berlaku untuk SEMUA infografis — data maupun konseptual (cara kerja, konsep, piramida, timeline dibuat sebagai motion HTML; layout/diagramnya diadaptasi ke HTML, bukan gambar statis).
- **Infografis statis berdampingan (ralat 16 Nov 2026 18:26):** untuk artikel statistik, 4 infografis statis dipasang BERDAMPINGAN dengan motion Penjelajah Data (bukan pengganti). Infografis statis mengikuti Template HTML Semat / "Lembar" terang bila artikel punya bagian panduan/penjelas (lihat standar-infografis-semua-situs.md); bila visualnya tidak bisa dibangun dalam HTML (peta, tangkapan layar antarmuka asli, foto), gambar statis dipakai langsung — teksnya harus tetap terbaca di HP 360px (orientasi portrait atau dipecah beberapa gambar).
- **Motion 7-slide lama di artikel statistik DIGANTI Penjelajah Data**
  (keputusan user 15 Nov 2026); berkas lama tetap di Pustaka Media
  (aturan global media: jangan hapus). Rollout diuji satu pilot dulu
  (Internet 2026, pos 47829).

### 2.2 Foto vs AI — batas yang tidak boleh dilanggar

- Foto di DALAM artikel WAJIB foto asli dari subjek yang namanya tertulis (sumber di caption).
- Gambar AI sinematik HANYA untuk gambar unggulan (featured) 1200×675 tanpa teks/watermark/logo, sebagai ilustrasi suasana, bukan dokumentasi.
- Foto AI yang disajikan seolah foto nyata subjek tertentu DILARANG di mana pun.
- Screenshot dari sumber sekunder yang disajikan seolah bukti DILARANG — bila screenshot resmi tidak bisa diambil, penggantinya foto nyata atau infografis baru (aturan user 12 Nov 2026 17:25).

### 2.3 Alat produksi

- **Infografis:** dibuat di **Gemini** (alat utama, user 16 Nov 2026 21:40); ChatGPT dan PIL hanya cadangan. Pengecualian ini KHUSUS infografis — gambar umum lainnya tetap ChatGPT utama. Generator PIL (script `buat-infografis-*.py` di folder media artikel) tetap bisa dipakai bila perlu hasil yang bisa diulang dan diubah teksnya tanpa menggambar ulang.
- **Featured:** dibuat asisten di Gemini (bukan ChatGPT) — gambar buatan user hanya sebagai contoh.
- **Screenshot:** diambil dari sumber resmi; bila browser terhalang bot check (Cloudflare Turnstile), jangan memaksa berulang kali — catat sebagai "gagal diambil" di draf dan serahkan ke user (lihat §4.3).
- **Penamaan berkas:** `infografis-<topik>-<isi>-900x1200.webp`, `ss-<sumber>-<topik>.webp`. Bila nama sama sudah ada di Pustaka Media, WordPress menambah sufiks `-1` — catat sufiks itu di draf, karena URL persisnyalah yang diverifikasi.

## 3. Identifikasi kebutuhan media (sebelum produksi)

Setiap artikel yang masuk antrean refresh WAJIB melewati identifikasi media dulu — sebelum draf ditulis. Identifikasi dilakukan dari data live (REST API + cek HTTP), bukan dari ingatan.

### 3.1 Enam kondisi media (urut prioritas — yang lebih berat "menang")

| # | Kondisi | Tanda | Tindakan |
|---|---|---|---|
| 1 | **GAMBAR RUSAK** | ≥1 gambar isi HTTP 404, atau featured hilang | Ganti (§4.2) — perbaiki dulu sebelum apa pun; gambar pecah merusak kepercayaan pembaca |
| 2 | **TANPA GAMBAR ISI** | 0 gambar di badan artikel | Tambah (§4.3): minimal 1 infografis + 1 tabel di refresh |
| 3 | **ISI BASI (media usang)** | Screenshot tampilan tool/situs yang sudah berubah versi; ilustrasi berisi angka/nama yang sudah tidak berlaku; foto produk/merek yang sudah tidak ada atau ganti nama | Ganti (§4.2) dengan screenshot/foto/infografis yang sekarang |
| 4 | **BUKTI LEMAH** | Klaim data penting tanpa bukti visual (tanpa screenshot/infografis/foto yang membuktikannya) | Tambah (§4.3): screenshot resmi → foto nyata → infografis |
| 5 | **ALT KOSONG** | ≥1 gambar tanpa alt text | Isi alt-nya saat refresh (alt = apa yang ditampilkan gambar, bukan kata kunci) |
| 6 | **TANPA TABEL** | 0 tabel padahal artikelnya membandingkan/mendaftar angka | Tambah 1 tabel yang merangkum inti artikel |

### 3.2 Hasil identifikasi — audit 13 November 2026 (518 artikel SEO & link building)

| Temuan | Jumlah | Artinya untuk antrean |
|---|---|---|
| Tanpa gambar di dalam isi | 216 (42%) | Kelemahan media terbesar. Refresh artikel-artikel ini WAJIB menambah media, bukan hanya mengganti tanggal |
| Gambar rusak (404) | 46 artikel, 138 URL | P0 — diperbaiki dulu. 16 di antaranya PILAR |
| Tanpa tabel | 441 (85%) | Hampir semua refresh butuh 1 tabel baru |
| Tanpa Referensi/Sumber | 372 (72%) | Media tanpa sumber tertulis = klaim tanpa bukti; Referensi ditambah bersama medianya |
| Alt gambar kosong | 118 artikel | Diisi saat refresh, tanpa pekerjaan terpisah |
| Menyebut "infografis" di teks, tapi gambarnya tidak ada | 61 artikel menyebut, 11 punya gambarnya | Teks yang menjanjikan infografis harus ditepati — buat infografisnya atau hapus janjinya |
| Menyebut/mengandung "screenshot" | 29 artikel | Cek satu per satu: screenshot-nya masih hidup dan masih relevan? |

**Per subtema (di mana lubangnya paling besar):**

- **Pedia / definisi istilah (219 artikel): 133 tanpa gambar isi.** Definisi butuh 1 infografis komprehensif yang memvisualkan istilahnya + 1 tabel (definisi vs istilah mirip / ciri-ciri).
- **SEO tools / review (36 artikel): 16 tanpa gambar isi, 14 berkesan AI ≥8.** Review tool tanpa screenshot tool-nya tidak bisa dipercaya: screenshot harga + fitur resmi per tool, tabel perbandingan, infografis langkah.
- **Algoritma & update Google (18 artikel): 17 tanpa tabel.** Update butuh timeline infografis + tabel status (nama update, tanggal, dampak).
- **Keyword research (24 artikel): 19 tanpa tabel.** Butuh tabel alat + infografis kurva long-tail/langkah.
- **Link building / backlink (49 artikel): 39 tanpa tabel.** Butuh tabel perbandingan cara + infografis risiko vs alternatif.
- **SEO umum / panduan (71 artikel): 54 tanpa FAQ, 22 tanpa gambar isi.** Panduan butuh 2 infografis + tabel rencana + FAQ.

### 3.3 Cara menulis identifikasi di draf

Setiap draf refresh memuat bagian "Daftar gambar" dengan format ini (contoh dari 28058):

- Featured: media ID — TETAP / DIGANTI (alasan).
- Gambar isi DIPERTAHANKAN (URL persis + status HTTP).
- Gambar isi DIGANTI (URL lama + alasan + berkas pengganti + alt + caption baru).
- Gambar isi DITAMBAH (klaim yang dibuktikan + jenis media + posisi).
- Video DIPERTAHANKAN / DITAMBAH.
- Media baru (file lokal, belum diunggah): nama berkas + posisi + alt + caption.

Draf yang tidak memuat daftar ini dianggap belum siap masuk antrean (aturan stok draf: draf masuk antrean HANYA bila sudah lolos checker paragraf + checklist QC).

### 3.4 Hitung media yang sudah ada di artikel lama — per peran, bukan per jumlah (20 Nov 2026)

Sebelum menentukan apa yang ditambah, hitung dulu media pendukung yang SUDAH ADA di artikel lama. Yang dihitung adalah media yang masih hidup (HTTP 200 di URL persisnya) dan masih relevan dengan teks di sekitarnya.

- **Hitung per PERAN, bukan per jumlah.** Paket minimal (§7) terdiri dari peran-peran: infografis peringkas, screenshot bukti, foto nyata, tabel perbandingan, video/motion. Per peran dicek: sudah adakah media hidup dan relevan yang mengisi peran itu? Hanya peran yang BELUM terisi yang dibuat/ditambah.
- **Media lama yang hidup dan relevan DIHITUNG sebagai bagian dari paket.** Artikel lama bukan "tanpa media" hanya karena medianya lama — empat gambar lama yang hidup dan relevan tetap dihitung, bukan diabaikan.
- **Yang TIDAK dihitung:** gambar rusak (404), gambar tidak relevan dengan bagiannya, gambar yang isinya sudah tidak berlaku (angka/nama/versi usang). Alt kosong tidak membatalkan hitungan, tetapi alt-nya harus diisi saat refresh (§3.1 kondisi 5).
- **Rumusnya:** KEKURANGAN = paket minimal jenis artikel itu (§7, disesuaikan §7.1) − peran yang sudah terisi media lama. Hanya kekurangannya yang dibuat/ditambah.
- **Contoh:** 43507 (2.080 kata) sudah punya 4 gambar lama + 1 tabel → peran tabel terisi, peran visual contoh terisi; yang belum terisi tinggal infografis peringkas + screenshot bukti. Kekurangannya 2 peran itu saja, bukan paket penuh dari nol.

## 4. Keputusan per media: pertahankan / ganti / tambah / hapus

### 4.1 Pertahankan

- Semua gambar lama yang hidup dan masih relevan dengan teks di sekitarnya — tanpa kecuali.
- Featured yang sudah live (kecuali user memerintahkan baru).
- Embed video yang masih relevan.
- Berkas lama tetap disimpan di Pustaka Media — hanya bloknya yang diganti, jadi bisa dikembalikan bila keliru.

### 4.2 Ganti (bila rusak atau tidak relevan)

**Cara menilai relevansi** (ide disetujui user 13 Nov 2026 14:16): tiap gambar dicek terhadap teks di sekitarnya. Tidak relevan bila: screenshot tampilan tool/situs yang sudah berubah versi; ilustrasi berisi angka/nama yang sudah tidak berlaku; foto produk/merek yang sudah tidak ada atau ganti nama; gambar generik yang isinya tidak nyambung dengan bagiannya.

**Urutan pengganti** (jangan loncat — coba dari atas):

1. Screenshot baru dari sumber resmi yang sama.
2. Foto nyata subjek yang sekarang.
3. Infografis baru yang merangkum poin bagiannya.
4. Ilustrasi sinematik gaya Garuda.

**Dilarang:** gambar AI yang disajikan seolah foto nyata; screenshot sumber sekunder yang disajikan seolah bukti.

**Cara kerja:** draf memuat daftar penggantian (gambar lama → alasan → gambar baru → alt/caption baru); user menyetujui sekali per batch, bukan per gambar.

### 4.3 Tambah (bila klaim data penting belum punya bukti visual)

Aturan user 14 Nov 2026 21:40: setiap klaim data penting yang belum punya bukti visual DITAMBAHI media pendukung. Urutan pilihan sama seperti §4.2 (screenshot resmi → foto nyata → infografis → ilustrasi sinematik).

**Bila screenshot resmi tidak bisa diambil** (bot wall / Turnstile / kuota habis — preseden 27616):

- Jangan memaksa berulang kali dan jangan diam-diam membiarkan blok rusak tanpa catatan.
- Tulis di draf: media apa yang gagal diambil, dari sumber mana, dan apa pengganti yang dipakai.
- Bila tidak ada pengganti yang layak: blok lama DIPERTAHANKAN dan dicatat sebagai "menunggu keputusan user" — lalu user memutuskan: screenshot dari HP user, ganti infografis, atau biarkan.
- Artikel dengan media rusak yang dibiarkan TIDAK LOLOS gate QC (preseden 27616) — itu konsekuensi yang jujur, bukan kegagalan proses.

### 4.4 Hapus — hanya dengan persetujuan user

Media yang ada di artikel JANGAN DIHAPUS atas inisiatif sendiri. Bila satu gambar diragukan, biarkan dulu dan tanyakan. Pengecualian yang sudah disetujui user per kasus (bukan pola umum): gambar Janji Jiwa di Kopi Kenangan; dua gambar harga lama Fore Coffee; dan 26 blok gambar lama di 3746 yang dihapus tanpa pengganti karena drafnya memang memerintahkan demikian dan user menyetujui drafnya.

## 5. Spesifikasi produksi (ringkas — detail alat di §2.3)

| Jenis | Ukuran | Format | Teks minimum | Alt | Caption |
|---|---|---|---|---|---|
| Featured | 1200×675 (master 1600×900) | WebP | — (tanpa teks selain watermark) | Judul artikel | — |
| Infografis | 900×1200 | WebP | ~20px isi (PRO ~24px) | Apa yang diringkas infografis | "Infografis: …" + isi ringkasnya |
| Screenshot bukti | Sesuai sumber (potong ke bukti) | WebP (lossless bila teks rapat) | — | Apa yang dibuktikan + sumber | Sumber + tanggal akses |
| Foto nyata | Sesuai subjek | WebP | — | Subjek + konteks | Sumber + tahun/lokasi |
| Tabel | Lebar isi (scroll di HP) | Blok tabel WP | 14px, satu baris per sel | — | "Tabel: …" + apa yang dibandingkan |

**Penamaan dan penyimpanan:** semua media baru diunggah ke Pustaka Media (jangan hotlink, jangan layanan screenshot eksternal). Nama berkas mengikuti §2.3. Bila nama sama sudah ada, WordPress menambah sufiks `-1` — catat sufiks itu di draf.

**Alt text:** terisi untuk semua media baru. Alt = apa yang ditampilkan gambar, ditulis untuk pembaca yang tidak melihat gambar — bukan tumpukan kata kunci.

**Caption jujur:** caption menyebut apa yang ditampilkan dan (untuk foto/screenshot) sumber + tahunnya. Sumber HANYA lewat tautan Referensi — tidak disebut/dipromosikan di intro, isi, caption, atau Metodologi (aturan standar refresh §5). Yang ditulis di caption adalah nama sumbernya secara faktual ("Screenshot: Google Search Status Dashboard, 14 Nov 2026"), bukan promosi.

## 6. Verifikasi media (gate pra-terbit + audit)

Media diperiksa dua kali: sekali oleh pemasang di editor, sekali oleh induk di HTML live — checker draf BUKAN bukti live.

### 6.1 Checklist verifikasi (induk, via curl/REST, anonim)

- [ ] Semua URL gambar memakai URL PERSIS yang dirujuk halaman (termasuk sufiks ukuran `-WxH`) — bukan berkas dasarnya.
- [ ] Semua gambar isi + featured + og:image HTTP 200. Satu gambar 404 = gate GAGAL (preseden 27616).
- [ ] Jumlah media live = jumlah di draf (tidak ada yang hilang, tidak ada yang berlebih).
- [ ] Alt terisi semua media baru; caption jujur (sumber + tahun untuk foto/screenshot).
- [ ] Infografis: tanpa baris sumber di dalam gambar; teks terbaca di 360px (tidak meluber, tidak terpotong).
- [ ] Tabel: ada caption; di 360px tabel scroll di dalam figure-nya (bukan menggeser halaman).
- [ ] Featured: 1200×675, dominan kuning, watermark "GARUDA SEO".
- [ ] Tidak ada hotlink (semua berkas di Pustaka Media sendiri).
- [ ] Media lama yang dipertahankan masih hidup di URL lamanya (bukan hanya di editor).

### 6.2 Yang TIDAK dihitung sebagai bukti

- Klaim "sudah diunggah" tanpa URL live yang dicek.
- Cek berkas dasar tanpa sufiks ukuran (varian `-WxH` bisa 404 walau dasarnya hidup).
- Screenshot dari sumber sekunder yang disajikan seolah bukti.
- Gambar AI yang disajikan seolah foto nyata.

## 7. Penerapan pada update / upgrade / refresh (per jenis artikel)

| Jenis artikel | Paket media minimal di refresh |
|---|---|
| **Pilar panduan** (mis. Apa itu Backlink, Belajar SEO, Cara Kerja Algoritma) | Featured tetap + 2 infografis (1 komprehensif + 1 praktis/langkah) + 1 tabel baru + screenshot bukti untuk klaim data utama + media lama dipertahankan |
| **"Apa itu X" / definisi** (Pedia) | Featured tetap + 1 infografis komprehensif + 1 tabel (definisi vs istilah mirip / ciri-ciri) + foto nyata bila subjeknya nyata |
| **Review / daftar tools** | Featured tetap + screenshot harga + fitur resmi per tool (dari halaman resmi tool) + tabel perbandingan (harga/fitur, tanpa angka tes yang tidak diuji) + 1 infografis langkah |
| **Algoritma / update Google** | Featured tetap + infografis timeline (urutan update) + tabel status (nama, tanggal, dampak) + screenshot dashboard Google bila relevan |
| **Link building / backlink** | Featured tetap + tabel perbandingan cara + infografis risiko vs alternatif + screenshot bukti harga/survei bila ada |
| **Artikel data / statistik** | 1 featured + 4 infografis statis + 1 motion Penjelajah Data + 5 tabel + 5 FAQ + Metodologi + Referensi + screenshot bukti |
| **Artikel tanpa gambar isi (216 artikel)** | Tambah minimal 1 infografis + 1 tabel di refresh — jangan hanya mengganti tanggal |
| **Artikel baru** | Featured baru (sinematik kuning) + 2 infografis + 1 tabel + screenshot bukti klaim utama + FAQ 5 + Referensi |

**Paket media PR (user 18 Nov 2026 11:54):** setiap artikel serupa (rebuild P1, bisnis/e-commerce) mendapat paket media PR — foto nyata subjeknya + infografis dari data terverifikasi + screenshot bukti bila klaimnya butuh bukti. Bila tidak ada foto nyata subjeknya, slot dibiarkan kosong — tidak diganti AI/poster/infografis.

### 7.1 Skala paket menurut panjang artikel dan kompleksitas materi (20 Nov 2026)

Paket minimal §7 bukan angka mati — disesuaikan dengan panjang artikel dan kompleksitas materinya:

| Panjang artikel | Kompleksitas | Paket pendukung (selain featured) |
|---|---|---|
| <1.000 kata | Satu konsep, satu klaim utama | Minimal 1 media pendukung yang membuktikan klaim utamanya (infografis ATAU tabel ATAU screenshot bukti) |
| 1.000–2.500 kata | Beberapa bagian, beberapa klaim | Infografis peringkas + tabel perbandingan (bila membandingkan) + screenshot bukti untuk klaim data utama |
| >2.500 kata | Kompleks: beberapa studi, perbandingan multi-aspek, banyak langkah, beberapa konsep | Infografis peringkas + tabel + screenshot bukti + foto nyata bila subjeknya nyata; disebar satu media per bagian besar |

- **Penanda kompleksitas (selain panjang):** jumlah klaim data/studi yang dikutip, jumlah dimensi perbandingan, jumlah langkah/prosedur, jumlah konsep berbeda yang dijelaskan.
- **Aturan sebar:** media disebar merata di sepanjang artikel, tidak bergerombol di satu bagian (§2.1); tiap bagian besar yang memuat klaim data penting punya bukti visualnya sendiri.
- **Batas atas:** satu media, satu bukti (§1.3) — jangan tambah media yang menunjukkan hal yang sama hanya karena artikelnya panjang. Panjang menambah peran yang harus terisi, bukan duplikasi peran yang sudah terisi.

## 8. Yang masih butuh keputusan user

- **Palet infografis V.1: DICABUT 15 Nov 2026 (user: "ganti semua").** V.1 (teal + oranye, latar terang, diputuskan 14 Nov 2026 23:17) tidak berlaku lagi — diganti Penjelajah Data untuk semua infografis (lihat §2.4). Infografis V.1/navy yang sudah live diganti Penjelajah Data mengikuti rollout per artikel (statistik dulu, lalu artikel lain) — bukan sekaligus hari ini.
- **PRO2 sebagai standar infografis masa depan?** 34430 PRO2 (teks lebih besar, penuh warna, desain profesional, spasi lebih lega) adalah versi terbaik sejauh ini — belum diputuskan apakah PRO2 menjadi standar berikutnya.
- **27616 — 6 blok gambar rusak:** web arsip (Wayback Machine) SUDAH DICOBA 14 Nov 2026 23:04 — halaman artikelnya terarsip 15 kali (2021–2025), tetapi keenam berkas gambarnya TIDAK PERNAH terarsip (tidak ada capture varian thumbnail maupun full-size; playback langsung 404). Pilihan yang tersisa: screenshot dari HP user, ganti infografis, atau biarkan.
- **43507 "Link Internal vs Link External" (20 Nov 2026):** media pendukung kurang — punya featured + 4 gambar lama + 1 tabel, tetapi tanpa infografis dan tanpa screenshot bukti. Yang kurang: infografis "Internal vs Eksternal: Siapa Menang?" (900×1200) + screenshot laporan Internal Links Search Console. Infografis dibuat sesudah standar ini diperbarui; screenshot GSC hanya bisa diambil dari HP user (browser cloud tidak bisa menyimpan screenshot runtime sebagai berkas).
- **Tanpa space (gap kartu blog):** tawaran pelebaran gap via CSS tema masih menunggu jawaban user — bukan media, dicatat di sini karena menyangkut tampilan visual.

## 9. Hubungan dengan standar lain

| Standar lain | Hubungan |
|---|---|
| Standar Refresh (`standar-refresh-seo-link-building.md` §4) | **Digantikan §4-nya oleh dokumen ini** untuk semua hal media. Isi §4 yang lain (prinsip refresh, cek premis, struktur, tautan, AI Overview, paragraf, pemasangan) tetap berlaku. |
| Standar Artikel SEO & Link Building (`standar-artikel-seo-link-building.md` §7.2) | **Digantikan §7.2-nya oleh dokumen ini.** Aturan tautan (§7.1) dan semua bab lain tetap berlaku. |
| Standar Artikel Data/Statistik | **Dipakai bersama.** Paket media artikel data (§7) mengikuti aturan data; dokumen ini mengatur jenis dan spesifikasinya. |
| Aturan Global Media (user 12 Nov 2026 18:50) | **Dipakai penuh.** Jangan hapus media di artikel; bila ragu, konfirmasi dulu. |
| Aturan Foto vs AI (user 12 Nov 2026 17:06) | **Dipakai penuh.** Foto asli di dalam artikel; AI sinematik hanya untuk featured. |
| Standar Tulisan Manusiawi Bunda Usaha / Citizen | **Berlaku bersama.** Aturan format WebP (§1.5) berlaku untuk semua situs; gaya visual tetap diatur standar masing-masing (Bunda Usaha: Vibrant Cinematic Editorial, bukan pastel; Citizen: foto nyata rumah adat, foto original Instagram untuk 3 pilar Budaya). |
| Konsep Infografis Semua Situs (`~/workspace/standar-infografis-semua-situs.md`) | **Dipakai bersama.** Mengatur sistem infografis baru (Template "Lembar" terang + Template "Data Brief" gelap) untuk infografis PENJELAS; infografis DATA tetap motion Penjelajah Data (§2.4 dokumen ini). |

## 10. Riwayat perubahan standar

- 12 Nov 2026: aturan global media (jangan hapus); screenshot gagal diganti foto nyata; featured sinematik kuning, foto nyata di dalam artikel.
- 13 Nov 2026: aturan ganti gambar tidak relevan (+ kriteria, urutan pengganti, persetujuan per batch); konsep infografis V.1 masuk standar; teks infografis minimal ~20px; layout timeline untuk sejarah; audit 518 artikel (216 tanpa gambar isi, 138 URL rusak).
- 14 Nov 2026 21:40: aturan tambah media (setiap klaim data penting tanpa bukti visual ditambahi media).
- 14 Nov 2026 22:59: pilot "Apa itu Backlink" disetujui user ("Sudah oke..") — standar artikel uji coba dikunci (FINAL).
- 14 Nov 2026 23:01: user memerintahkan pembuatan standar ini ("pelajari dan buat standar media pendukungnya") — dokumen ini dibuat, menggantikan §4 standar refresh dan §7.2 standar artikel sebagai acuan tunggal media.
- 14 Nov 2026 23:04: web arsip dicoba untuk 6 gambar rusak 27616 — tidak ada capture (halaman terarsip, berkas gambar tidak).
- 15 Nov 2026: aturan baku "Penjelajah Data" untuk SEMUA infografis (motion HTML, bukan gambar statis — §2.4); V.1 dicabut; motion 7-slide artikel statistik DIGANTI Penjelajah Data (keputusan user, pilot satu artikel dulu: Internet 2026 pos 47829); inventaris 34 artikel statistik + rencana rollout 4 gelombang.
- 16 Nov 2026: standar DIPERLUAS ke SEMUA situs (user: "Buat standar gambar yang di update untuk semua situs di kompres dalam bentuk Webp") — judul dan ruang lingkup diubah; aturan baru §1.5: semua gambar baru dikompres WebP (lossy ~80, <100KB; logo/ikon/transparan wajib lossless); JPG dilarang untuk logo transparan (preseden footer Bengkulu: JPG berlatar hitam → WebP lossless transparan 9 KB); pengecualian tunggal: gambar postingan GBP wajib JPG (komposer GBP menolak WebP); gambar lama dikonversi saat refresh, bukan massal; tabel §5 dan §9 disesuaikan.
- 16 Nov 2026: konsep infografis "Data Brief" dibuat sebagai dokumen terpisah (`~/workspace/standar-infografis-semua-situs.md`) dari tiga infografis artikel storyboard Sora; pembagian dengan Penjelajah Data: data → motion, penjelas → konsep baru (lihat §9).
- 20 Nov 2026: standar DIREVISI — ralat infografis statis berdampingan motion (16 Nov 18:26) masuk §2.4; Gemini jadi alat utama infografis (§2.3); paket media PR (§7) + relevansi featured (§2) masuk standar; bentuk akhir kotak semat + baris kredit baku (§2.4); kasus 43507 dicatat di §8; ditambah aturan hitung media lama per peran (§3.4) + skala paket menurut panjang/kompleksitas (§7.1).
