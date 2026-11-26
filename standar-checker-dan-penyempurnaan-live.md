# Standar Checker dan Penyempurnaan Artikel Live

## 0. Tujuan dan ruang lingkup

Artikel yang sudah terbit tetap bisa salah — dan kesalahan pasca-live adalah yang paling mahal, karena sudah dilihat pembaca dan mesin pencari. Standar ini mengatur dua tugas:

- **Checker** — memeriksa artikel yang sudah live, unsur demi unsur, dan melaporkan temuan dengan bukti.
- **Penyempurnaan** — memperbaiki temuan itu di artikel live, dengan perubahan seminimal mungkin dan verifikasi ulang dari sumber live.

Berlaku untuk SEMUA unsur artikel: teks dan struktur, tabel, tautan, gambar, motion/Remotion, infografik, metadata, dan skema. Berlaku untuk semua situs (WordPress dan Blogger), artikel baru maupun refresh. Standar pendamping: Standar Artikel SEO untuk PBN (`standar-artikel-seo-pbn.md`) — standar ini tidak menggantikannya; standar ini mengatur apa yang diperiksa dan diperbaiki SESUDAH artikel live.

## 1. Prinsip bukti — apa yang berlaku sebagai bukti

1. **Hanya sumber live yang berlaku.** Bukti checker adalah: REST segar (`/wp-json/wp/v2/posts/{id}` atau feed JSON Blogger), HTML live (cache-buster), atau DB langsung. Bukan editor, bukan pratinjau, bukan ringkasan.
2. **"Pos diperbarui." bukan bukti.** Pesan sukses editor + jumlah kata editor TIDAK membuktikan badan tampil, excerpt tersimpan, atau media tampil. Verifikasi pasca-simpan WAJIB membaca REST segar (panjang isi + kalimat pembuka).
3. **Klaim "artefak" tanpa bukti REST tidak diterima.** Lonjakan jumlah kata, selisih hitungan, atau angka yang berubah sesudah simpan WAJIB diverifikasi dari REST segar sebelum diterima sebagai artefak hitung. Tanpa bukti REST, itu dianggap isi yang benar-benar berubah.
4. **REST basi bukan bukti kosong.** REST yang basi (cache objek memegang objek lama) tidak membuktikan excerpt kosong atau isi hilang. Sebelum menyatakan sesuatu tidak tersimpan, baca langsung dari DB.
5. **Laporan checker mengutip yang ada di live.** Setiap temuan menyebut lokasi persis (URL + posisi) dan nilai yang teramati, bukan perkiraan. Laporan sapuan atau laporan pekerja TIDAK PERNAH menjadi bukti cakupan/angka — checker menjalankan pemeriksaannya sendiri atas live yang ada.
6. **Satu perbaikan, satu verifikasi.** Setiap perbaikan diverifikasi ulang dari REST segar sebelum dilaporkan selesai. Perbaikan yang belum terverifikasi = belum selesai.

## 2. Tugas checker — per unsur

Checker memeriksa artikel live dari atas ke bawah, unsur demi unsur. Urutannya: metadata → teks dan struktur → tabel → tautan → gambar → motion → infografik → skema.

### 2.1 Teks dan struktur

- **Isi = draf yang lolos gate.** Bandingkan isi live dengan draf (md5 yang lolos gate): jumlah unit, heading, dan kalimat. Selisih apa pun dicatat — termasuk selisih satu kalimat.
- **Isi tidak diawali `<!-- wp:post-content -->`.** Tag pembuka itu menelan seluruh badan saat render: badan tampil KOSONG di REST (len 0) maupun front-end, padahal teks utuh di DB dan jumlah kata editor benar. Artikel sehat tidak memuat `wp:post-content` sama sekali.
- **Tidak ada isi duplikat.** Periksa ekor artikel (daftar Baca + Referensi) tidak tersalin ganda ke awal isi. Lonjakan jumlah kata sesudah simpan adalah duplikat sungguhan sampai terbukti sebaliknya dari REST.
- **Aturan paragraf berlaku di live.** Maks 2 kalimat per paragraf; kalimat terpanjang ≤ ~25 kata (lihat standar PBN §5.4). Satu kalimat tidak boleh terbelah menjadi dua blok `<p>`.
- **Awalan dihitung manual dari live.** Maks 2× prosa (3× daftar). Checker kanonik TIDAK memeriksa awalan — hitung tangan dari teks live. Butir Ringkasan = prosa, apa pun judul H2-nya ("Ringkasan", "Summary", "…in Short", "…in Brief" — checker buta terhadap judul selain "Ringkasan"/"Summary"). Gabungkan bentuk "-nya" ke kata dasarnya ("Nilainya" + "Nilai" = "Nilai"; "Keduanya" + "Kedua" = "Kedua"). Stem = token pertama PENUH dengan tanda baca menempel, kecuali tanda akhir kalimat (. ? ! ") yang dikupas. Pertanyaan FAQ tebal di berita (`**…?**` → `<p><strong>`) ikut terhitung sebagai prosa di live.
- **Judul H2 dan daftar isi.** Setiap tautan daftar isi menunjuk ke id heading yang benar-benar ada di HTML mentah. Heading tidak duplikat id-nya.
- **Kalimat pengungkapan bantuan AI = 0×.** Frasa "dibantu AI" / "dibantu oleh AI" / "dengan bantuan AI" dilarang di artikel, di Metodologi maupun bagian lain.
- **Fakta dan angka.** Setiap angka penting terverifikasi ke sumber yang dibuka (bukan salinan dari draf lain). Angka tanpa sumber = temuan.

### 2.2 Tabel

- **Struktur utuh.** Setiap tabel punya baris header, jumlah kolom konsisten di semua baris, dan tidak ada sel kosong yang seharusnya terisi.
- **Caption tabel.** Caption berbentuk "Tabel N." (titik) ATAU "Tabel N:" (titik dua) — keduanya dikenali. Penghitung awalan WAJIB mengecualikan `<p>` caption tabel yang cocok dengan `Tabel \d+[.:]`; bila tidak, kalimat kedua caption ("ROAS impas menurut margin kotor.") ikut terhitung sebagai prosa. Cross-check dengan hitungan "Judul tabel" checker kanonik.
- **Angka di tabel benar.** Setiap angka di tabel cocok dengan sumbernya; aritmetika (jumlah, selisih, bagi) diperiksa ulang.
- **Tabel tidak meluber di HP.** Di layar 360px tabel scroll di dalam figure-nya (overflow-x), tidak menggeser halaman. Jangan isi Custom CSS per-blok pada blok Tabel.
- **Tautan di dalam tabel hidup.** Setiap tautan di sel tabel diperiksa seperti tautan lain (§2.3).

### 2.3 Tautan

- **Semua tautan hidup.** Periksa setiap tautan (badan, tabel, caption, daftar Baca, Referensi, FAQ) dengan permintaan HTTP: hanya 404/410/400/405 = mati. Tautan yang dialihkan dicatat tujuan akhirnya.
- **Referensi 0 yatim.** Setiap entri Referensi dipakai di badan; setiap label/kutipan di badan punya entrinya. Jangkar tiap entri Referensi = judul halaman tujuan (atau potongan setianya, §6.2 standar PBN).
- **Tautan internal kontekstual.** Tautan internal hanya ke konten relevan, sebagai anchor kontekstual di kalimat yang pembaca memang ingin tahu lebih lanjut. Anchor tanpa kalimat alami = tidak dipasang.
- **Tautan layanan selalu ke halaman layanan yang relevan — tidak pernah ke /services/.** Target dipilih dari topik artikel + minat pembaca; bila tidak ada halaman layanan yang relevan, tautan layanan JANGAN dipaksakan.
- **Tanpa tautan antar-situs PBN** (kecuali diputuskan pemilik) dan tanpa tautan ke situs uang tanpa keputusan pemilik.
- **Tautan otomatis dicatat, bukan dihitung sebagai temuan.** Tautan otomatis Internal Link Juicer (mis. di dalam figcaption) adalah perilaku alat, bukan kesalahan penulis — dicatat sebagai catatan ringan.
- **Tautan penutup ke statistik.** Sesudah artikel statistik terbit, keempat berita pasangannya mendapat satu tautan penutup ke statistik — tanpa gate ulang selama hanya itu yang berubah.

### 2.4 Gambar

- **Gambar utama tampil dan relevan.** Featured image tampil di live (bukan placeholder, bukan 404), relevan dengan topik (bukan generik), dan sesuai standar situs (Garuda: sinematik AI hitam-kuning via Gemini; situs lain: dibuat di sini).
- **Media byte-identik + dilihat.** Setiap media di live cocok md5-nya dengan paket, DAN sudah dilihat checker (bukan hanya cocok md5). Media yang hanya cocok md5 tapi belum dilihat = belum terverifikasi.
- **Alt unik dan deskriptif.** Setiap gambar punya alt yang deskriptif dan unik; alt kosong dicatat.
- **Caption: maks 2 kalimat isi, maks 25 kata.** Baris sumber/kredit ("Sumber foto: …") adalah LABEL, bukan kalimat — tidak dihitung ke batas 2 kalimat/25 kata. Bila sumber dilipat ke dalam kalimat dan totalnya masih ≤25 kata, tetap lipat. Verifikasi paket mencatatnya sebagai "2 kalimat isi + 1 baris sumber".
- **Tanpa baris kredit AI.** Label "Ilustrasi AI" / "Gambar utama: Ilustrasi AI." / "Main image: AI illustration." tidak dipakai di artikel baru (keputusan 25 Nov 2026); artikel terbit yang sudah lolos gate tidak diedit massal.
- **WebP.** Semua gambar baru WAJIB WebP (lossy ~80, target <100 KB/berkas; logo/ikon/transparan WAJIB lossless). JPG dilarang untuk logo transparan. Pengecualian tunggal: postingan Google Business wajib JPG.
- **Dimensi tampil.** Gambar diperkecil ke dimensi tampil; nama berkas deskriptif. Varian ukuran (-WxH) diperiksa dengan URL persis yang dirujuk halaman — varian bisa 404 walau berkas dasarnya 200.
- **Klaim "-1" diverifikasi.** Klaim bahwa berkas mendapat "-1" "karena sudah ada" WAJIB diverifikasi via pencarian media library + status URL nama bersih sebelum ditulis sebagai pengungkapan.
- **Tangkapan layar sebagai bukti.** Setiap klaim penting yang butuh bukti punya tangkapan layar (screenshot sumber) yang tampil dan terbaca di HP.

### 2.5 Motion / Remotion (Penjelajah Data)

- **Motion tampil dan berfungsi.** Setiap motion tampil di live dan tab/interaksinya berfungsi. Jangan ada `<p>` di dalam motion — tema memaksa teks paragraf hitam di latar navy.
- **Grid 1 kolom di HP.** Grid kartu motion memakai 1 kolom di layar sempit (`@media(max-width:640px)` → `grid-template-columns:1fr`); desktop tetap 2 kolom.
- **Kotak semat tetap ada; posisinya yang dirapikan.** Kotak semat (textarea iframe + tombol "Salin kode semat") TIDAK dihapus — hanya posisinya dirapikan. Jangan hapus kotak semat dari artikel mana pun tanpa perintah pemilik.
- **Berkas standalone yang tidak dirujuk dibiarkan.** Berkas motion standalone yang tidak lagi dirujuk isi tetap di Media Library — tidak dihapus, tidak diunggah ulang.
- **Satu motion satu pesan.** Motion menampilkan satu pesan (angka/tren/peringkat) dari data terverifikasi; sumber ditulis di motion.

### 2.6 Infografik

- **Jenis mengikuti pesan.** Porsi → donat, perbandingan → batang, perubahan waktu → garis, proses menyusut → corong, urutan → garis waktu, keputusan → pohon keputusan, aliran → diagram alir, aturan → kartu, ringkasan → poster, angka/tren/peringkat → motion Penjelajah Data. Satu infografik satu pesan (dua pesan = pecah jadi dua gambar). Larangan: donat hanya bila potongannya membentuk 100% (maks 5–6 potong); garis hanya untuk deret waktu; bentuk 3D dilarang; tanpa hiasan yang tidak menjelaskan apa-apa.
- **Angka hanya dari sumber terverifikasi, sumbernya ditulis di grafik.** Teks terbaca di HP tanpa zoom. Format divariasikan mengikuti pesan (gambar statis, HTML semat, motion).

### 2.7 Metadata

- **Judul ≤ 60 karakter** (angka + kata kunci fokus + power word, maks 1–2 power word); angka di judul = jumlah butir di badan; tahun di judul hanya bila isi benar-benar diperbarui.
- **Meta 145–160 karakter, verbatim dengan draf.** Judul SEO, meta, dan excerpt dibandingkan kata per kata dengan draf yang lolos gate.
- **Excerpt = meta description persis.** Excerpt WordPress WAJIB diisi persis dengan meta description — excerpt tampil sebagai subtitle di bawah judul DAN sebagai deskripsi item di RSS. Excerpt otomatis ("Ilustrasi AI" + kalimat pembuka), kalimat artikel lama, atau kalimat badan = temuan wajib. Blogspot: Search Description = potongan setia meta, maks 150 karakter.
- **H1 satu saja, unik, memuat kata kunci.** URL = kata kunci fokus: pendek, huruf kecil, tanda hubung.
- **Kategori/label benar.** WordPress: tepat 1 kategori bentuk yang benar (Guide/Tips/News/Statistics atau Panduan/Tips/Berita/Statistik); berita memakai kategori News + skema NewsArticle saja. Blogger: label = bentuk artikel (Guide/Tips/News/Statistics).
- **Tanggal terbit tidak berubah oleh perbaikan.** Perbaikan live mengubah tanggal modifikasi, bukan tanggal terbit. Penulis sesuai aturan situs (artikel abadi Garuda = Admin; berita = penulis berita).

### 2.8 Skema (schema)

- **Satu node per jenis.** Setiap halaman punya tepat satu node BlogPosting/NewsArticle — periksa postmeta berawalan `rank_math_schema_` bila ditemukan node ganda: baris cadangan (mis. `rank_math_schema_BlogPosting_bak_…`) ikut dirender Rank Math sebagai node kedua. Kunci cadangan WAJIB tanpa awalan itu.
- **FAQPage hanya di dalam JSON-LD.** Skema FAQPage diperiksa di dalam blok JSON-LD saja — jangan pernah mencari di teks halaman.
- **Skema cocok dengan isi.** NewsArticle hanya untuk berita (kategori News); BlogPosting untuk artikel abadi. Tanggal, penulis, dan URL di skema cocok dengan live.

## 3. Tugas penyempurnaan — cara memperbaiki

### 3.1 Aturan umum perbaikan

1. **Diff-only, seminimal mungkin.** Perbaikan mengubah hanya yang diperintahkan QC/checker — tanpa mengubah kata, angka, atau isi lain. Setiap perubahan dicatat (apa, di mana, md5 sebelum/sesudah).
2. **Perbaiki live + selaraskan draf.** Draf di disk diselaraskan dengan live sesudah perbaikan, supaya draf dan live tidak menyimpang. Backup pra-perbaikan disimpan (`.bak-pre-…`).
3. **Verifikasi induk dari REST segar.** Sesudah perbaikan, induk memverifikasi ulang dari REST segar (isi, excerpt, media, tautan) sebelum perbaikan dilaporkan selesai.
4. **Jangan simpan ulang via wp-admin sesudah ubah lewat WP-CLI/SQL.** Editor blok maupun Quick Edit memuat objek basi dan bisa menimpa excerpt/content yang baru diubah (preseden: excerpt LENGTH 152 → 0). Invalidasi yang aman = update REST tertarget yang hanya mengirim field yang diubah, atau aksi wp-admin yang tidak menyimpan post sama sekali.
5. **Jangan ulangi rute yang tertutup.** Flush cache objek via skrip PHP tertutup pengaman sistem — jangan coba lagi lewat rute itu atau parafrasenya.

### 3.2 Perbaikan yang TIDAK perlu gate ulang

- Satu tautan penutup ke statistik yang ditambahkan tanpa mengubah isi lain.
- Perbaikan tampilan pasca-gate atas perintah pemilik (mis. grid motion 1 kolom di HP, posisi kotak semat) — perbaiki live + verifikasi induk dari REST segar, tanpa re-gate.
- Penambahan satu pertanyaan FAQ (bukan aturan wajib di Blogger) selama hanya itu yang berubah.
- Penautan tautan yang tadinya teks polos sesudah artikel tujuan terbit.
- Penambahan satu baris "Nilai tambah" ke CATATAN sebelum paket dibuat.

### 3.3 Perbaikan yang WAJIB light re-gate (diff-only)

- Perubahan isi apa pun di luar butir 3.2: kalimat ditulis ulang, angka diperbaiki, butir ditambah/dihapus, caption ditulis ulang. Light re-gate memakai diff-only: QC memeriksa hanya selisihnya (md5 backup = md5 gate persis, diff tepat seperti yang diklaim).
- Bila light re-gate menemukan temuan baru, perbaiki tepat sesuai resep QC dan minta light re-gate lagi — jangan mengubah hal lain di antaranya.

### 3.4 Prosedur perbaikan untuk kesalahan khas

- **Badan kosong (`wp:post-content`):** hapus HANYA 24 karakter tag pembuka itu → isi diawali `<!-- wp:paragraph -->` → verifikasi REST segar (content len + intro). Jangan sentuh teks.
- **Isi duplikat:** hapus salinan ganda (biasanya ekor: daftar Baca + Referensi yang tersalin ke awal) → hitung ulang href/heading/butir dari REST segar.
- **Excerpt salah/kosong:** isi kolom Excerpt dengan meta description persis → periksa excerpt dari REST segar; bila salah/kosong, perbaiki dan verifikasi ulang SEBELUM meminta gate live.
- **Tautan layanan ke /services/:** alihkan href ke halaman layanan yang relevan (topik artikel) — hanya href yang berubah, draf tidak diubah.
- **Node skema ganda:** ganti nama kunci cadangan (tanpa awalan `rank_math_schema_`) → verifikasi tiap halaman kembali 1 node.
- **Kalimat "dibantu AI":** hapus tepat satu blok kalimat itu — tanggal terbit tidak berubah, keterlacakan temuan gate tidak disentuh.

## 4. Taksonomi kesalahan pasca-live (preseden)

| # | Kesalahan | Preseden | Cara menangkap |
|---|-----------|----------|----------------|
| 1 | Excerpt ≠ meta (otomatis / kalimat lama / kalimat badan) | 12 dari 13 artikel 23 Nov 2026 | REST segar: excerpt vs meta |
| 2 | Badan kosong — isi diawali `<!-- wp:post-content -->` | 4 artikel ronde Pernikahan Dini, 25 Nov 2026 | REST segar: content len + intro |
| 3 | Isi duplikat sesudah simpan | Ronde Pernikahan Dini (+277/+154/+324/+334 kata) | REST segar: hitung href/heading/butir |
| 4 | Excerpt terhapus simpan ulang wp-admin | Local SEO 25 Nov 2026 (LENGTH 152 → 0, dua kali) | DB langsung + REST segar |
| 5 | REST basi dibaca sebagai kosong | Local SEO 25 Nov 2026 (excerpt ada, LENGTH 152) | DB langsung sebelum menyimpulkan |
| 6 | Konten terbit ganda | List of Domains "Already Taken" | Bandingkan isi live vs draf |
| 7 | Tautan layanan ke /services/ | 24 berita, 26 Nov 2026 | Sapuan href live |
| 8 | Klaim "-1" palsu | Followers Gratis, 26 Nov 2026 | Cari media library + URL nama bersih |
| 9 | Caption "Tabel N." lolos regex | Live gate Niaga, 26 Nov 2026 | Regex `Tabel \d+[.:]` |
| 10 | Stemming "-nya" tidak dihitung alat | Live gate Tokenisasi TIDAK LOLOS 3, 26 Nov 2026 | Hitung manual gabung "-nya" |
| 11 | Judul Ringkasan "…in Short" buta checker | Gate Champagne vs Crémant 7/39, 26 Nov 2026 | Hitung manual semua butir Ringkasan |
| 12 | Set sapuan tanpa saudara paralel | Gate SRT, 26 Nov 2026 | Glob disk saat ini, hanya target dikecualikan |
| 13 | Node BlogPosting ganda | Perbaikan BlogPosting, 25 Nov 2026 | Cek postmeta `rank_math_schema_` |
| 14 | Grid motion 2 kolom di HP | Perintah pemilik 26 Nov 2026 ~12:51 | Cek 360px |
| 15 | Kalimat "dibantu AI" di live | 5 artikel dibersihkan 22 Nov 2026 | Cari "dibantu AI" di seluruh teks |
| 16 | Penanda terbit tidak ditulis | 5 berita PBN 24 Nov 2026 (siap_pasang palsu 75–80 jam) | Dashboard vs daftar posting live |

## 5. Laporan checker

Laporan checker memuat, dalam urutan ini:

1. **Verdict** — LOLOS 0 / TIDAK LOLOS N (dengan N temuan wajib) / catatan ringan (LN).
2. **Identitas yang diperiksa** — judul artikel (bahasa manusia, bukan kode), URL live, Post ID, tanggal terbit, md5 draf yang dibandingkan.
3. **Temuan** — tiap temuan: lokasi persis, nilai yang teramati, aturan yang dilanggar, resep perbaikan (kata per kata bila memungkinkan).
4. **Verifikasi yang dilakukan** — checker kanonik, sapuan, hitungan awalan manual, verifikasi referensi/angka, media dilihat, tautan diperiksa — masing-masing dengan hasilnya.
5. **Catatan ringan** — hal yang bukan temuan tapi patut dicatat (mis. CATATAN belum punya "Nilai tambah").
6. **Perubahan yang TIDAK perlu gate ulang** — bila ada, dicatat eksplisit supaya tidak disangka pelanggaran.

Laporan yang mengutip kalimat yang tidak ada di live (grep 0×) adalah laporan basi — checker WAJIB memeriksa atas live yang ada di giliran yang sama.

## 6. Checklist checker (satu halaman, bisa dicentang)

- [ ] Metadata: judul ≤60, meta 145–160 verbatim, excerpt = meta persis, H1 1×, URL = kata kunci, kategori/label benar
- [ ] Isi live = draf lolos gate (unit, heading, kalimat); tidak diawali `<!-- wp:post-content -->`; tidak ada duplikat
- [ ] Paragraf ≤2 kalimat; kalimat terpanjang ≤~25 kata; awalan manual 0 di atas 2× (gabung "-nya", Ringkasan = prosa)
- [ ] Daftar isi: setiap tautan menunjuk id heading yang ada di HTML mentah
- [ ] Tabel: struktur utuh, caption `Tabel \d+[.:]` dikecualikan dari prosa, angka terverifikasi, tidak meluber di 360px
- [ ] Tautan: semua hidup (hanya 404/410/400/405 = mati); Referensi 0 yatim; jangkar = judul tujuan; layanan → halaman relevan
- [ ] Gambar: featured tampil + relevan; media md5 cocok + dilihat; alt unik; caption 2 kalimat isi + 1 baris sumber; WebP
- [ ] Motion: tampil + berfungsi; grid 1 kolom ≤640px; kotak semat ada; tanpa `<p>` di dalam motion
- [ ] Infografik: jenis mengikuti pesan; satu pesan per gambar; angka terverifikasi + sumber di grafik; terbaca di HP
- [ ] Skema: 1 node BlogPosting/NewsArticle; FAQPage hanya di JSON-LD; skema cocok dengan isi
- [ ] "dibantu AI" 0× di seluruh teks
- [ ] Tanggal terbit tidak berubah oleh perbaikan; penanda TERBIT.md ditulis/diupdate

## 7. Riwayat standar ini

- 26 Nov 2026 — Draf R&D v1. Disusun atas perintah pemilik ("Ada banyak potensi kesalahan setelah artikel live. Saya ingin dibuatkan standar untuk tugas checker dan penyempurnaan." + "Tabel, link, remotion, gambar dan semua unsur artikel"). Sumber: 290+ pelajaran di AGENTS.md (preseden 22–26 Nov 2026), analisis gate-wait, riset peningkatan kualitas PBN (263 laporan QC), dan verdict live gate.
- Perubahan berikutnya dicatat di sini dengan tanggal + siapa yang memutuskan.
