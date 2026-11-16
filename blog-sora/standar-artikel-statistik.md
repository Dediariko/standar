# Standar Artikel Statistik — Blog Sora

**Status: DRAF — disusun 15 November 2026, menunggu persetujuan user.**
**Acuan:** `rencana-blog-sora.md` (Revisi 3) §3, §4, §11, §12, §16, §19.3 · `format-artikel-anti-ai.md` · `dokumen-quality-control.md` · Aturan Artikel Statistik Garuda Blog (`~/workspace/garuda-blog/aturan-artikel-statistik.md`, 10 Nov 2026).
**Latar:** standar ini ditulis karena pilot "Statistik AI 2026" (15 Nov 2026) tayang tanpa media — drafnya hanya mencantumkan media sebagai "rencana". Standar ini menutup celah itu: media adalah deliverable nyata, bukan rencana.

## 1. Definisi: apa itu artikel statistik

Artikel statistik adalah artikel yang isi utamanya adalah DATA ANGKA yang terikat pada satu periode atau tahun tertentu — tabel angka, persentase, jumlah pengguna, ukuran pasar — di mana angka-angka itu sendiri adalah nilai artikelnya, dan pembaca merujuk artikel itu sebagai sumber untuk periode tersebut.

### Ciri-ciri (bila 2 atau lebih terpenuhi, artikel itu artikel statistik)

1. Judul atau isi memuat angka tahun / periode data (2026, "Digital 2026", dst.), atau angka-angka menjadi tulang punggung isi.
2. Sumber datanya adalah laporan berkala yang terbit per tahun / per periode (Stanford AI Index, McKinsey Global Survey, DataReportal Digital, e-Conomy SEA, WEF Future of Jobs, dan sejenisnya).
3. Artikelnya dirujuk sebagai sumber untuk tahun itu — banyak situs mengutipnya, dipakai sebagai rujukan tulisan lain.
4. Isinya usang secara alami ketika edisi data berikutnya terbit — tetapi edisi lama tetap punya nilai sebagai referensi tahun itu.

### Yang BUKAN artikel statistik

Tutorial dan cara, konsep dan kerangka, panduan dan opini — meski memuat angka, angkanya bukan tulang punggung isi dan tidak terikat edisi tahunan. Artikel-artikel itu mengikuti format artikel biasa (`format-artikel-anti-ai.md`), bukan standar ini.

## 2. Aturan edisi — dibekukan

1. **Edisi lama DIBEKUKAN.** Isi, angka, dan tanggal terbit tetap apa adanya. Tidak ditulis ulang, tidak disegarkan tanggalnya, tidak diperbarui angkanya. Tidak ada penyesuaian apa pun.
2. **Edisi tahun baru = ARTIKEL BARU terpisah.** Judul dan slug baru dengan tahunnya, tanggal terbit baru, dan tautan ke edisi lama sebagai "Baca juga" / referensi.
3. **Sebelum menulis ulang artikel apa pun, periksa dulu:** apakah artikel itu artikel statistik (cek judul, kategori, tabel angka, sumber laporan tahunan)? Bila ya — JANGAN tulis ulang. Buat edisi baru.
4. **Bila artikel statistik terlanjur ditulis ulang**, kembalikan edisi lama dari Revisi WordPress, lalu pindahkan konten baru ke artikel baru yang terpisah.
5. **Versi bahasa kedua adalah adaptasi terpisah, bukan terjemahan** (rencana §12): kata kunci, judul, contoh, mata uang, dan tautan penutup disesuaikan per bahasa. Versi kedua hanya untuk aset linkable/flagship atau artikel yang sudah terbukti ramai di bahasa pertamanya.

## 3. Verifikasi data — tidak ada angka tanpa bon

1. Setiap angka diverifikasi ke **sumber primer** yang hidup (HTTP 200 atau dibuka langsung): laporan aslinya, bukan ringkasan pihak ketiga bila laporan aslinya bisa diakses.
2. Angka yang tidak terverifikasi **tidak ditulis** — bukan ditulis dengan catatan "perlu dicek".
3. Bila sumber memakai populasi atau definisi yang berbeda (mis. survei McKinsey vs Stanford), angkanya **tidak dicampur atau dibandingkan langsung** — dan batas ini ditulis terbuka di artikel ("Yang belum diketahui").
4. Angka yang berasal dari metrik pemiliknya sendiri (mis. jumlah pengguna yang diumumkan perusahaan) disebut sebagai metrik pemiliknya, bukan fakta yang diaudit pihak luar.
5. Sumber dicantumkan **hanya lewat daftar Referensi di akhir** — tidak disebut atau dipromosikan di intro, badan, caption, atau metodologi. Tidak ada ajakan mengutip.
6. Referensi **hanya otoritas tinggi**: laporan resmi, dokumentasi resmi, lembaga riset, media/otoritas industri yang diakui. Blog pihak ketiga tidak masuk daftar Referensi.

## 4. Struktur wajib

| # | Butir | Ambang |
|---|---|---|
| 1 | Pembuka berita (fakta spesifik + tanggal/sumber), BUKAN definisi ("X adalah…") | ada |
| 2 | Ringkasan 3–4 butir setelah pembuka | 3–4 butir |
| 3 | Tabel data | tepat 5 tabel |
| 4 | FAQ | tepat 5 pertanyaan + jawaban |
| 5 | Referensi (hanya otoritas tinggi, §3 poin 6) | semua tautan hidup |
| 6 | Baris pemeliharaan: "Diterbitkan [tanggal] · Terakhir diuji [tanggal] · Data per: [bulan tahun] · Tier A — cek ulang tiap 3 bulan" | ada |
| 7 | Aturan paragraf: maks 2 kalimat per paragraf, target 20–25 kata (lihat `blog_paragraph_rule`) | 0 pelanggaran |
| 8 | Frasa klise (daftar `format-artikel-anti-ai.md` §5) | 0 |
| 9 | Kepadatan data | ≥3 angka / 100 kata |
| 10 | Pendirian tegas (satu sikap artikel, mis. apa arti angka-angkanya) | minimal 1 |
| 11 | Ketidaktahuan jujur (apa yang belum diketahui / batas data) | minimal 1 |
| 12 | Penutup: "Cara memakai data ini" + SATU tautan penutup (freebie ATAU landing produk) — tanpa tautan placeholder | 1 tautan, URL asli |

Kategori artikel statistik: **Data** (aset linkable). Judul SEO ≤55 karakter, H1 ≤70 karakter, slug pendek dan permanen.

## 5. Media — WAJIB sebagai deliverable nyata

**Artikel statistik tanpa media nyata belum memenuhi standar dan belum boleh disebut selesai.** "Rencana media" di dalam draf BUKAN deliverable. Gate pra-terbit (QC §2.D) memeriksa file medianya satu per satu — bukan rencananya.

### 5.1 Featured image — 1 buah, wajib

- Palet Corporate Identity Sora: dasar navy `#0B1020`, aksen gradasi violet `#6C4DFF` → cyan `#22D3EE`. Tidak ada warna dominan lain.
- Hook berupa teks besar: 3–6 kata, memakai frasa kata kunci atau janji hasil artikelnya, huruf tebal, terbaca jelas pada ukuran thumbnail kecil. Uji wajib: gambar diperkecil 10% — teks tetap terbaca.
- Satu elemen visual utama: grafik/diagram dari data artikelnya (bukan stok generik, bukan kolase ramai).
- Clean: ruang kosong lega, maksimal 3 elemen (teks hook + visual utama + aksen brand).
- Tanda brand konsisten: nama "Sora Digital" (EN) / "Sora Digital Indonesia" (ID) di pojok kiri atas, kecil dan tidak bersaing dengan hook.
- Persona @zarahhikari TIDAK dipakai di featured image.
- Format: 1200×675 (16:9), .webp (konversi di luar WordPress), nama file = slug artikel, alt text = deskripsi + kata kunci.

### 5.2 Infografis — 4 buah, wajib

- **Model utama infografis Sora adalah MOTION HTML5** (arahan Yudha 14 Nov 2026) — lihat §5.3. Keempat infografis dibuat sebagai motion; versi statis WebP di bawah ini adalah poster cadangan + versi bagikan, bukan pengganti motion.
- **Format baku infografis adalah "Penjelajah Data"** (aturan baku user 15 Nov 2026, berlaku untuk setiap kebutuhan media infografis): satu kotak motion berisi 3 angka kunci (penghitung animasi), tombol geser tahun bila ada data 2 tahun sebanding, batang perbandingan, branding + catatan tambahan bila ada + baris kredit WAJIB yang menaut ke artikel itu sendiri (format: <a>Judul Artikel</a> by Sora Digital). TANPA baris sumber eksternal — sumber sudah ada di Referensi di bawah artikel (aturan user 15 Nov 2026). Baris kredit itu PENTING: itulah tautan yang otomatis didapat saat orang melakukan embed. Kotak semat di bawah motion: textarea readonly berisi kode lengkap motion + tombol 'Salin Kode Embed', tanpa judul H3 dan tanpa paragraf keterangan. Teks adalah teks HTML asli yang me-reflow di HP. Warna teks WAJIB eksplisit (pelajaran pilot Garuda 15 Nov 2026: warna h2 tema menimpa putih warisan, judul sempat gelap di atas latar gelap di halaman live). Responsif: container width:100% (maks 720px), kartu penghitung flex-wrap:wrap (flex:1 1 150px, min-width:0), menumpuk ke bawah di ≤560px. Alasan: infografis gambar mengecil utuh di HP sampai teksnya tidak terbaca (bukti: inventaris Garuda 15 Nov 2026 — infografis landscape 1200px skala 0,26, teks ~7px). Gambar statis hanya pengecualian (peta, tangkapan layar antarmuka asli, foto) — dan teksnya harus tetap terbaca di HP 360px.
- Datanya dari sumber terverifikasi (§3) — bukan dekorasi ulang isi artikel.
- **Sumber + tanggal data tertulis DI DALAM gambar** (bukan hanya di caption).
- **Kode semat + lisensi pakai ulang** di bawah gambar saat dipasang: boleh dipakai ulang dengan kredit dan tautan ke sumber. Tanpa kode semat dan lisensi, orang menyimpan gambarnya lalu mengunggah ulang tanpa tautan.
- Dua ukuran tiap infografis: **versi lebar untuk artikel** (1200×675) dan **versi vertikal untuk Pinterest** (900×1200).
- Nama file dan alt text memakai kata kunci bahasa artikelnya.
- Template desain wajib yang teksnya mudah diganti (untuk versi bahasa kedua, rencana §12).
- Teks dan angka di infografis **harus persis** — dibangun dengan kode (HTML/CSS yang dirender jadi gambar, atau Python PIL/matplotlib). Generator gambar AI **dilarang** untuk teks dan angka (sering salah eja/angka); AI hanya boleh untuk visual ilustratif bila perlu.

### 5.3 Motion HTML5 — 1 buah, wajib

- Format baku motion adalah "Penjelajah Data" (lihat §5.2).
- Satu file mandiri tanpa dependensi eksternal (tanpa CDN, tanpa font eksternal, tanpa pustaka luar).
- Teks minimal (judul, frasa kunci, label status); gerak yang membawa pesan (penghitung animasi, toggle, kartu perbandingan).
- Menghormati `prefers-reduced-motion`: bila pengguna mematikannya, motion menampilkan nilai akhir tanpa animasi.
- Dibuat dalam dua keluaran: file mandiri (hosting/iframe) + versi semat untuk blok Custom HTML WordPress.
- Versi statis WebP dibuat sebagai poster cadangan dan kebutuhan gambar bagikan.
- Standar isi §5.2 berlaku penuh: datanya dari sumber terverifikasi, ada sumber + tanggal di dalamnya, dan ada kode semat + lisensi kredit untuk aset linkable.

### 5.4 Tabel — 5 buah, wajib (§4 poin 3)

- Header navy brand berteks putih, baris zebra, padding lega; di HP tabel berlebar minimum dengan scroll samping di dalam tabelnya dan kolom pertama sticky. Tampilan diatur CSS tema; artikel cukup menyiapkan tabel HTML yang bersih dan terstruktur.

## 6. Pelajaran — "rencana media" BUKAN deliverable

Pilot "Statistik AI 2026" (15 Nov 2026) membuktikan celahnya: draf V1 mencantumkan media hanya sebagai "Rencana media (catatan produksi — BUKAN bagian isi artikel)", lalu artikel itu terbit tanpa satu pun file media — dan sempat dilaporkan selesai. Kesalahan ini tidak boleh terulang:

1. **Draf artikel statistik tidak dinyatakan selesai sebelum file medianya ada** — featured, 4 infografis (lebar + vertikal), motion + poster cadangan, semuanya berupa file di folder media artikel.
2. **Manifest pemasangan** (`media/<slug>/manifest.md`) wajib ditulis bersama media: daftar tiap file, alt text, di bagian artikel mana dipasang, dan kode semat + lisensi tiap infografis.
3. **Gate pra-terbit memeriksa file media** (QC §2.D, butir D1–D5): bila satu file media belum ada, artikel belum lolos gate — sekalipun teksnya sudah sempurna.
4. **Tanpa tautan placeholder.** Artikel tidak boleh tayang dengan tautan yang belum ada URL aslinya (mis. "[TAUTAN FREEBIE — isi saat instal]"). Bila URL belum ada, baris tautannya tidak dipasang — ditambahkan saat URL-nya sudah ada.

## 7. Penyesuaian perangkat format tutorial untuk artikel data

Perangkat `format-artikel-anti-ai.md` yang dirancang untuk artikel tutorial **tidak semuanya berlaku** untuk artikel statistik, dan pemaksaan penerapannya merusak artikel. Yang berlaku dan yang tidak:

| Perangkat | Artikel statistik |
|---|---|
| Pembuka hasil + biaya jujur | Diadaptasi: pembuka berita dengan bon = atribusi sumber + tanggal |
| Seksi "Yang Gagal" | Tidak berlaku — diganti bagian ketidaktahuan jujur (§4 poin 11) |
| Prompt utuh siap salin | Tidak berlaku (artikel data tidak punya prompt) |
| Suara praktisi "saya" | Diadaptasi: suara penyusun data, bukan "saya mencoba" |
| Angka di mana-mana | Berlaku penuh (§4 poin 9) |
| Produk demo tetap | Tidak berlaku (artikel data tidak membahas produk Sora) |
| Bank bingkai (bukan checklist) | Berlaku: varian bingkai dipakai acak, tidak pernah sama dua artikel berurutan |
| Baris pemeliharaan | Berlaku penuh (§4 poin 6) |
| Kotak keterangan kepentingan (§7 rencana) | Tidak berlaku bila artikel tidak membahas produk Sora |
| Checklist penutup | Diadaptasi: "Cara memakai data ini" + satu tautan penutup |

## 8. Pemeliharaan — Tier A

Artikel statistik masuk **Tier A — cek ulang tiap 3 bulan** (rencana §16). Pada tiap cek: periksa apakah edisi data berikutnya sudah terbit; bila sudah, edisi baru ditulis sebagai artikel terpisah (§2) — edisi ini tetap dibekukan. Pembaruan (bila ada, mis. koreksi) dicatat terbuka di bawah artikel ("Pembaruan [tanggal]: yang berubah apa"), tidak diedit diam-diam.

## 9. Checklist gate artikel statistik (ringkas — untuk QC)

- [ ] Edisi beku 2026, bukan tulis ulang edisi lama
- [ ] Semua angka terverifikasi ke sumber primer (§3)
- [ ] Pembuka berita, Ringkasan 3–4, 5 tabel, 5 FAQ, Referensi otoritas
- [ ] Baris pemeliharaan Tier A, paragraf 0 pelanggaran, klise 0, data ≥3/100 kata
- [ ] Featured image 1200×675 .webp (CI Sora) — FILE ADA
- [ ] 4 infografis lebar + 4 vertikal — FILE ADA, sumber + tanggal di dalam gambar
- [ ] Motion HTML5 + versi semat + poster WebP — FILE ADA
- [ ] Manifest pemasangan lengkap (file, alt, penempatan, kode semat + lisensi)
- [ ] Tanpa tautan placeholder
- [ ] Halaman LIVE diperiksa (struktur paragraf, gambar hidup, tautan hidup, judul/tanggal benar)
