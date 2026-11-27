# Standar Checker dan Penyempurnaan Artikel Live

Versi 2 — 26 Nov 2026 (penggabungan). Standar kanonik SATU-SATUNYA untuk tugas checker dan penyempurnaan artikel live. Menggantikan "Standar Check Tampilan Artikel Live" (Tim Checker Live, 26 Nov 2026 ~13:52) sebagai standar terpisah — isinya sudah dilipat ke dokumen ini.

## 0. Tujuan dan ruang lingkup

Artikel yang sudah terbit tetap bisa salah — dan kesalahan pasca-live adalah yang paling mahal, karena sudah dilihat pembaca dan mesin pencari. Standar ini mengatur dua tugas:

- **Checker** — memeriksa artikel yang sudah live, unsur demi unsur, dan melaporkan temuan dengan bukti.
- **Penyempurnaan** — memperbaiki temuan itu di artikel live, dengan perubahan seminimal mungkin dan verifikasi ulang dari sumber live.

Berlaku untuk SEMUA unsur artikel: teks dan struktur, tabel, tautan, gambar, motion/Remotion, infografik, metadata, skema, layout, menu/drawer, dan kecepatan. Berlaku untuk semua situs (WordPress dan Blogger), artikel baru maupun refresh. Standar pendamping: Standar Artikel SEO untuk PBN (`standar-artikel-seo-pbn.md`) — standar ini tidak menggantikannya; standar ini mengatur apa yang diperiksa dan diperbaiki SESUDAH artikel live.

Artikel belum selesai hanya karena sudah terbit. Artikel selesai bila seluruh check wajib di dokumen ini lolos di halaman live.

## 1. Prinsip bukti — apa yang berlaku sebagai bukti

1. **Hanya sumber live yang berlaku.** Bukti checker adalah: REST segar (`/wp-json/wp/v2/posts/{id}` atau feed JSON Blogger), HTML live (cache-buster), atau DB langsung. Bukan editor, bukan pratinjau, bukan ringkasan.
2. **"Pos diperbarui." bukan bukti.** Pesan sukses editor + jumlah kata editor TIDAK membuktikan badan tampil, excerpt tersimpan, atau media tampil. Verifikasi pasca-simpan WAJIB membaca REST segar (panjang isi + kalimat pembuka).
3. **Klaim "artefak" tanpa bukti REST tidak diterima.** Lonjakan jumlah kata, selisih hitungan, atau angka yang berubah sesudah simpan WAJIB diverifikasi dari REST segar sebelum diterima sebagai artefak hitung. Tanpa bukti REST, itu dianggap isi yang benar-benar berubah.
4. **REST basi bukan bukti kosong.** REST yang basi (cache objek memegang objek lama) tidak membuktikan excerpt kosong atau isi hilang. Sebelum menyatakan sesuatu tidak tersimpan, baca langsung dari DB.
5. **Laporan checker mengutip yang ada di live.** Setiap temuan menyebut lokasi persis (URL + posisi) dan nilai yang teramati, bukan perkiraan. Laporan sapuan atau laporan pekerja TIDAK PERNAH menjadi bukti cakupan/angka — checker menjalankan pemeriksaannya sendiri atas live yang ada.
6. **Satu perbaikan, satu verifikasi.** Setiap perbaikan diverifikasi ulang dari REST segar sebelum dilaporkan selesai. Perbaikan yang belum terverifikasi = belum selesai.
7. **HP lebih dulu.** Check utama dilakukan pada lebar 360px. Render di HP pemilik adalah penentu terakhir bila hasil check berbeda dengan tampilan di perangkat lain.
8. **Rapi dan presisi.** Jarak antar elemen konsisten, paragraf terpisah rapi, tidak ada teks menempel, meluber, atau terpotong.

## 2. Tugas checker — per unsur

Checker memeriksa artikel live dari atas ke bawah, unsur demi unsur. Urutannya: akses dan identitas → teks dan struktur → tabel → tautan → gambar → motion → infografik → metadata → skema → layout → menu/drawer → daftar isi → SEO live → kecepatan.

### 2.1 Teks dan struktur

- **Akses dan identitas dulu.** URL live membuka status 200 tanpa pengalihan yang tidak seharusnya — di HP, URL bersih tanpa tambahan `?m=1`. Judul tampil persis seperti yang disetujui, satu H1 saja (judul artikel di halaman posting, judul blog di homepage). Penulis, tanggal terbit, dan kategori tampil benar dan tidak berubah karena perbaikan tampilan. Bila halaman tidak bisa dibuka, judul salah, atau excerpt tidak sama dengan meta, hentikan check, perbaiki dulu butir itu, lalu ulangi dari awal.
- **Isi = draf yang lolos gate.** Bandingkan isi live dengan draf (md5 yang lolos gate): jumlah unit, heading, dan kalimat. Selisih apa pun dicatat — termasuk selisih satu kalimat.
- **Isi tidak diawali `<!-- wp:post-content -->`.** Tag pembuka itu menelan seluruh badan saat render: badan tampil KOSONG di REST (len 0) maupun front-end, padahal teks utuh di DB dan jumlah kata editor benar. Artikel sehat tidak memuat `wp:post-content` sama sekali.
- **Tidak ada isi duplikat.** Periksa ekor artikel (daftar Baca + Referensi) tidak tersalin ganda ke awal isi. Lonjakan jumlah kata sesudah simpan adalah duplikat sungguhan sampai terbukti sebaliknya dari REST.
- **Aturan paragraf — beda per situs.** Hitungan paragraf dan gaya penulisan Garuda blog BERBEDA dengan situs lain. **Khusus Garuda blog:** setiap paragraf maksimal dua kalimat, target 20–25 kata per paragraf; satu kalimat tidak terpecah ke dua blok paragraf, dan tidak ada `<br>` di antara kalimat di dalam satu paragraf; awalan kalimat dihitung dari seluruh teks live — prosa dan jawaban FAQ digabung — setiap awalan maksimal dua kali; label tebal di awal kalimat ikut dihitung sebagai awalan; kalimat penunjuk navigasi tidak dihitung; penghitungan awalan versi stemmed dilakukan manual (bentuk "-nya" digabung ke kata dasarnya). **Situs lain (PBN Blogspot/WordPress, Trio, Bunda Usaha, dan lainnya):** checker live hanya memeriksa tampilan paragraf — rapi, terpisah, terbaca, tidak menempel — dan memakai standar penulisan situs itu masing-masing, bukan angka Garuda. Jangan menggagalkan artikel non-Garuda karena tidak memenuhi hitungan Garuda.
- **Awalan dihitung manual dari live.** Checker kanonik TIDAK memeriksa awalan — hitung tangan dari teks live. Butir Ringkasan = prosa, apa pun judul H2-nya ("Ringkasan", "Summary", "…in Short", "…in Brief" — checker buta terhadap judul selain "Ringkasan"/"Summary"). Gabungkan bentuk "-nya" ke kata dasarnya ("Nilainya" + "Nilai" = "Nilai"; "Keduanya" + "Kedua" = "Kedua"). Stem = token pertama PENUH dengan tanda baca menempel, kecuali tanda akhir kalimat (. ? ! ") yang dikupas. Pertanyaan FAQ tebal di berita (`**…?**` → `<p><strong>`) ikut terhitung sebagai prosa di live.
- **Judul H2 dan daftar isi.** Setiap tautan daftar isi menunjuk ke id heading yang benar-benar ada di HTML mentah. Heading tidak duplikat id-nya. Struktur heading berurutan: H1 hanya judul, H2 untuk bagian utama dan nama seksi, H3 untuk subbagian dan judul artikel di daftar.
- **Kalimat pengungkapan bantuan AI = 0×.** Frasa "dibantu AI" / "dibantu oleh AI" / "dengan bantuan AI" dilarang di artikel, di Metodologi maupun bagian lain.
- **Fakta dan angka.** Setiap angka penting terverifikasi ke sumber yang dibuka (bukan salinan dari draf lain). Angka tanpa sumber = temuan.

### 2.2 Tabel

- **Struktur utuh.** Setiap tabel punya baris header, jumlah kolom konsisten di semua baris, dan tidak ada sel kosong yang seharusnya terisi.
- **Caption tabel.** Caption berbentuk "Tabel N." (titik) ATAU "Tabel N:" (titik dua) — keduanya dikenali. Penghitung awalan WAJIB mengecualikan `<p>` caption tabel yang cocok dengan `Tabel \d+[.:]`; bila tidak, kalimat kedua caption ("ROAS impas menurut margin kotor.") ikut terhitung sebagai prosa. Cross-check dengan hitungan "Judul tabel" checker kanonik.
- **Angka di tabel benar.** Setiap angka di tabel cocok dengan sumbernya; aritmetika (jumlah, selisih, bagi) diperiksa ulang.
- **Tabel tidak boleh terpotong di HP.** Setiap tabel dibungkus wadah yang bisa digeser menyamping (`overflow-x: auto`), sehingga tabel lebar tetap utuh di dalam layar 360px. Tidak ada kolom, angka, atau judul tabel yang hilang di tepi kanan. Judul kolom tetap terbaca dan sel tidak pecah menjadi potongan kata yang tidak wajar. Di desktop, tabel tampil penuh tanpa perlu digeser, kecuali tabel yang memang sangat lebar. Perbaikan baku: bungkus tabelnya — jangan perkecil huruf sampai tidak terbaca, jangan potong kolom, dan jangan hapus tabel.
- **Tabel yang sama diperiksa juga di artikel lain dalam batch yang sama** — tabel lebar biasanya memakai pola yang sama.
- **Tautan di dalam tabel hidup.** Setiap tautan di sel tabel diperiksa seperti tautan lain (§2.3).

### 2.3 Tautan

- **Semua tautan hidup.** Periksa setiap tautan (badan, tabel, caption, daftar Baca, Referensi, FAQ) dengan permintaan HTTP: hanya 404/410/400/405 = mati. Tautan yang dialihkan dicatat tujuan akhirnya. Diperiksa satu per satu, bukan disampel.
- **Referensi 0 yatim.** Setiap entri Referensi dipakai di badan; setiap label/kutipan di badan punya entrinya. Jangkar tiap entri Referensi = judul halaman tujuan (atau potongan setianya, §6.2 standar PBN). Referensi hanya dicantumkan sebagai tautan di bagian Referensi — sumber tidak disebut atau dipromosikan di intro, badan, caption, atau Metodologi. Nama merek luar di Referensi berita tampil sebagai teks biasa tanpa tautan.
- **Tautan internal kontekstual.** Tautan internal hanya ke konten relevan, sebagai anchor kontekstual di kalimat yang pembaca memang ingin tahu lebih lanjut. Anchor tanpa kalimat alami = tidak dipasang. Artikel pilar dan cluster saling terhubung sesuai strukturnya; angka yang disebut di artikel tertaut ke artikel statistik yang relevan bila artikel itu ada.
- **Tautan layanan selalu ke halaman layanan yang relevan — tidak pernah ke /services/.** Target dipilih dari topik artikel + minat pembaca; bila tidak ada halaman layanan yang relevan, tautan layanan JANGAN dipaksakan.
- **Tanpa tautan antar-situs PBN** (kecuali diputuskan pemilik) dan tanpa tautan ke situs uang tanpa keputusan pemilik.
- **Tidak ada tautan internal yang menunjuk ke alamat versi HP (`?m=1`).**
- **Tidak ada penanda mentah yang terlihat di halaman**, misalnya `[INTERNAL LINK:` — penanda yang belum diganti tautan adalah temuan.
- **Tautan otomatis dicatat, bukan dihitung sebagai temuan.** Tautan otomatis Internal Link Juicer (mis. di dalam figcaption) adalah perilaku alat, bukan kesalahan penulis — dicatat sebagai catatan ringan.
- **Tautan penutup ke statistik.** Sesudah artikel statistik terbit, keempat berita pasangannya mendapat satu tautan penutup ke statistik — tanpa gate ulang selama hanya itu yang berubah.

### 2.4 Gambar

- **Gambar utama tampil dan relevan.** Featured image tampil di live (bukan placeholder, bukan 404), relevan dengan topik (bukan generik), dan sesuai standar situs (Garuda: sinematik AI hitam-kuning via Gemini; situs lain: dibuat di sini). Gambar utama tidak diganti tanpa alasan.
- **Media byte-identik + dilihat.** Setiap media di live cocok md5-nya dengan paket, DAN sudah dilihat checker (bukan hanya cocok md5). Media yang hanya cocok md5 tapi belum dilihat = belum terverifikasi.
- **Gambar mengikuti lebar konten.** Setiap gambar: `max-width: 100%` dan `height: auto`. Tidak ada gambar yang lebih lebar dari layarnya. Gambar pertama yang menentukan tampilan awal dimuat segera (eager); gambar di bawah layar memakai lazy load. Gambar pilar atau gambar utama adalah satu-satunya gambar eager dengan prioritas tinggi; gambar lain lazy load.
- **Rasio aspek tetap.** Setiap gambar punya lebar dan tinggi atau rasio aspek yang tetap, supaya halaman tidak bergeser saat gambar dimuat (bagian dari syarat CLS di §2.12).
- **Alt unik dan deskriptif.** Setiap gambar punya alt yang deskriptif dan unik; alt kosong pada gambar utama adalah catatan yang wajib dilaporkan.
- **Caption: maks 2 kalimat isi, maks 25 kata.** Baris sumber/kredit ("Sumber foto: …") adalah LABEL, bukan kalimat — tidak dihitung ke batas 2 kalimat/25 kata. Bila sumber dilipat ke dalam kalimat dan totalnya masih ≤25 kata, tetap lipat. Verifikasi paket mencatatnya sebagai "2 kalimat isi + 1 baris sumber".
- **Tanpa baris kredit AI.** Label "Ilustrasi AI" / "Gambar utama: Ilustrasi AI." / "Main image: AI illustration." tidak dipakai di artikel baru (keputusan 25 Nov 2026); artikel terbit yang sudah lolos gate tidak diedit massal.
- **WebP.** Semua gambar baru WAJIB WebP (lossy ~80, target <100 KB/berkas; logo/ikon/transparan WAJIB lossless). JPG dilarang untuk logo transparan. Pengecualian tunggal: postingan Google Business wajib JPG.
- **Dimensi tampil.** Gambar diperkecil ke dimensi tampil; nama berkas deskriptif. Varian ukuran (-WxH) diperiksa dengan URL persis yang dirujuk halaman — varian bisa 404 walau berkas dasarnya 200.
- **Klaim "-1" diverifikasi.** Klaim bahwa berkas mendapat "-1" "karena sudah ada" WAJIB diverifikasi via pencarian media library + status URL nama bersih sebelum ditulis sebagai pengungkapan.
- **Teks di dalam gambar dan infografik terbaca di HP tanpa diperbesar (zoom).**
- **Tangkapan layar sebagai bukti.** Setiap klaim penting yang butuh bukti punya tangkapan layar (screenshot sumber) yang tampil dan terbaca di HP.
- **Video dan embed lain tidak meluber**, tidak tertutup elemen lain, dan bisa diputar dari halaman artikel.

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

- **Judul H1 ≤ 60 karakter** (angka + kata kunci fokus + power word, maks 1–2 power word); angka di judul = jumlah butir di badan; tahun di judul hanya bila isi benar-benar diperbarui. Aturan §5.5 berlaku untuk H1 di situs PBN (WordPress maupun Blogger): H1 61–65 = peringatan, H1 >65 = temuan. Untuk Garuda Website, §5.5 tidak mengikat — panjang judul diadjudikasi di gate draf, dan gate paket/live hanya memverifikasi H1 sama persis dengan judul yang lolos gate; judul yang berubah sesudah gate dinilai ulang. Judul posting WordPress = H1; judul SEO hanya mengisi `<title>` — judul SEO yang pendek tidak menyelamatkan H1 yang panjang. Resep: pakai judul SEO yang sudah ada.
- **Meta 145–160 karakter, verbatim dengan draf.** Judul SEO, meta, dan excerpt dibandingkan kata per kata dengan draf yang lolos gate.
- **Excerpt = meta description persis.** Excerpt WordPress WAJIB diisi persis dengan meta description — excerpt tampil sebagai subtitle di bawah judul DAN sebagai deskripsi item di RSS. Excerpt otomatis ("Ilustrasi AI" + kalimat pembuka), kalimat artikel lama, atau kalimat badan = temuan wajib. Blogspot: Search Description = potongan setia meta, maks 150 karakter.
- **H1 satu saja, unik, memuat kata kunci.** URL = kata kunci fokus: pendek, huruf kecil, tanda hubung.
- **Kategori/label benar.** WordPress: tepat 1 kategori bentuk yang benar (Guide/Tips/News/Statistics atau Panduan/Tips/Berita/Statistik); berita memakai kategori News + skema NewsArticle saja. Blogger: label = bentuk artikel (Guide/Tips/News/Statistics).
- **Tanggal terbit tidak berubah oleh perbaikan.** Perbaikan live mengubah tanggal modifikasi, bukan tanggal terbit. Penulis sesuai aturan situs (artikel abadi Garuda = Admin; berita = penulis berita). Klaim "tanpa tahun terbit" WAJIB didukung pengecekan JSON-LD (datePublished/dateModified) DAN byline terlihat di halaman mentah (curl) — ekstrak teks yang dibersihkan bisa menghilangkan keduanya. Bila tahun ada di metadata, label memakai tahun itu.

### 2.8 Skema (schema)

- **Satu node per jenis.** Setiap halaman punya tepat satu node BlogPosting/NewsArticle — periksa postmeta berawalan `rank_math_schema_` bila ditemukan node ganda: baris cadangan (mis. `rank_math_schema_BlogPosting_bak_…`) ikut dirender Rank Math sebagai node kedua. Kunci cadangan WAJIB tanpa awalan itu.
- **FAQPage hanya di dalam JSON-LD.** Skema FAQPage diperiksa di dalam blok JSON-LD saja — jangan pernah mencari di teks halaman.
- **Skema cocok dengan isi.** NewsArticle hanya untuk berita (kategori News); BlogPosting untuk artikel abadi. Tanggal, penulis, dan URL di skema cocok dengan live.

### 2.9 Layout umum — tidak ada yang meluber

- **Tidak ada scroll menyamping (horizontal overflow)** di 360px maupun di desktop.
- **Tidak ada elemen yang melewati tepi kanan atau kiri layar:** teks, kartu, tombol, embed, iklan, dan blok kutipan semua di dalam lebar layar.
- **Lebar konten konsisten** dari atas sampai bawah artikel; tidak ada bagian yang tiba-tiba lebih lebar dari bagian lain.
- **Jarak antar paragraf, antar blok, dan antara gambar dengan teks di sekitarnya konsisten** dan tidak menempel. Ukuran dan jarak baris teks nyaman dibaca di 360px; tidak ada teks yang menempel pada gambar, tabel, atau tepi layar.
- **Bagian paling bawah artikel** — penutup, daftar Baca Selengkapnya, dan Referensi — tampil lengkap dan tidak tertutup bar navigasi bawah atau elemen melayang.
- Cara memeriksa: gulir artikel dari atas sampai bawah secara perlahan di 360px. Setiap elemen yang harus digeser menyamping untuk dibaca, atau yang tepi kanannya hilang, adalah temuan.

### 2.10 Menu, header, drawer, dan bar bawah HP

- **Menu desktop tampil horizontal di header, dan isinya sama persis dengan menu HP.**
- **Tombol hamburger di HP benar-benar bekerja:** membuka drawer geser, dan drawer bisa ditutup lewat tombol tutup, area gelap di belakangnya (backdrop), dan tombol Esc bila tersedia.
- **Drawer HP dikunci setinggi layar** (`max-height: 100vh / 100dvh`); isi yang panjang digulir di dalam drawer, dan halaman di belakangnya terkunci, tidak ikut bergeser atau meluber ke bawah.
- **Privacy Policy, Terms of Use, dan ikon media sosial berada menempel di dasar drawer**, dan juga ada di baris terbawah footer.
- **Di Blogger, menu hanya diubah lewat Tema > Edit HTML** bila isinya memang didefinisikan di kode tema — bukan dipaksakan lewat Layout.
- **Bar navigasi bawah HP ala Median UI** — Home, Search, Menu, Dark, Share — menempel di bawah layar, bekerja semua tombolnya, dan tidak menutupi paragraf terakhir, tabel, atau tombol di artikel.
- **Kolom cari membuka dan berfungsi; mode gelap (Dark) mengubah tampilan** tanpa membuat teks tidak terbaca.

### 2.11 Daftar isi

- **Posisi dan perilaku daftar isi mengikuti konsep yang disetujui:** tidak tampil terbuka di awal artikel, tersembunyi seperti di Median UI, dan baru muncul saat pembaca membukanya.
- **Membuka dan menutup daftar isi tidak menggeser isi artikel secara kasar** dan tidak menutupi teks.
- **Semua subjudul yang seharusnya masuk daftar isi benar-benar muncul di dalamnya** — tidak ada yang terlewat dan tidak ada entri hantu.

### 2.12 Kecepatan dan Core Web Vitals

Homepage dan artikel wajib fast loading dan lolos Core Web Vitals. Target yang dipakai tim checker:

| Ukuran | Target lolos |
| --- | ---: |
| LCP (Largest Contentful Paint) | ≤ 2,5 detik |
| INP (Interaction to Next Paint) | ≤ 200 ms |
| CLS (Cumulative Layout Shift) | ≤ 0,1 |

- **Gambar pilar atau gambar utama adalah satu-satunya gambar eager dengan prioritas tinggi; gambar lain lazy load.**
- **Tidak ada pergeseran layout** saat gambar, infografik, atau embed dimuat.
- **Tidak ada plugin, builder, atau skrip berat yang ditambahkan hanya untuk satu bagian tampilan.** Untuk konsep WordPress Pezmp3: cukup blok Gutenberg bawaan, tanpa Elementor.
- **Sisa elemen demo tema yang tidak dipakai** — slider, kotak iklan contoh, dan sejenisnya — dihapus, bukan hanya disembunyikan.
- **Halaman terasa lambat pada kunjungan pertama sesudah purge cache dicatat apa adanya;** kecepatan tidak dinyatakan lolos hanya dari kunjungan kedua yang sudah hangat cache-nya.

### 2.13 SEO di halaman live

- **Meta description tampil persis seperti yang disetujui, dan sama dengan excerpt** (lihat §2.7).
- **Alamat kanonis menunjuk ke URL bersih artikel itu sendiri, termasuk saat halaman dibuka dari HP.**
- **Schema sesuai jenis artikel:** artikel berita memakai NewsArticle dan kategori News; FAQPage hanya dinyatakan lolos bila benar-benar ada di dalam blok JSON-LD halaman, bukan karena kata "FAQ" ditemukan di teks halaman.
- **Judul artikel di homepage dan di daftar kategori adalah tautan langsung ke artikelnya**, bukan teks biasa.
- **Di homepage konsep pilar:** artikel pilar tertaut dari homepage, baris kategori tanpa thumbnail tetap memakai judul sebagai tautan teks, dan cuplikan dibatasi satu baris agar isi artikel tidak terduplikasi di homepage.
- **Thumbnail kartu pendamping memakai ukuran kecil yang disetujui** — 104px di desktop dan 76px di HP pada mockup Pezmp3 — bukan ukuran besar bawaan tema.

## 3. Tugas penyempurnaan — cara memperbaiki

### 3.1 Alur kerja tim checker live

1. **Terima pemicu.** Artikel terbit, artikel refresh selesai, laporan pemilik masuk, atau satu temuan ditemukan di sebuah batch.
2. **Buka halaman live.** Muat versi cache-busted di 360px lebih dulu, lalu desktop. Gulir penuh dari atas ke bawah.
3. **Jalankan check berurutan.** Ikuti §2 tanpa melompat. Catat setiap temuan dengan judul artikel, bagian standar yang dilanggar, dan tangkapan layar pada lebar yang bermasalah.
4. **Klasifikasikan temuan.** Temuan wajib adalah semua kegagalan di §2.1–2.4, tautan mati, daftar isi rusak, dan menu tidak bekerja. Temuan ringan adalah hal yang tidak menghalangi membaca, misalnya alt kosong — tetap dicatat dan tetap dilaporkan.
5. **Perbaiki langsung.** Temuan tampilan diperbaiki pada saat itu juga mengikuti perbaikan baku di bagiannya. Lihat batas perbaikan di §3.5.
6. **Verifikasi ulang dari live.** Sesudah perbaikan, muat ulang halaman live cache-busted dan ulangi butir yang gagal, ditambah check meluber di sekitarnya. "Sudah disimpan di editor" bukan verifikasi.
7. **Sapu batch-nya.** Bila pola rusaknya bisa terjadi di artikel lain satu batch — tabel lebar, gambar lebar, caption, excerpt — periksa dan perbaiki seluruh batch sebelum melapor.
8. **Lapor.** Kirim laporan dengan format §5. Artikel yang belum terverifikasi ulang tidak dilaporkan sebagai selesai.

### 3.2 Aturan umum perbaikan

1. **Diff-only, seminimal mungkin.** Perbaikan mengubah hanya yang diperintahkan QC/checker — tanpa mengubah kata, angka, atau isi lain. Setiap perubahan dicatat (apa, di mana, md5 sebelum/sesudah).
2. **Perbaiki live + selaraskan draf.** Draf di disk diselaraskan dengan live sesudah perbaikan, supaya draf dan live tidak menyimpang. Backup pra-perbaikan disimpan (`.bak-pre-…`).
3. **Verifikasi induk dari REST segar.** Sesudah perbaikan, induk memverifikasi ulang dari REST segar (isi, excerpt, media, tautan) sebelum perbaikan dilaporkan selesai.
4. **Jangan simpan ulang via wp-admin sesudah ubah lewat WP-CLI/SQL.** Editor blok maupun Quick Edit memuat objek basi dan bisa menimpa excerpt/content yang baru diubah (preseden: excerpt LENGTH 152 → 0). Invalidasi yang aman = update REST tertarget yang hanya mengirim field yang diubah, atau aksi wp-admin yang tidak menyimpan post sama sekali.
5. **Jangan ulangi rute yang tertutup.** Flush cache objek via skrip PHP tertutup pengaman sistem — jangan coba lagi lewat rute itu atau parafrasenya.

### 3.3 Perbaikan yang TIDAK perlu gate ulang

- Satu tautan penutup ke statistik yang ditambahkan tanpa mengubah isi lain.
- Perbaikan tampilan pasca-gate atas perintah pemilik (mis. grid motion 1 kolom di HP, posisi kotak semat) — perbaiki live + verifikasi induk dari REST segar, tanpa re-gate.
- Penambahan satu pertanyaan FAQ (bukan aturan wajib di Blogger) selama hanya itu yang berubah.
- Penautan tautan yang tadinya teks polos sesudah artikel tujuan terbit.
- Penambahan satu baris "Nilai tambah" ke CATATAN sebelum paket dibuat.

### 3.4 Perbaikan yang WAJIB light re-gate (diff-only)

- Perubahan isi apa pun di luar butir 3.3: kalimat ditulis ulang, angka diperbaiki, butir ditambah/dihapus, caption ditulis ulang. Light re-gate memakai diff-only: QC memeriksa hanya selisihnya (md5 backup = md5 gate persis, diff tepat seperti yang diklaim).
- Bila light re-gate menemukan temuan baru, perbaiki tepat sesuai resep QC dan minta light re-gate lagi — jangan mengubah hal lain di antaranya.

### 3.5 Batas perbaikan langsung

Checker boleh memperbaiki langsung tanpa menunggu persetujuan baru:

- Membungkus tabel dengan wadah geser dan membatasi lebar gambar, embed, dan blok lebar lain.
- Memperbaiki jarak, perataan, dan elemen yang menempel atau meluber.
- Mengisi excerpt yang salah atau kosong dengan meta description yang sudah disetujui untuk artikel itu.
- Memperbaiki lazy load, rasio aspek, alt yang kosong dari isi gambar yang tampil, dan tautan daftar isi ke heading yang ada.
- Menghapus elemen demo tema yang sudah diputuskan untuk dihapus pada konsep situs itu.

Checker berhenti dan melapor dulu sebelum:

- Mengubah isi, angka, judul, atau kesimpulan artikel.
- Mengubah template, struktur tema, atau widget yang tidak bisa menampung salinan yang ada.
- Memblokir alamat versi HP di robots.txt, menghapusnya dengan skrip, atau memberi noindex — ketiganya dilarang karena memperburuk pengindeksan di Blogger.
- Memindahkan hosting, mengubah DNS, atau melakukan perubahan yang tidak bisa dibatalkan.
- Menyimpan ulang halaman lewat editor sesudah excerpt atau isi diubah lewat jalur lain, sebelum cache terinvalidasi — penyimpanan ulang dari editor bisa menimpa excerpt yang baru diperbaiki.

### 3.6 Prosedur perbaikan untuk kesalahan khas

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
| 17 | Tabel lebar terpotong di kanan HP | Artikel domain (tabel Registrar Info + Registrant Contact), 26 Nov 2026 | Gulir 360px; bungkus overflow-x:auto |
| 18 | Gambar lebar terpotong di kanan HP | Artikel domain (gambar iklan Squarespace Domains), 26 Nov 2026 | Gulir 360px; max-width:100% |

## 5. Laporan checker

Laporan checker memuat, dalam urutan ini, satu laporan per putaran check:

1. **Judul artikel** — ditulis penuh, bukan kode.
2. **Hasil:** Lolos / Lolos sesudah perbaikan / Belum lolos. Verdict QC: LOLOS 0 / TIDAK LOLOS N (dengan N temuan wajib) / catatan ringan (LN).
3. **Diperiksa pada:** HP 360px dan desktop, dari halaman live cache-busted.
4. **Identitas yang diperiksa** — URL live, Post ID, tanggal terbit, md5 draf yang dibandingkan.
5. **Temuan** — tiap temuan: lokasi persis, nilai yang teramati, aturan yang dilanggar (sebutkan bagiannya dalam bahasa manusia, contohnya "tabel Registrar Info terpotong di kanan di HP"), resep perbaikan (kata per kata bila memungkinkan), lengkap dengan tangkapan layar bila temuan itu visual.
6. **Perbaikan yang dilakukan** — apa yang diubah, dan apa yang sengaja tidak diubah.
7. **Verifikasi ulang** — hasil check ulang butir yang gagal, dari halaman live.
8. **Verifikasi yang dilakukan** — checker kanonik, sapuan, hitungan awalan manual, verifikasi referensi/angka, media dilihat, tautan diperiksa — masing-masing dengan hasilnya.
9. **Catatan ringan** — hal yang bukan temuan tapi patut dicatat (mis. CATATAN belum punya "Nilai tambah").
10. **Perubahan yang TIDAK perlu gate ulang** — bila ada, dicatat eksplisit supaya tidak disangka pelanggaran.
11. **Masih menunggu** — daftar hal yang belum selesai atau menunggu keputusan pemilik. Daftar ini wajib ada di setiap laporan status, walaupun isinya "tidak ada".

Laporan yang mengutip kalimat yang tidak ada di live (grep 0×) adalah laporan basi — checker WAJIB memeriksa atas live yang ada di giliran yang sama.

## 6. Checklist checker (satu halaman, bisa dicentang)

- [ ] Akses: URL 200 tanpa ?m=1 di HP; judul persis, H1 1× (PBN: ≤60; 61–65 peringatan, >65 temuan; Garuda: H1 = judul lolos gate verbatim); penulis/tanggal/kategori benar
- [ ] Metadata: meta 145–160 verbatim, excerpt = meta persis, URL = kata kunci, kategori/label benar
- [ ] Isi live = draf lolos gate (unit, heading, kalimat); tidak diawali `<!-- wp:post-content -->`; tidak ada duplikat
- [ ] Paragraf: Garuda — ≤2 kalimat, 20–25 kata, awalan manual 0 di atas 2× (gabung "-nya", Ringkasan = prosa); situs lain — tampilan rapi saja
- [ ] Daftar isi: setiap tautan menunjuk id heading yang ada di HTML mentah; tersembunyi ala Median UI; tidak ada entri hantu
- [ ] Layout: tidak ada scroll menyamping di 360px maupun desktop; bagian bawah tidak tertutup bar bawah
- [ ] Tabel: struktur utuh, caption `Tabel \d+[.:]` dikecualikan dari prosa, angka terverifikasi, dibungkus overflow-x:auto di HP
- [ ] Tautan: semua hidup (hanya 404/410/400/405 = mati); Referensi 0 yatim; jangkar = judul tujuan; layanan → halaman relevan; tanpa penanda mentah
- [ ] Gambar: featured tampil + relevan; media md5 cocok + dilihat; max-width:100%; eager hanya gambar utama, sisanya lazy; alt unik; caption 2 kalimat isi + 1 baris sumber; WebP
- [ ] Motion: tampil + berfungsi; grid 1 kolom ≤640px; kotak semat ada; tanpa `<p>` di dalam motion
- [ ] Infografik: jenis mengikuti pesan; satu pesan per gambar; angka terverifikasi + sumber di grafik; terbaca di HP
- [ ] Menu/drawer: menu desktop = menu HP; hamburger bekerja; drawer terkunci setinggi layar; Privacy/Terms/sosial di dasar drawer dan footer; bar bawah tidak menutupi isi; cari + mode gelap bekerja
- [ ] Skema: 1 node BlogPosting/NewsArticle; FAQPage hanya di JSON-LD; skema cocok dengan isi; tanggal dicek dari JSON-LD + byline
- [ ] SEO live: kanonis URL bersih; judul homepage/kategori = tautan langsung; thumbnail pendamping 104px/76px (Pezmp3)
- [ ] Kecepatan: LCP ≤2,5 dtk, INP ≤200 ms, CLS ≤0,1; tanpa plugin berat untuk satu bagian; elemen demo tidak dipakai dihapus
- [ ] "dibantu AI" 0× di seluruh teks
- [ ] Tanggal terbit tidak berubah oleh perbaikan; penanda TERBIT.md ditulis/diupdate

## 7. Definisi artikel tampil sempurna

Sebuah artikel dinyatakan tampil sempurna bila semua pernyataan ini benar pada saat yang sama:

- Seluruh check wajib di §2 lolos di HP 360px dan di desktop, dari halaman live.
- Tidak ada tabel, gambar, atau elemen lain yang terpotong atau meluber.
- Menu, drawer, daftar isi, cari, dan mode gelap bekerja saat benar-benar diketuk.
- Perbaikan terakhir sudah diverifikasi ulang di live, bukan hanya tersimpan.
- Seluruh batch-nya sudah disapu untuk pola kerusakan yang sama.
- Laporan checker untuk artikel itu sudah dikirim dengan judul artikel dan daftar yang masih menunggu.

Bila satu saja pernyataan di atas belum benar, status artikel itu adalah **belum selesai** — bukan selesai sebagian.

## 8. Riwayat standar ini

- 26 Nov 2026 ~20:57 — v1 R&D. Disusun atas perintah pemilik ("Ada banyak potensi kesalahan setelah artikel live. Saya ingin dibuatkan standar untuk tugas checker dan penyempurnaan." + "Tabel, link, remotion, gambar dan semua unsur artikel"). Sumber: 290+ pelajaran di AGENTS.md (preseden 22–26 Nov 2026), analisis gate-wait, riset peningkatan kualitas PBN (263 laporan QC), dan verdict live gate. Commit GitHub ef2adf0e.
- 26 Nov 2026 ~13:52 — "Standar Check Tampilan Artikel Live" (Tim Checker Live, 192 baris). Disusun atas perintah pemilik yang sama di siang hari; sumber: RAPI DAN PRESISI, aturan paragraf, temuan screenshot pemilik (tabel Registrar Info + gambar Squarespace terpotong). Tidak masuk GitHub.
- 26 Nov 2026 ~21:05 — v2 PENGGABUNGAN (perintah pemilik "Ya, gabungkan jadi satu standar"). Dokumen check tampilan dilipat ke standar R&D sebagai dasar kanonik: ditambah §2.9 layout, §2.10 menu/drawer/bar bawah, §2.11 daftar isi tersembunyi, §2.12 Core Web Vitals, §2.13 SEO live, §3.1 alur kerja 8 langkah, §3.5 batas perbaikan langsung, §7 definisi tampil sempurna; taksonomi +2 baris (tabel dan gambar terpotong, 26 Nov 2026). KONFLIK DISELESAIKAN: hitungan paragraf Garuda hanya untuk Garuda blog. Dokumen check tampilan tidak lagi dipakai sebagai standar terpisah.
- Perubahan berikutnya dicatat di sini dengan tanggal + siapa yang memutuskan.
