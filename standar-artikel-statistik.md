# Standar Artikel Statistik — Blog Garuda

**Status:** BERLAKU — disetujui pemilik 3 Desember 2026 ~01:34 ("Ya..."). Disusun 3 Desember 2026 (Divisi R&D). **v1.2, 5 Desember 2026: motion semat di blok Custom HTML sah + §7.5 fallback FAQPage JSON-LD (pelajaran pilot U10, disetujui pemilik 5 Des ~04:47).**
**Menggabungkan (satu tempat, tanpa mengubah isinya):** `garuda-blog/aturan-artikel-statistik.md` (10 Nov 2026, perintah pemilik) · `garuda-blog/standar-media-artikel-statistik.md` (11 Nov 2026, disetujui pemilik 11 Nov ~03:54) · `standar-konten-data-driven.md` v1.1 (28 Nov 2026, bagian statistik) · `format-penulisan-v2.1.md` (D18, D19, aturan paragraf, larangan dapur redaksi) · keputusan pemilik 15 Nov–2 Des 2026.
**Hubungan dengan dokumen lain:** standar ini adalah acuan KHUSUS artikel statistik. Bila ada aturan di dokumen lama yang bertentangan dengan standar ini untuk artikel statistik, standar inilah yang berlaku. Standar data-driven tetap berlaku untuk klaster berita dan alur produksi data umum; format v2.1 tetap menjadi acuan format penulisan. Dokumen lama tidak dihapus — mereka tetap menjadi riwayat.
**Dokumen Sora TIDAK menjadi sumber:** draf standar statistik Sora (`tmp-verif/standar-artikel-statistik.md.bak-2026-11-18`) adalah dokumen klien (Yudha yang memutuskan) dan memuat aturan yang bertentangan dengan Garuda (mis. koreksi dicatat terbuka di badan artikel, motion 7-slide) — tidak satu pun isinya dipakai di sini.

---

## 0. Kenapa standar ini ada

Aturan artikel statistik tersebar di empat dokumen ditambah belasan keputusan pemilik — dan struktur lama masih menyebut motion 7-slide, padahal pemilik 15 Nov 2026 menggantinya dengan Penjelajah Data. Satu hal yang perlu ditegaskan: aturan umum Ringkasan-di-akhir (2 Des 2026) TIDAK berlaku untuk artikel statistik — statistik adalah pengecualian (perintah pemilik 3 Des 2026 ~01:20): pembuka bombastis, lalu Ringkasan berupa angka/poin DI AWAL dalam KARTU (format §4.1, perintah pemilik 4 Des 2026), baru isi. Ditegaskan pemilik 4 Des 2026 ~05:32 (atas tangkapan Pogo Sticking): HANYA artikel statistik yang Ringkasannya di awal; artikel lain Ringkasannya di akhir (tepat sebelum Referensi). Pengecualian kedua (pemilik 4 Des 2026 ~05:42, "PBN tetap di awal"): artikel PBN tetap di awal — tidak dipindah. Pembaca statistik datang untuk angka — angka disajikan di depan, bukan ditunggu sampai akhir. Standar ini menyatukan semuanya di satu tempat, dengan versi yang berlaku hari ini, supaya drafter, R&D, dan QC memeriksa dari sumber yang sama.

Barnya satu kalimat, dari standar data-driven §0:

> **Artikel statistik Garuda harus berisi sesuatu yang hanya ada di artikel itu — dan setiap angka di dalamnya harus bisa dilacak pembaca ke sumber primernya dalam satu menit.**

---

## 1. Definisi: apa itu artikel statistik

Artikel statistik adalah artikel yang isi utamanya adalah DATA ANGKA yang terikat pada satu periode atau tahun tertentu — tabel angka, peringkat, persentase, jumlah pengguna, ukuran pasar — di mana angka-angka itu sendiri adalah nilai artikelnya, dan pembaca merujuk artikel itu sebagai sumber untuk periode tersebut.

### Ciri-ciri (bila 2 atau lebih terpenuhi, artikel itu artikel statistik)

1. Judul atau isi memuat angka tahun / periode data (2024, 2025, "Digital 2026", "Januari 2025", dst.), atau angka-angka menjadi tulang punggung isi.
2. Sumber datanya adalah laporan berkala yang terbit per tahun / per periode (DataReportal Digital, BPS, Bappenas, APJII, Gartner, Statista, dan sejenisnya).
3. Artikelnya dirujuk sebagai sumber untuk tahun itu — banyak situs mengutipnya, dipakai sebagai rujukan skripsi atau tulisan lain.
4. Isinya usang secara alami ketika edisi data berikutnya terbit — tetapi edisi lama tetap punya nilai sebagai referensi tahun itu.

### Yang BUKAN artikel statistik

Tutorial dan cara, konsep dan kerangka, panduan dan opini — meski memuat angka, angkanya bukan tulang punggung isi dan tidak terikat edisi tahunan. Artikel-artikel itu mengikuti format penulisan biasa (format v2.1), bukan standar ini.

---

## 2. Edisi tahunan beku

1. **Edisi lama DIBEKUKAN.** Isi, angka, dan tanggal terbit tetap apa adanya. Tidak ditulis ulang, tidak disegarkan tanggalnya, tidak diperbarui angkanya. Tidak ada penyesuaian apa pun — termasuk bila di dalamnya ada klaim yang belakangan diketahui keliru: edisi itu dokumen historis tahunnya, bukan fakta yang dibenarkan ulang (preseden: klaim "27 juta menjadi 202,6 juta pengguna" di edisi 2024 "Dampak Media Sosial pada Bisnis" — bila edisi lama dikembalikan verbatim, klaim itu ikut kembali apa adanya).
2. **Edisi tahun baru = ARTIKEL BARU terpisah.** Judul dan slug baru dengan tahunnya, tanggal terbit baru, dan tautan ke edisi lama sebagai "Baca juga" / referensi.
3. **Sebelum menulis ulang artikel apa pun, periksa dulu:** apakah artikel itu artikel statistik (cek judul, kategori, tabel angka, sumber laporan tahunan)? Bila ya — JANGAN tulis ulang. Buat edisi baru.
4. **Bila artikel statistik terlanjur ditulis ulang**, kembalikan edisi lama dari Revisi WordPress (catatan revisi tersimpan di editor pos — BUKAN dari web arsip), lalu pindahkan konten baru ke artikel baru yang terpisah.
5. **Setiap artikel statistik baru yang terbit WAJIB ditambahkan ke daftar klasifikasi** (`garuda-blog/klasifikasi-artikel-statistik.md`) dengan tahun edisinya.

---

## 3. Data — sumber + verifikasi

### 3.1 Sumber

- **Sumber primer diutamakan:** BPS, Bappenas, APJII, DataReportal, laporan resmi perusahaan, dataset asli (CrUX, HTTP Archive), publikasi resmi (Google Search Central, Think with Google).
- **Lapis kredibilitas:** sumber primer > lembaga riset (APJII, Pew, Ipsos/Google) > media yang mengutip dengan tautan ke primer > agregator tanpa tautan (tidak dipakai sebagai sumber angka).
- **D18 — data milik sendiri didahulukan (perintah pemilik 28 Nov 2026 ~20:03):** selama kita punya halaman Statistik yang relevan, angka dan fakta artikel diambil dari halaman Statistik kita — BUKAN dari sumber luar — dan tautan mengarah ke halaman Statistik kita. Berlaku semua rezim. Bila TIDAK ada halaman Statistik yang relevan, sumber luar terverifikasi tetap dipakai seperti biasa.
- **DataReportal adalah satu sumber di antara yang lain, bukan sumber utama yang ditonjolkan** (2 Des 2026). Jangan membangun artikel di sekitar satu sumber saja.
- **Riset Google yang sudah terbit** (Think with Google, Year in Search, Google+Ipsos) dikutip dengan jujur: sebut sponsor + pelaksana ("survei yang dipesan Google dan dilaksanakan Ipsos"), sampel + tahun + cakupan negara, dan batasnya. Bila angkanya menguntungkan produk Google sendiri, cari satu pembanding independen sebelum menjadikannya klaim utama — atau turunkan jadi klaim sekunder ("menurut Google…").
- **Data-riset adalah berkas wajib per artikel.** Isinya: setiap angka kunci + sumber primernya + tahun + cara verifikasi + angka yang dibuang beserta alasannya. Angka yang tidak ada di data-riset tidak ada di draf.
- **PDF/teks sumber primer disimpan di disk** (atau teksnya diekstrak ke berkas) sebelum draf ditulis. Angka yang hanya bisa dicek via sekunder harus diungkap sebagai batas — dan bila PDF-nya tidak ada di disk, itu ditulis apa adanya, bukan ditutup-tutupi.

### 3.2 Aturan label — nama + tahun di kalimat yang sama atau sebelumnya

- Setiap kalimat berangka wajib memuat **nama sumber + tahun di kalimat yang sama, atau di kalimat sebelumnya**. Sumber yang baru muncul di kalimat BERIKUT adalah temuan (preseden: CrUX finding 1, U6 finding 2).
- Sumber disebut sebagai label faktual ("menurut APJII 2026"), bukan sebagai promosi ("lembaga paling terpercaya"). Jangan jadikan nama sumber sebagai jualan artikel.
- Setiap angka turunan (rasio, selisih, pertumbuhan, pangsa) **dihitung ulang dari angka primer** dan aritmetikanya dicatat di data-riset. Selisih antar-penerbit atas angka yang sama dilaporkan, bukan disembunyikan — selisihnya sendiri bisa jadi temuan.
- **Tiga teknik analisis ulang** (metode utama, bukan jalan pintas): (a) gabung edisi tahunan jadi deret tren — metode tiap edisi harus sama, bila berubah tulis di Metodologi; (b) bandingkan dua penerbit atas angka yang sama — sebut kedua metodologi; (c) analisis ulang dengan sudut baru dari tabel yang sama — sudutnya harus baru dan bisa dibuktikan dari tabel itu.
- **Angka kunci tidak boleh hanya dari sumber sekunder** tanpa pengungkapan. Bila satu-satunya sumber adalah media yang mengutip primer (dan primernya tidak bisa diakses), pengungkapannya ditulis di Metodologi + kalimatnya memakai atribusi berlapis ("Jakarta365 yang mengutip LPI 2025") — dan bila atribusi itu salah alamat, itu temuan (preseden: U6 T1/T2 — angka ASPI yang diklaim LPI).
- **Angka yang dibuang dicatat.** Setiap angka yang dipertimbangkan lalu dibuang (kedaluwarsa, tidak ditemukan verbatim di primer, hanya sekunder) masuk tabel "angka dibuang" di data-riset beserta alasannya. Angka kedaluwarsa (mis. studi 2019/2021 untuk klaim 2026) tidak dikutip — tidak peduli seberapa terkenal studinya.

### 3.3 Larangan data (tanpa pengecualian)

- Kita menjalankan survei/polling/kuesioner sendiri, dengan alat apa pun (perintah pemilik 28 Nov 2026).
- Kita bertanya ke komunitas/audiens untuk mengumpulkan data.
- Mengarang angka, nama, kutipan, peringkat, foto, harga, atau tautan.
- Menyalin kalimat dari sumber atau dari draf lain (verbatim).
- Menulis nasihat generik tanpa data sebagai artikel statistik (pelajaran nilai 10/100, §0).

**Yang BOLEH dan justru diminta:** mengutip, membandingkan, dan menganalisis ulang riset yang SUDAH DITERBITKAN pihak lain — termasuk riset berbasis survei mereka (Google+Ipsos, APJII, Pew) — sebagai sumber sekunder, dengan sponsor + sampel + tahun + batasnya disebut. Yang dilarang adalah kita yang menjalankan surveinya, bukan memakai data publik yang sudah terbit.

---

## 4. Struktur wajib

| # | Butir | Ambang |
|---|---|---|
| 1 | Pembuka bombastis — 1–2 paragraf yang memicu audiens ingin tahu lebih banyak tentang angka dan fakta di dalam artikel (BUKAN definisi "X adalah…"); bombastis hanya pada framing/interpretasi, ANGKA TIDAK PERNAH diubah/dibesarkan (aturan 11 Nov 2026) | ada |
| 2 | Tabel data inti | tepat 5 tabel |
| 3 | FAQ | tepat 5 pertanyaan + jawaban |
| 4 | Metodologi (§5) | ada |
| 5 | "Apa yang Data Ini Tidak Katakan" — batas data diungkap jujur | ada |
| 6 | Referensi (§5) | 0 orphan, semua tautan hidup |
| 7 | Ringkasan — DI AWAL artikel, sesudah pembuka bombastis, dalam KARTU berisi tepat 5 butir (§4.1) — pengecualian dari aturan umum Ringkasan-di-akhir (perintah pemilik 3 Des 2026 ~01:20); format kartu perintah pemilik 4 Des 2026 | ada |
| 8 | Aturan paragraf: maks 2 kalimat per paragraf, target 20–25 kata | 0 pelanggaran |
| 9 | Pendirian tegas soal arti angka-angkanya (suara Garuda: tegas, lugas, langsung — D19) | minimal 1 |
| 10 | Media: paket §7 lengkap sebagai berkas nyata, bukan rencana | lengkap |

### 4.1 Ringkasan — format kartu "In Short" (perintah pemilik 4 Des 2026)

Modelnya adalah "In Short" di artikel List of Domains "Domain Expiration Timeline: 3 Key Stages to Know" (post 447, tayang 4 Des 2026) — H2 + daftar 5 butir yang tampil di dalam kartu berbingkai.

1. **Judul seksi: H2 "Ringkasan".** (Di situs Inggris padanannya "In Short" — di Garuda tetap "Ringkasan".)
2. **Posisi:** tepat sesudah pembuka bombastis, sebelum H2 data pertama.
3. **Isi: tepat 5 butir** (`<ul>`, satu `<li>` per butir).
4. **Tiap butir = SATU kalimat, SATU angka kunci.** Kalimatnya memuat angka kunci artikel itu — bukan rangkuman umum tanpa angka.
5. **Sumber + tahun dalam kurung di AKHIR tiap butir:** "(BPS, 2025)", "(APJII, 2026)", "(ICANN, 2026)". Sumbernya adalah sumber yang sama dengan yang dipakai badan/tabel untuk angka itu (§3.2).
6. **Tampilan: DI DALAM KARTU.** Ringkasan tampil sebagai kotak berbingkai (kartu) — seperti "In Short" di List of Domains.
7. **Penulis TIDAK menulis markup kartu.** Isi draf hanya H2 "Ringkasan" + `<ul>` 5 butir — tema yang membungkusnya jadi kartu saat render (pola Garuda Lite: `main.js` membungkus H2 + daftarnya dalam `<div class="in-short">`, CSS `.in-short` memberi bingkai + sudut membulat + latar). **Implementasi kartu di tema blog Garuda masih harus dipasang** (room Garuda Website) — Ringkasan baru tidak bisa diverifikasi tampil sebagai kartu sebelum mekanisme itu live.
8. **Butir Ringkasan dihitung sebagai prosa** dalam hitungan awalan (metode gabungan §8) — awalan tiap butir maksimal 2× seperti prosa lain.

**Urutan artikel:** Pembuka bombastis → Ringkasan (angka/poin) → isi (H2 data, tabel, motion) → FAQ → Metodologi → "Apa yang Data Ini Tidak Katakan" → Referensi. FAQ di akhir sebelum Referensi; Ringkasan TIDAK di akhir — ia di awal (pengecualian statistik).

**Kategori artikel statistik: Data** (aset linkable). Artikel statistik juga adalah artikel linkable — dirancang layak dikutip: Metodologi jelas dan bisa dirujuk, tabel data bersumber + bertahun, angka bisa dikutip per kalimat, URL stabil.

---

## 5. Metodologi + Referensi

### 5.1 Metodologi (wajib ada)

- Sumber data, cara verifikasi, sampel + tahun, dan semua batas yang berlaku: data via sekunder, portal sumber kosong, margin error tak terverifikasi, artefak kategori, dan apa yang NIHIL dicari (mis. "riset Google NIHIL" — **bila dicari dan tidak ada, tulis NIHIL, jangan diam**).
- Metodologi hanya memuat sumber-sumbernya. Hitungan internal produksi (mis. berapa artikel berita Garuda yang dirujuk) dicatat di CATATAN internal draf, BUKAN ditulis sebagai kalimat di Metodologi (aturan baku dapur redaksi 2 Des 2026).
- Pernyataan metodologi yang umum tentang cara angka disumberkan ("Setiap angka dalam artikel ini ditulis hanya bila sumber primernya menyebutkannya...") BUKAN dapur redaksi — yang dilarang adalah rujukan ke sejarah/proses editorial situs sendiri.

### 5.2 Referensi

- **0 orphan, 0 reverse orphan.** Setiap entri Referensi dipakai secara substansi di badan — termasuk pemakaian negatif yang sah (menolak klaim dengan alasan definisi). Entri yang tidak dipakai di badan dihapus, bukan dibiarkan.
- **Referensi statistik wajib mengutip klaster berita Garuda sendiri di urutan paling atas** — sesudah berita terbit. Statistik tanpa entri berita Garuda = temuan wajib QC (Finding-2 yang berulang: CrUX/U1/U2/U5/U6; U10: gate draf 28 Nov TIDAK LOLOS 1 karena 0 entri berita Garuda).
- **Referensi hanya berisi tautan verifikasi.** Merek luar/kompetitor di Referensi ditulis sebagai teks biasa tanpa tautan (keputusan pemilik 23 Nov 2026). Tautan internal ke artikel statistik induk di badan artikel berita BOLEH tanpa entri Referensi bernomor (Referensi = sumber verifikasi eksternal).
- **Judul sumber menjadi teks tautan (anchor text); URL mentah yang panjang TIDAK ditampilkan sebagai teks** (16 Nov 2026, berlaku semua artikel) — URL 141 karakter meluber keluar layar HP 360px. Draf ditulis langsung dengan format ini, bukan diperbaiki saat pemasangan.
- **Tautan 100% hidup.** Setiap URL dicek satu per satu (curl 200, atau text fetch bila curl terblokir dengan bukti halaman terbaca). Tautan 301 ke halaman live yang sama bukan temuan — tapi wajib diungkap.
- **Rujukan ke artikel yang belum terbit DILARANG** di artikel yang sudah terbit — tautan maupun penyebutan teks polos (aturan baku 2 Des 2026). Bila targetnya kelak terbit, rujukan ditambahkan kembali SEBAGAI TAUTAN.

---

## 6. Rantai statistik → berita

- **Berita dibedakan dari artikel blog oleh kategori News + schema NewsArticle saja**, ditulis dalam format berita. Minimal 3 berita per hari, masing-masing dengan foto nyata dan media pendukung, dan gate draf sebelum terbit.
- **Statistik dulu, berita kemudian:** setiap Referensi di artikel statistik perlahan diubah menjadi berita Garuda Citizen — sehingga statistik akhirnya mengutip berita kita sendiri, dengan data asli tetap dari BPS/Bappenas yang disebut di berita. Berita ditulis dari sudut-sudut di Catatan Internal draf statistik (5 sudut per artikel).
- **Berita yang ditulis dari statistik wajib memuat angka yang IDENTIK dengan draf statistik** (0 selisih — diverifikasi R&D sebelum gate). Berita yang angkanya berbeda dari statistik adalah temuan.
- **Urutan yang mengikat:** gate draf statistik → tulis berita → gate draf berita → terbit live → tambah entri Referensi berita + 1 butir Metodologi ke statistik → light re-gate.
- **Pelajaran U10 (2 Des 2026):** light re-gate harus diminta — draf "Perilaku Belanja Online Gen Z" mengendap di disk sejak 29 Nov karena langkah itu tidak pernah dilakukan, padahal perbaikannya sudah ada. Sesudah light re-gate diminta, artikel lolos live gate 0 temuan (GSC #281) dan rantai ke tiga beritanya lengkap.
- Preseden rantai yang terbukti: eksperimen Pengangguran — dua berita lolos gate; angka pendidikan dikoreksi dari tabel BPS khusus perempuan ke tabel total.

---

## 7. Media — paket baku (disetujui pemilik 11 Nov 2026)

| # | Media | Jumlah | Spesifikasi |
|---|---|---|---|
| 1 | Gambar unggulan (featured) | 1 | Sinematik editorial, 16:9, 1200×675, WebP <100 KB, watermark GARUDA SEO; kuning khas Garuda #FFD400 sebanyak 70% (BUKAN emas); ultra-realistis, relevan dengan topik |
| 2 | Infografis statis | 4 | Portrait 3:4, 900×1200, WebP <100 KB, kelas infografis-portrait (50% desktop / penuh di HP), tersebar merata — 1 per blok data utama |
| 3 | Motion Penjelajah Data | 1 | HTML semat (3 angka kunci + tombol geser tahun + batang perbandingan), teks HTML asli yang me-reflow di HP; motion 7-slide lama DIGANTI (15 Nov 2026) |
| 4 | Tabel data inti | 5 | Tabel core WordPress, 14px, warna default template, 1 baris per sel, scroll horizontal di HP |
| 5 | FAQ | 5 | Blok Rank Math FAQ + skema FAQPage |
| | **Total visual** | **6** | 1 featured + 4 infografis + 1 motion (+ Metodologi + Referensi + screenshot bukti) |

### 7.1 Rumus jumlah infografis

Jumlah infografis mengikuti jumlah BLOK DATA UTAMA artikel (bagian H2 yang membawa angka kunci), bukan jumlah kata: 4 blok data → 4 infografis (standar); blok data tambahan → +1 infografis per blok (maksimal 6); artikel yang hanya 3 blok data → 3 infografis (minimum). Satu infografik = satu blok data. Tidak ada dua infografis untuk satu blok, tidak ada blok data tanpa infografis.

### 7.2 Penempatan

- Featured: di atas, setelah judul.
- Infografis: tersebar merata di sepanjang artikel (satu per blok data), JANGAN dikelompokkan di satu tempat.
- Motion: setelah daftar 10 statistik / sebelum H2 data pertama (posisi yang dipakai Statistik 2025 dan TikTok 2025).
- Tabel: di dalam blok datanya masing-masing.
- FAQ: di akhir, sebelum Referensi.

### 7.3 Motion Penjelajah Data — aturan baku (15 Nov 2026)

1. **Format:** satu kotak motion berisi 3 angka kunci (penghitung animasi), tombol geser tahun bila ada data 2 tahun sebanding, batang perbandingan, branding "GARUDA SEO" + catatan tambahan bila ada + baris kredit WAJIB yang menaut ke artikel itu sendiri (format: <a>Judul Artikel</a> by Garuda Website). TANPA baris sumber eksternal — sumber sudah ada di Referensi di bawah artikel. Baris kredit itu PENTING: itulah tautan yang otomatis didapat saat orang melakukan embed.
2. **Teks adalah teks HTML asli** yang me-reflow di HP — bukan teks di dalam gambar. **Warna teks WAJIB eksplisit** (color di CSS tiap elemen teks) — warna tema menimpa warna putih warisan; judul motion sempat tampil gelap di atas latar gelap di halaman live. Periksa judul di halaman live, bukan hanya di pratinjau editor.
3. **Responsif:** container width:100% (maks 720px), kartu penghitung flex-wrap:wrap (flex:1 1 150px, min-width:0), menumpuk ke bawah di ≤560px. Diuji di HP 360px: tidak ada geser kiri-kanan, tidak ada kartu terpotong.
4. **Satu file mandiri tanpa dependensi eksternal** (tanpa CDN, tanpa font eksternal, tanpa pustaka luar) + versi semat untuk blok Custom HTML WordPress; menghormati `prefers-reduced-motion`. **Dua bentuk sah di blok wp:html: (a) iframe ke file HTML mandiri, atau (b) semat (embed) langsung di blok Custom HTML.** **JANGAN PERNAH ditempel inline ke dalam blok paragraf** — tag `<style>` akan terlucuti saat simpan dan seluruh CSS tampil sebagai teks biasa (insiden post 571). "Inline" yang dilarang adalah tempel mentah di badan paragraf, BUKAN blok Custom HTML. Jangan pernah ada `<p>` di dalam motion — tema memaksa teks paragraf hitam di atas latar navy.
5. **Kotak semat di bawah motion:** textarea readonly berisi kode lengkap motion + tombol "Salin Kode Embed" + skrip salin clipboard. TANPA judul H3 dan TANPA paragraf keterangan (perintah pemilik 11 Nov 2026).
6. **Pengecualian gambar statis:** gambar statis hanya bila visualnya tidak bisa dibangun dalam HTML (peta, tangkapan layar antarmuka asli, foto). Bila dipakai, teks di dalamnya harus tetap terbaca di HP 360px (orientasi portrait atau dipecah beberapa gambar).
7. **Berkas motion lama tetap di Pustaka Media** (aturan global media: jangan hapus) — diganti, bukan dihapus.

### 7.4 Bukti visual — foto nyata dan tangkapan layar

- **Foto nyata bila ada.** Setiap artikel membawa foto nyata subjeknya, infografik dari data terverifikasi, dan tangkapan layar sebagai bukti di mana klaim membutuhkan bukti. Bila tidak ada foto nyata, slotnya dibiarkan kosong — jangan diganti AI atau poster.
- **Tangkapan layar adalah bukti untuk setiap klaim penting** yang bersumber dari halaman publik. Tangkapan yang kedaluwarsa diberi label arsip dan angkanya TIDAK dikutip.
- **Video adalah sumber primer penuh** — disematkan bila relevan, dengan ringkasan singkat yang ditulis dari benar-benar menontonnya.
- **Media adalah deliverable nyata, bukan rencana.** Draf artikel statistik tidak dinyatakan selesai sebelum file medianya ada — featured, infografis, motion + poster cadangan, semuanya berupa file di folder media artikel. "Rencana media" di dalam draf BUKAN deliverable. Gate memeriksa file medianya satu per satu.
- **Media diproduksi PARALEL per situs + BATCH per situs + PAKAI YANG SUDAH ADA** (foto arsip yang diizinkan, sumber yang sudah diunduh, bukti tangkapan yang sudah jadi — jangan dibuat ulang). Pemeriksaan data tetap WAJIB — tidak dipangkas.
- **Artikel lama adalah edisi tahunan yang BEKU sebagai referensi.** Penambahan media ke edisi beku hanya dilakukan bila pemilik memerintahkan — bukan otomatis.

### 7.5 Skema FAQPage — fallback JSON-LD

- Blok Rank Math FAQ SAJA tidak cukup: Rank Math gratis merender daftar T&J di front tetapi **tidak mengeluarkan node FAQPage** di JSON-LD. Verifikasi front WAJIB menghitung node FAQPage (bukan hanya melihat daftar T&J tampil).
- **Fallback (pola QC-adjudicated 27925/28275/U10):** tempel skrip JSON-LD FAQPage (5 T&J verbatim dari badan) di ujung isi, sesudah `</ol>` Referensi. Skrip WAJIB JSON VALID (JSON.parse atas blok served) + byte-identik dengan berkas di disk.
- **CATATAN PERAWATAN (mengikat):** skrip ini hidup **DI LUAR §4** — perakitan ulang whole-field dari §4 di masa depan **WAJIB menempel ulang skrip ini**. Catat di §4.1 paket + TERBIT.md artikel. Berkas skrip disimpan di folder kerja artikel (`~/workspace/tmp-verif/pilot-u10/faqpage-script-u10.html` untuk U10).

---

## 8. Penulisan — suara dan aturan teks

- **Sapa pembaca sebagai "Anda".** Jawab langsung, jangan berputar. Jujur soal batas data.
- **Aturan paragraf (kanonik):** maksimal 2 kalimat per paragraf, target 20–25 kata. Satu kalimat tidak pernah dipecah ke dua blok paragraf. Tidak ada `<br>` di antara kalimat dalam satu paragraf. Kalimat terpanjang 25 kata. Dicek dengan `cek-aturan-paragraf.py` pada SETIAP draf sebelum gate.
- **Aturan awalan kalimat:** maksimal 2× untuk prosa, 3× untuk daftar (metode gabungan: prosa mencakup kalimat Ringkasan, jawaban FAQ, DAN butir Metodologi). Stem = token pertama PENUH dengan tanda baca menempel, kecuali tanda akhir kalimat (. ? ! ") yang dikupas.
- **Judul ≤60 karakter**, bombastis-formal, memuat focus keyword verbatim. **Meta description 140–160 karakter, 1–2 kalimat, memuat keyword verbatim. Excerpt = meta description persis** di setiap instalasi.
- **Slug mengikuti judul** dan memuat keyword. **H2 sebagai pertanyaan pengguna bila natural** — bila bagiannya memang menjawab pertanyaan itu. H2 data tetap pernyataan; jangan dipaksakan.
- **Pembuka bombastis (aturan khusus statistik, perintah pemilik 3 Des 2026 ~01:20):** artikel statistik dibuka dengan 1–2 paragraf yang sedikit bombastis — memicu audiens ingin tahu lebih banyak tentang angka dan fakta di dalamnya. Bombastis hanya pada framing/interpretasi (aturan 11 Nov 2026); angka TIDAK PERNAH diubah/dibesarkan. Pembuka bombastis bervariasi per artikel — bukan satu templat yang diulang.
- **Tanpa pembuka definisional** ("X adalah…"), tanpa pola pembuka yang berulang, tanpa penutup templat, tanpa klise, tanpa label sikap yang diumumkan.
- **Kalimat yang mengungkapkan bantuan AI DILARANG di artikel** — di Metodologi maupun di bagian lain.
- **Nama tempat dipasangkan dengan wilayahnya.** Angka selalu dengan sumber + tahun (§3.2).
- **Tautan internal wajib** di setiap artikel: sebagai anchor kontekstual di tempat pembaca wajar ingin tahu lebih lanjut. **Pada angka: angka menaut ke artikel lain yang memuat data itu, bila ada** — sebagai internal link building (perintah pemilik 3 Des 2026 ~01:33; standar tautan internal butir 2). Bila datanya tidak ada di artikel lain, angka tidak dipaksa menaut ke artikel lain. **Pada teks: teks menaut ke halaman topik, panduan, atau layanan** — jangkarnya frasa deskriptif. Frasa pemicu Internal Link Juicer TIDAK PERNAH dipaksakan.
- **Isi dapur redaksi DILARANG di badan artikel** (aturan baku 2 Des 2026): sejarah/proses editorial situs sendiri, artikel lama yang keliru, framing refresh/perbaikan, berkas/proses internal, segala bentuk "Catatan:"/"Catatan jujur:" untuk pembaca. Pelanggaran = temuan dan GAGAL di gate. Prinsip pemilik: bila ada masalah atau kekurangan data, cari solusinya — pembaca tidak perlu tahu tentang proses itu.
- **Penilaian akhir adalah penilaian pemilik di HP-nya.** Artikel selesai hanya bila lolos hitungan DAN lolos penilaian manusia.

---

## 9. Verifikasi & gate — tiga lapis, tanpa jalan pintas

### 9.1 Alat kanonik (satu-satunya yang sah)

- **Checker kanonik** `~/workspace/rnd/checker-kanonik/checker-kanonik.py` — pra-gate WAJIB setiap draf. **Wajib LOLOS 0** sebelum minta gate.
- **Penghitung awalan kanonik** — awalan dihitung dari teks baru saja, metode gabungan (§8). **Wajib 0 di atas batas.**
- **`cek-aturan-paragraf.py`** — wajib dijalankan pada SETIAP draf sebelum gate.
- **Sapuan kemiripan difflib TANPA pre-filter shingle 8-kata** — set sapuan dibangun dengan `penyusun-set-sapuan.py` (mengecualikan salinan identik-md5 dan semua backup `*.bak*`); **manifest wajib ada di setiap permintaan gate**. Sapuan tanpa bukti cakupan TIDAK SAH untuk meminta gate.
- **Package verifier** `~/workspace/rnd/package-verifier/verifikasi-paket.py` — gerbang pra-instal setiap paket (pakai `--media-dir` supaya md5 media ikut diperiksa).
- **Media brief generator** saat draf masuk gate; **TERBIT.md** ditulis sesudah instalasi selesai, di setiap paket instal.

### 9.2 Rantai verifikasi R&D (mengikat)

1. Tim SEO mengirim draf → 2. Induk R&D memverifikasi md5 dari disk, membaca draf SELURUHNYA → 3. Koordinator verifikasi memeriksa independen (checker, awalan, sapuan, orphan, tautan, angka vs data-riset + sumber primer) → 4. Induk memverifikasi ulang klaim kunci koordinator dari disk → 5. Induk menyampaikan temuan ke room Tim SEO → 6. Tim SEO meminta gate draf QC.
- **Koordinator TIDAK menyampaikan verdict ke room Tim SEO sendiri** — ia melapor HANYA ke induk.
- **Pemeriksaan orphan Referensi (level substansi, termasuk reverse orphan) WAJIB di setiap draf, termasuk berita.**
- **Laporan sapuan pekerja TIDAK PERNAH menjadi bukti** — induk WAJIB menjalankan sapuan sendiri atas berkas yang ada di disk di giliran yang sama.
- **Verifikasi pasca-simpan WAJIB membaca REST segar** (content len + intro) — "Pos diperbarui." + jumlah kata editor TIDAK membuktikan badan tampil.
- **Excerpt diperiksa dari REST segar** sebelum meminta gate live. Isi JANGAN PERNAH diawali `<!-- wp:post-content -->` — tag itu menelan seluruh badan saat render.

### 9.3 Gate QC — dua gerbang

- **Gate draf QC: 0 temuan wajib** sebelum instal. Temuan gate diterapkan dalam SATU ronde gabungan → satu light re-gate. Jangan minta gate ulang per temuan. **Light re-gate harus diminta** — jangan biarkan draf mengendap (pelajaran U10, §6).
- **Gate live QC: 0 temuan wajib** sebelum artikel disebut selesai. Verifikasi dari halaman depan anonim (bukan REST saja): judul = draf, excerpt = meta, media md5 = disk, tautan hidup, schema benar, tidak ada node schema basi.
- **Permintaan gate maksimal 2× untuk satu artikel.** Bila permintaan tidak tampak di room QC, JANGAN kirim yang ketiga — read-view room QC bisa membeku; verdict QC adalah bukti terkirim.
- **Satu perbaikan yang diperintahkan untuk satu artikel berlaku untuk SELURUH batch-nya** sebelum penyelesaian dilaporkan.
- **Queue dibangun dari LIVE state** (REST segar), bukan dari rencana/catatan.

---

## 10. Pasca-terbit — tautan, outreach, ukur

- **Indeksasi:** permintaan indeks GSC diajukan sesudah gate live LOLOS; antrean GSC dicatat dan dipantau.
- **Outreach manual JALAN** — kirim email manual ke 5–10 situs per artikel (situs yang pernah menaut ke topik sejenis, wartawan/blogger niche, universitas). Satu kalimat soal temuan + tautan. Tanpa template massal. Daftar disetujui SEO Lead dulu.
- **Blog series JALAN** — setiap artikel statistik diikuti 2–3 artikel pendek turunan (satu angle per artikel) yang menaut kembali ke artikel utama.
- **Infografik yang bisa disematkan JALAN** — setiap infografik + motion disertai kode semat + kredit "Sumber: Garuda Website" + tautan balik.
- **Target akademik — universitas JALAN** — artikel dirancang layak dikutip akademik: Metodologi jelas dan bisa dirujuk, tabel data bersumber + bertahun, angka bisa dikutip per kalimat, URL stabil.
- **Ukur keberhasilan:** GSC (laporan Links), GA4 (trafik rujukan + halaman terpopuler), pantau manual. Target awal (angka final diputuskan pemilik): 3–5 referring domain baru per artikel dalam 90 hari; ≥1 tautan dari situs otoritas; ≥1 kutipan/liputan. Jadwal ukur: 30 hari (laporan singkat), 60 hari, 90 hari (evaluasi penuh + keputusan lanjut/ganti).

---

## Lampiran A — Checklist drafter (sebelum kirim ke R&D)

- [ ] **Nilai lebih dinyatakan satu kalimat di brief DAN hadir di draf** (tabel kompilasi / deret tren / perbandingan dua penerbit / analisis sudut baru / data kita sendiri) — bila tidak ada, draf tidak dikirim
- [ ] Keyword ditentukan di awal dari riset; judul (≤60 kar) memuat keyword verbatim; slug + pembuka + meta + alt memuat keyword
- [ ] Data-riset lengkap: setiap angka kunci + sumber primer + tahun + cara verifikasi + tabel angka dibuang; catatan format SERP 10 besar ada
- [ ] Setiap kalimat berangka: nama sumber + tahun di kalimat yang sama/sebelumnya; aritmetika turunan dihitung ulang
- [ ] Metodologi lengkap: sumber, cara verifikasi, sampel + tahun, semua batas diungkap (termasuk NIHIL); hitungan internal HANYA di CATATAN internal
- [ ] Referensi: 0 orphan; entri berita Garuda di paling atas bila beritanya sudah live; judul sumber sebagai anchor text (bukan URL mentah panjang); merek luar tanpa tautan
- [ ] Tautan semua hidup — dicek satu per satu
- [ ] Struktur: pembuka bombastis, Ringkasan 5 butir dalam KARTU di AWAL (§4.1: satu kalimat + satu angka kunci + sumber/tahun per butir), tepat 5 tabel inti, tepat 5 FAQ, "Apa yang Data Ini Tidak Katakan"
- [ ] Paragraf: maks 2 kalimat, terpanjang ≤25 kata; awalan 0 di atas 2× prosa / 3× daftar
- [ ] Judul/meta/excerpt/slug: meta 140–160 kar memuat keyword; excerpt = meta
- [ ] Media: 1 featured + 4 infografis + 1 motion Penjelajah Data + 5 tabel + 5 FAQ — semua berupa BERKAS nyata; alt detail + unik
- [ ] Checker kanonik LOLOS 0 + cek-aturan-paragraf LOLOS 0 (dijalankan sendiri, bukan dari ingatan)
- [ ] 0 kalimat verbatim dari sumber atau draf lain (sapuan sendiri dijalankan, bukan diasumsikan)
- [ ] 0 isi dapur redaksi di badan artikel (sejarah/proses editorial, framing refresh, "Catatan:" apa pun)

## Lampiran B — Checklist gate (sebelum minta gate draf QC)

- [ ] Nilai lebih terverifikasi HADIR di draf (bukan sekadar diklaim di brief)
- [ ] Verifikasi R&D LOLOS (laporan induk ada, md5 cocok dengan berkas di disk)
- [ ] Set sapuan + manifest dibangun — sapuan tanpa manifest TIDAK SAH
- [ ] md5 draf + brief + data-riset tercatat di permintaan gate
- [ ] Semua temuan R&D diterapkan atau dijawab; perbaikan yang mengubah angka punya resep verbatim
- [ ] Entri berita Garuda sudah ada di Referensi (atau gate diminta dengan Finding-2 yang diakui dan klaster berita sudah dijadwalkan)
- [ ] Pengungkapan batas ditulis di permintaan gate (bukan disembunyikan)

## Lampiran C — Preseden yang mengikat (ringkas)

- **10 Nov 2026 — aturan statistik ditetapkan (perintah pemilik):** edisi tahunan beku; edisi 2024 "Dampak Media Sosial" yang tertimpa data 2025 dikembalikan dari Revisi WordPress; klaim tanpa sumber di edisi lama tetap sebagai dokumen historis.
- **11 Nov 2026 — standar media disetujui pemilik ("Standar artikel statistik sudah oke"):** paket 1 featured + 4 infografis + 1 motion + 5 tabel + 5 FAQ.
- **15 Nov 2026 — Penjelajah Data menggantikan motion 7-slide** (keputusan pemilik); baris kredit ke artikel sendiri wajib; tanpa baris sumber eksternal.
- **16 Nov 2026 — ralat pemilik:** infografis statis tetap dipasang BERDAMPINGAN dengan motion (bukan dihapus); judul sumber di Referensi menjadi anchor text, bukan URL mentah panjang.
- **28 Nov 2026 — D18 (perintah pemilik ~20:03):** data milik sendiri didahulukan — halaman Statistik kita adalah sumber pertama.
- **28 Nov 2026 — U6 T1/T2:** atribusi salah alamat (ASPI diklaim LPI) = temuan substantif — atribusi dicek ke dokumen primer, bukan ke perantara.
- **28 Nov 2026 — artikel "Cara Menulis Artikel SEO" dinilai pemilik 10/100** (terlalu standar dan umum); perintah belajar darinya DITARIK.
- **2 Des 2026 — DataReportal satu sumber di antara yang lain,** bukan sumber utama yang ditonjolkan.
- **2 Des 2026 — hitungan berita pindah ke CATATAN internal; larangan dapur redaksi + prinsip pemilik** (cari solusinya, pembaca tidak perlu tahu prosesnya).
- **2 Des 2026 — U10:** draf "Perilaku Belanja Online Gen Z" mengendap sejak 29 Nov karena light re-gate tidak pernah diminta; sesudah diminta, lolos live gate 0 temuan (GSC #281).
- **3 Des 2026 ~01:20 — pengecualian statistik (perintah pemilik, atas tangkapan artikel statistik Gen Z):** untuk artikel STATISTIK, Ringkasan TIDAK pindah ke akhir — Ringkasan berupa angka/poin di AWAL, didahului paragraf pembuka yang bombastis. Pembaca statistik datang untuk angka; angka disajikan di depan. Bombastis hanya pada framing/interpretasi, angka tidak pernah diubah/dibesarkan. Pengecualian ini mengesampingkan aturan umum Ringkasan-di-akhir (2 Des) KHUSUS untuk artikel statistik; 13 artikel statistik dalam program pindah Ringkasan tidak lagi dipindah ke akhir.
- **4 Des 2026 ~02:0x — Ringkasan format kartu "In Short" (perintah pemilik, atas tangkapan artikel List of Domains "Domain Expiration Timeline"):** Ringkasan artikel statistik ditulis sebagai H2 "Ringkasan" + daftar tepat 5 butir, tiap butir satu kalimat + satu angka kunci + sumber/tahun dalam kurung di akhir, dan tampil DI DALAM KARTU (tema membungkus otomatis — pola Garuda Lite `.in-short`: `main.js` + CSS). Model: "In Short" post 447 LoD (5 butir; sumber "(ICANN, 2026)" / "(registrar help pages, 2026)"). Ringkasan 12 butir draf U10 ditulis ulang ke 5 butir format baru (pilot). Implementasi kartu di tema blog Garuda masih menunggu (room Garuda Website).
- **4 Des 2026 ~05:32 — posisi Ringkasan ditegaskan pemilik (atas tangkapan HP artikel Pogo Sticking, Ringkasan masih H2 pertama padahal bukan statistik):** HANYA artikel statistik yang Ringkasannya di awal dalam kartu; artikel lain Ringkasannya di akhir, tepat sebelum Referensi (standar 2 Des 2026). Pogo Sticking (31156, bukan Statistik) dipindah ke akhir hari itu juga. **Pengecualian kedua (pemilik 4 Des 2026 ~05:42, "PBN tetap di awal"):** artikel PBN tetap di awal — tidak dipindah. Aturan ini kini tertulis eksplisit di standar ini (§0), di README program pindah-Ringkasan, dan di AGENTS.md (aturan baku Ringkasan-di-akhir).
- **3 Des 2026 ~01:33 — tautan internal pada angka (perintah pemilik):** angka menaut ke artikel lain yang memuat data itu, bila ada — sebagai internal link building (menegaskan standar tautan internal butir 2). Bila datanya tidak ada di artikel lain, angka tidak dipaksa menaut ke artikel lain.

---

## Penutup — cara memakai standar ini

Standar ini bukan pajangan. Setiap draf statistik yang masuk gate diuji terhadap Lampiran A dan B — dan setiap penyimpangan yang ditemukan sesudah standar ini berlaku dicatat sebagai preseden baru di Lampiran C, lengkap dengan tanggal dan buktinya. Standar ini diperbarui oleh R&D bila ada preseden baru yang mengikat, dan setiap perubahan diumumkan ke Tim SEO sebelum berlaku.

**Versi:** 1.2 — 5 Desember 2026 (R&D). Disetujui pemilik 3 Des 2026 ~01:34 (v1.0); v1.1 atas perintah pemilik 4 Des 2026 ~02:0x: Ringkasan format kartu "In Short"; v1.2 disetujui pemilik 5 Des ~04:47: motion semat di blok Custom HTML sah (§7.3 butir 4) + §7.5 fallback FAQPage JSON-LD (pelajaran pilot U10). BERLAKU. (Riwayat: 3 Des ~01:30 pengecualian Ringkasan statistik; ~01:33 tautan internal pada angka.)
**Yang menilai standar ini:** pemilik, dari HP-nya, atas artikel-artikel statistik yang dihasilkan standar ini.
