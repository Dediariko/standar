# Standar Refresh Artikel Definisi Garuda Blog

**Status: DRAF — 8 Desember 2026. Dibangun atas perintah pemilik ("Saya ingin mendelegasikan pekerjaan refresh artikel definisi di Garuda Blog. Buatkan standar khusus di MD. Sesuai standar yang sudah di bangun."). Menunggu pengesahan pemilik sebelum berlaku sebagai standar baku.**
**Ruang lingkup: artikel definisi blog Garuda Website — artikel "Apa Itu …" / Pedia (219 artikel gelombang definisi) dan definisi lain di /blog/. Berlaku untuk refresh (perbarui isi artikel yang sudah terbit), BUKAN untuk artikel baru dan BUKAN untuk artikel statistik (aturan statistiknya ada di §4.7 — Ringkasan kartu di awal — tetapi edisi tahunan beku dan struktur 5 tabel/5 FAQ statistik TIDAK diatur di sini) atau berita (berita mengikuti kaidah jurnalistik, bukan standar ini).**
**MANDIRI — putusan pemilik 8 Desember 2026 ~13:26 WIB ("Nah itu maksudnya.. Termasuk internal link building dan lainnya"): standar ini BERDIRI SENDIRI. Semua aturan esensial yang dibutuhkan untuk mengerjakan refresh disalin ke dalam berkas ini — pekerja TIDAK PERLU membuka dokumen lain. Tiap salinan diberi stempel sumbernya (dokumen + tanggal + md5) di Lampiran D. Bila dokumen sumber berubah, berkas ini disinkronkan ulang mengikuti Lampiran D — jangan bekerja dari salinan yang stempelnya tertinggal.**
**DITULIS UNTUK AWAM / AI BARU — putusan pemilik 8 Desember 2026 ~13:33 WIB: berkas ini ditulis supaya dipahami seseorang (atau AI) yang belum pernah mengerjakan refresh. Tiap langkah ditulis sebagai perintah yang bisa diikuti tanpa pengalaman sebelumnya (§0.3), dan contoh artikel yang sudah jadi dicantumkan dengan URL live-nya (Lampiran F).**

---

## 0. Kedudukan dan cara membaca

### 0.1 Program yang sedang berjalan

0.1.1 **Program refresh 14 definisi.** Kelompok A (4 artikel) SELESAI dan live: TLD, Video SEO, Mobile First Indexing, Algoritma Google — keempatnya LOLOS 0 gate live QC (Board 822–825, 8 Des 2026 ~01:05 WIB). Kelompok B (6 draf belum dibuat): White Hat SEO (post 35642), Negative SEO (35741), Image SEO (35809), SEO Enterprise (37604), Header Tag (36831), Ads Fatigue (47195) — jadwal G4 28 Des 2026–3 Jan 2027 + G5 4–10 Jan 2027.
0.1.2 Program ini adalah bagian dari gelombang definisi (219 artikel Pedia): tiap artikel punya struktur, pembuka, dan sudut sendiri, dengan motion Penjelajah Data per istilah inti.
0.1.3 Standar ini ditulis supaya pekerjaan refresh itu bisa didelegasikan: satu orang (atau satu pekerja) menerima brief per artikel dan menghasilkan paket yang lolos verifikasi tanpa induk mengulang keputusan yang sama di tiap artikel — dan tanpa membuka dokumen lain.

### 0.2 Cara membaca berkas ini (mandiri)

0.2.1 **Semua yang wajib ditaati ada di sini.** Bila satu aturan hanya dirujuk ke dokumen lain tanpa disalin isinya, itu cacat berkas ini — laporkan ke R&D, jangan menebak isinya.
0.2.2 **Stempel sumber.** Tiap bagian yang disalin dari dokumen lain membawa stempel (dokumen sumber + tanggal + md5) di judul bagiannya atau di Lampiran D. Stempel itu membuktikan salinan ini setara dengan sumbernya pada tanggal itu.
0.2.2a **Istilah.** Bila menemukan istilah yang tidak dikenal, lihat **Lampiran E — Glosarium**. Semua istilah internal yang dipakai berkas ini didefinisikan di sana dengan satu kalimat.
0.2.3 **Aturan konflik:** bila dua aturan di berkas ini bertentangan untuk satu kasus refresh, yang dipakai adalah putusan pemilik yang paling baru — dan pertentangan itu dicatat di sini (bukan disembunyikan). Pertentangan tanggal terbit (skill refresh vs preseden Kelompok A) sudah diputus pemilik 8 Des 2026 ~13:13 WIB — lihat §2.2.
0.2.4 **Sinkronisasi.** Bila satu dokumen sumber berubah sesudah stempel di Lampiran D, R&D menyalin perubahan itu ke sini dan memperbarui stempelnya. Pekerja tidak menyalin sendiri dari sumber — ia bekerja dari berkas ini dan melaporkan bila menemukan aturan yang terasa tertinggal.

### 0.3 Cara memakai standar ini bila Anda baru pertama kali mengerjakan refresh

0.3.1 Berkas ini ditulis untuk seseorang (atau AI) yang belum pernah mengerjakan refresh. Anda tidak perlu pengalaman sebelumnya — ikuti langkah 1–10 di bawah ini sesuai urutan. Tiap langkah menunjuk ke bagian yang menjelaskan detailnya. Jangan melompati langkah.
0.3.2 **Langkah 1 — Baca brief Anda (Lampiran A).** Brief memberi tahu artikel mana yang dikerjakan (judul, slug, post ID, URL live), kenapa di-refresh, dan verdict yang dituju. Bila tidak ada brief, minta dulu — jangan mulai tanpa brief.
0.3.3 **Langkah 2 — Ambil isi live artikel itu.** Isi live adalah teks artikel yang sedang tampil di situs (bukan draf lama di komputer). Ambil lewat REST: `GET .../wp-json/wp/v2/posts/<ID>?context=edit`, simpan sebagai `content.raw`. Inilah baseline — cadangan sebelum Anda mengubah apa pun (§7.1). Simpan cadangan di `~/workspace/tmp-verif/`, bukan `/tmp`.
0.3.4 **Langkah 3 — Buat peta (§3.2, Lampiran C).** Cari 3–5 artikel teratas di Google untuk kata kunci artikel ini. Catat semua subtopik dan pertanyaan yang mereka jawab ke berkas `peta-cakupan-<slug>.md`. Peta ini yang menentukan apa yang harus ada di artikel baru.
0.3.5 **Langkah 4 — Tulis satu kalimat pembeda (§3.3).** Satu hal yang tidak dimiliki satu pun artikel di peta Anda. Tulis di brief SEBELUM menulis badan. Bila tidak ada, artikel belum bisa disebut komprehensif.
0.3.6 **Langkah 5 — Tulis draf (§4).** Ikuti struktur artikel itu sendiri; perbaiki yang kedaluwarsa atau salah; tambahkan yang kurang menurut peta. Aturan paling penting: paragraf maks 2 kalimat; tiap kalimat maks 25 kata; awalan yang sama maks 2×. Bila ragu, baca contoh artikel di Lampiran F — lihat bagaimana artikel jadi itu ditulis.
0.3.7 **Langkah 6 — Buat media (§5).** Gambar utama diganti (kuning Garuda); media lama dipertahankan. Ilustrasi dulu; tangkapan layar hanya bila membuktikan sesuatu yang ilustrasi tidak bisa. WebP di bawah 102.400 byte; jejak AI 0.
0.3.8 **Langkah 7 — Jalankan 5 alat verifikasi (§7.2) sesuai urutan:** paragraph checker → checker kanonik → penghitung awalan → package verifier → cek graf. Semuanya harus LOLOS 0 (artinya: 0 temuan). Bila satu gagal, perbaiki tulisannya — bukan angkanya.
0.3.9 **Langkah 8 — Pasang lewat SI (§7.3).** Satu artikel per satu waktu, PUT `content.raw`. Jangan buka editor browser untuk artikel yang sama di saat yang sama.
0.3.10 **Langkah 9 — Verifikasi live (§7.4).** Buka URL artikel, periksa dari REST segar: gambar baru tampil, FAQ 5 ada, excerpt sama persis dengan meta, tautan hidup. Tulis TERBIT.md (Lampiran B).
0.3.11 **Langkah 10 — Minta gate live QC (§7.5), lalu cadangkan nomor antrean GSC (§7.6).** Selesai = 5 butir §8.2.1. "Paket siap" BUKAN selesai; "terpasang" BUKAN selesai.
0.3.12 Bila bingung di satu langkah, baca bagian yang ditunjuk — jangan menebak. Bila bagian itu tidak menjawab, tanyakan ke induk, jangan lanjut dengan tebakan.
0.3.13 **Contoh artikel yang sudah jadi — buka dan baca sebelum mulai (Lampiran F).** Melihat hasil akhir yang benar lebih cepat daripada membaca aturan saja.

---

## 1. Apa itu refresh definisi — dan kapan dipicu

### 1.1 Definisi

1.1.1 **Refresh** = memperbarui isi artikel definisi yang sudah terbit supaya definisinya benar, lengkap menurut peta otoritas terbaru, dan tautannya hidup — tanpa mengubah identitas artikel itu (§2).
1.1.2 Refresh BUKAN artikel baru: tidak ada slug baru, tidak ada tanggal terbit baru yang dipaksakan (§2.2), tidak ada judul baru kecuali pemilik memerintahkan per artikel.
1.1.3 Refresh BUKAN rewrite total: kalimat yang masih benar dan masih lolos checker dipertahankan; yang ditulis ulang hanya yang kedaluwarsa, salah, tidak lengkap menurut peta, atau melanggar standar yang berlaku kini. Penulisan ulang sungguhan — bukan mengacak kata.

### 1.2 Pemicu — refresh dikerjakan bila satu atau lebih terpenuhi

1.2.1 **Angka/fakta kedaluwarsa:** ada angka, tanggal, versi, atau klaim yang sumber primernya sudah memperbarui (mis. persentase lolos, data tahun berjalan, fitur yang berubah).
1.2.2 **Celah cakupan:** peta otoritas terbaru (§3.2) menunjukkan subtopik atau pertanyaan yang tidak dijawab artikel ini, dan artikel itu dinilai BELUM LENGKAP atau LENGKAP (§3.6).
1.2.3 **Tautan mati/putus:** ada tautan keluar atau Referensi yang mati, atau artikel ini kehilangan inbound (temuan cek graf / audit).
1.2.4 **Perintah pemilik atau antrean program:** artikel masuk daftar refresh program (seperti 14 definisi §0.1.1) atau pemilik memerintahkan langsung.
1.2.5 **Bukan pemicu:** artikel hanya "sudah lama" tanpa satu pun butir di atas; keinginan mengganti gaya semata; satu temuan QC ringan yang penyelesaiannya adalah perbaikan (bukan refresh) — perbaikan memakai light re-gate, bukan paket refresh.

### 1.3 Yang BUKAN refresh — jangan kerjakan sebagai refresh

1.3.1 **Enrichment komprehensif** (menaikkan LENGKAP → KOMPREHENSIF dengan pembeda + visual + dataset penuh) adalah pekerjaan sendiri dengan verdict §3.6 — boleh digabung dalam satu paket refresh bila brief memerintahkannya, tetapi verdictnya ditulis terpisah.
1.3.2 **Perbaikan gate/QC** (satu temuan, satu save) bukan refresh — jalurnya light re-gate diff-only.
1.3.3 **Pindah Ringkasan / restruktur** bukan refresh — bila artikel butuh pindah Ringkasan, itu pekerjaan terpisah yang dicatat di brief, bukan disisipkan diam-diam ke paket refresh.

### 1.4 Tingkat — hanya Refresh Mendalam

1.4.1 **Hanya ada satu tingkat: Refresh Mendalam.** Setiap refresh definisi wajib memenuhi standar komprehensif penuh: peta otoritas 100% (§3.2), ≥1 pembeda sah (§3.3), daftar periksa 9 butir (§3.4), dan bar kejujuran (§3.5) — verdict KOMPREHENSIF atau LENGKAP (§3.6).
1.4.2 **Tidak ada tingkat ringan.** Refresh yang dipicu hal kecil (satu angka kedaluwarsa, satu tautan mati) tetap wajib lewat peta + pembeda. Bila peta menunjukkan artikel itu belum lengkap, celahnya ditutup dalam paket yang sama — bukan ditunda ke "nanti".
1.4.3 **Putusan pemilik 8 Des 2026 ~13:15 WIB: "Refresh mendalam".**

---

## 2. Yang TIDAK BOLEH berubah — dan urutan keyword → judul → slug

### 2.1 Identitas artikel

2.1.1 **Slug TETAP.** Slug artikel terbit tidak pernah diubah hanya untuk memenuhi standar keyword (aturan baku pemilik 28 Nov 2026). Pengecualian hanya atas putusan pemilik per artikel.
2.1.2 **Judul SEO TETAP**, kecuali pemilik memerintahkan perubahan per artikel. H1 harus sama persis dengan judul SEO (aturan pemilik 5 Des 2026 ~11:30).
2.1.3 **Penulis TETAP.** Penulis artikel dipertahankan (preseden: Dinda Riko dipertahankan di refresh Buyer Persona; aturan baku "setiap artikel yang diperbarui kini mengganti gambar utamanya, sambil mempertahankan penulis sebelumnya").
2.1.4 **Kategori TETAP**, kecuali brief memerintahkan perubahan dan pemilik menyetujuinya.

### 2.2 Tanggal terbit — dibuat bervariasi, tidak mengikat

2.2.1 **Aturan: tanggal terbit refresh dibuat BERVARIASI.** Tidak dipatok satu pola untuk semua artikel. Pilihan yang sah per artikel/batch:
  - (a) **Tetap** seperti tanggal asli (preseden Kelompok A, 8 Des 2026: Video SEO terbit 2025-06-28 TETAP; TLD 2025-05-14 TETAP);
  - (b) **Hari pasang** (tanggal instalasi);
  - (c) **Disebar mundur 1–14 hari** dari hari pasang, mengikuti pola backdate artikel baru — tidak ada dua artikel satu situs di hari yang sama.
2.2.2 **Tidak mengikat.** Variasi ini anjuran, bukan syarat lolos. Verifier dan QC TIDAK BOLEH menggagalkan paket hanya karena tanggalnya tetap atau hari pasang. Yang mengikat hanya dua hal: tanggal tidak boleh dimajukan ke masa depan, dan tanggal yang dipakai dicatat di brief + TERBIT.
2.2.3 Alasan variasi: supaya tanggal terbit artikel refresh tidak menumpuk di satu hari dan tidak membentuk pola yang sama di semua artikel — arsip blog tetap tampak wajar.
2.2.4 **Putusan pemilik 8 Des 2026 ~13:13 WIB: "Tanggal terbit buat variasi... Namun, tidak mengikat."** Putusan ini menyelesaikan pertentangan lama antara skill refresh umum (tanggal = tanggal terbaru) dan preseden Kelompok A (tanggal tetap) — keduanya kini adalah pilihan sah di bawah §2.2.1, bukan aturan yang saling bertentangan.

### 2.3 Urutan keyword → judul SEO → slug — disalin dari Standar Urutan Keyword v2.0 (BERLAKU 3 Des 2026, md5 `2de0d88c`)

2.3.1 **Urutan tiga langkah, tidak boleh dibalik: focus keyword dulu, baru judul SEO, baru URL.** Untuk refresh, keyword artikel sudah ditetapkan di artikel lamanya — pekerja TIDAK menetapkan keyword baru. Yang diperiksa: apakah judul, pembuka, slug, alt, dan meta artikel itu masih memuat keyword-nya verbatim; bila ada yang tidak, refresh memperbaikinya (kecuali slug — §2.1.1).
2.3.1a **Data-riset wajib memuat catatan format SERP 10 besar** untuk keyword itu (mulai U10): format apa yang mendominasi (panduan langkah? daftar? apa yang ditanyakan? judul mereka?) — bukan sekadar verifikasi angka di sumber primer. Catatan ini ditulis di peta (§3.2).
2.3.2 **Satu artikel, satu focus keyword**, didukung kata kunci turunan yang terkait erat. JANGAN PERNAH mengarang keyword dari kata-kata judul. Preseden salah: "warga Indonesia masih offline" pernah diusulkan menggantikan "pengguna internet Indonesia" hanya karena frasa itu ada di judul — TIDAK ADA yang mencari frasa itu.
2.3.3 **Keyword TETAP — tidak pernah diubah agar cocok judul.** Keyword ditentukan DI AWAL, termasuk judul. Judul DITURUNKAN dari keyword; bila judul tidak memuat keyword, yang diubah adalah JUDUL, bukan keyword. (Untuk artikel live, perubahan judul perlu keputusan pemilik per artikel — §2.3.6.)
2.3.4 **Penempatan wajib keyword** (diukur dengan grep atas draf di disk — huruf kecil, frasa persis):

| Posisi | Aturan |
|---|---|
| Judul SEO | Verbatim, ≤60 karakter (§2.3.5) |
| Paragraf pembuka | Wajib — ditegakkan QC sejak gate U7 (temuan F3) |
| Slug | = keyword bentuk slug (§2.3.7) |
| Alt gambar | Di alt gambar utama; diperiksa saat paket instal dibuat |
| Meta description | Verbatim, 140–160 karakter (§2.3.6) |

2.3.5 **H2 TIDAK wajib memuat keyword.** Dicatat faktual: 0 H2 memuat keyword di satu pun dari 11 draf program data-driven (28 Nov 2026).
2.3.6 **Judul SEO — 4 unsur bila relevan, jangan memaksakan** (putusan pemilik 3 Des 2026 ~02:08). Judul WAJIB memuat focus keyword verbatim, ≤60 karakter, bombastis-formal. Empat unsur: (1) ANGKA — jumlah butir/cara/langkah isi (angka judul = jumlah butir isi); (2) POWER WORD — kata pemikat/manfaat (Proven, Fast, Complete, Ultimate, Best, Easy, Praktis); (3) FOCUS KEYWORD verbatim; (4) JANJI — hasil/manfaat yang dijanjikan ke pembaca. Bila satu unsur — terutama JANJI atau power word — tidak cocok dengan isi/topik dan memaksakannya akan mengubah fakta atau terdengar dipaksakan, unsur itu BOLEH tidak dipakai: judul 3 unsur yang jujur lebih baik daripada 4 unsur yang dipaksakan. Gate TIDAK menggagalkan judul semata-mata karena satu unsur tidak relevan, selama keyword verbatim + ≤60 karakter terpenuhi.
2.3.7 **Meta description 140–160 karakter, 1–2 kalimat, memuat keyword verbatim.** Excerpt = meta description persis di setiap instalasi (§2.4).
2.3.8 **Slug = focus keyword dalam bentuk slug:** huruf kecil, spasi → tanda hubung (-), tanpa kata tambahan, tanpa angka/tahun. Contoh: "pengguna internet Indonesia" → `pengguna-internet-indonesia`. Slug TIDAK mengikuti judul.
2.3.9 **Judul artikel SUDAH LIVE:** perubahan judul di artikel live berarti perubahan URL + redirect + gate ulang — jangan diputuskan sendiri, perlu keputusan pemilik. Bila gate draf atas artikel itu sudah diminta dan verdict menunggu, JANGAN ubah judul sekarang — perubahan membatalkan gate yang sedang berjalan (preseden U4, 28 Nov 2026).
2.3.10 **Berita dikecualikan** dari seluruh standar keyword ini (putusan pemilik 3 Des 2026 ~02:07: "Berita tidak dalam standar SEO") — dicatat di sini hanya supaya pekerja tidak menerapkannya ke berita; refresh definisi bukan berita, jadi §2.3 berlaku penuh.

### 2.4 Excerpt dan meta

2.4.1 **Excerpt = meta description persis** pada setiap instalasi (aturan baku 23 Nov 2026). Bila meta diperbaiki dalam refresh, excerpt ikut diperbaiki ke kalimat yang sama persis.
2.4.2 Meta description wajib memuat focus keyword verbatim, 140–160 karakter (§2.3.7). Bila meta lama tidak memuat keyword verbatim, refresh memperbaikinya — dan excerpt mengikutinya.

---

## 3. Pra-refresh dan uji komprehensif — disalin dari Standar Definisi Komprehensif (BERLAKU 5 Des 2026, md5 `a522d426`)

### 3.1 Verifikasi premis — sebelum satu kalimat ditulis

3.1.1 **Cek premis ~10 menit per artikel** (skill refresh Garuda): periksa dari sumber resmi apakah premis artikel masih benar — merek masih menawarkan yang diklaim, harga/ketentuan masih berlaku, istilah masih dipakai dengan arti yang sama.
3.1.2 Bila premis salah, artikel **di-reframe** (bukan dipaksakan): judul dan slug tetap kecuali pemilik memerintahkan perubahan; angka/ketentuan tanpa sumber resmi **dihapus**, bukan diganti dengan angka lain yang juga tak bersumber.
3.1.3 Konflik antar sumber dilaporkan dan sumber resmi yang dipakai sampai pemilik memutuskan lain. Jangan menulis klaim yang belum terverifikasi di sumber primer.

### 3.2 Peta otoritas — wajib, sebelum menulis

3.2.1 SEBELUM satu kalimat badan ditulis, petakan **3–5 halaman otoritas teratas** yang berperingkat untuk focus keyword itu (hasil pencarian live, bukan ingatan).
3.2.2 Untuk tiap otoritas, catat SEMUA yang ia miliki: subtopik (H2/H3), tabel data, visual, alat, dan aset lain. Peta adalah berkas **`peta-cakupan-<slug>.md`** di folder draf artikel (templat di Lampiran C).
3.2.3 Peta ditutup dengan dua angka: **cakupan subtopik** (tercakup/total) dan **cakupan pertanyaan** (terjawab/total, mengikuti §3.4 butir 3.2).
3.2.4 Tanpa berkas peta, draf refresh TIDAK BOLEH disebut "siap" — betapa pun bagus isinya.
3.2.5 **Wikipedia BUKAN patokan komprehensif (koreksi pemilik 10 Des 2026 ~00:27 WIB, "Bukan Wikipedia").** "Lebih lengkap dari Wikipedia" BUKAN definisi komprehensif dan BUKAN kriteria verdict — rumusan itu berasal dari standar Jakarta dan sudah dicabut. Artikel Wikipedia Bahasa Indonesia tentang topik yang sama TIDAK wajib menjadi otoritas di peta (§3.2.1) dan TIDAK wajib tercakup subtopiknya; ia boleh dibaca sebagai salah satu referensi dan boleh ditaut sebagai tautan keluar ke situs otoritas (§9.4.1 standar definisi), tetapi bukan patokan — bukan patokan minimum, bukan patokan komprehensif. Patokan komprehensif adalah halaman otoritas terbaik DUNIA untuk kata kuncinya (§3.2.6) + definisi otoritatif 5 Des 2026: memuat SEMUA yang dimiliki halaman otoritas terbaik, DITAMBAH minimal satu hal yang tidak dimiliki satu pun dari mereka.
3.2.6 **Patokan global — lampaui yang terbaik di dunia (putusan pemilik 9 Des 2026 ~23:15 WIB).** Skala komprehensif bukan Indonesia saja, melainkan global/dunia. Peta otoritas (§3.2.1) WAJIB memuat artikel topik sejenis yang paling lengkap, paling tuntas, dan terbaik dari situs populer dan otoritas tinggi — cari yang terbaik di dunia untuk topik itu. Untuk tiap otoritas global itu, catat SEMUA yang ia miliki (subtopik, tabel data, visual, alat, media — infografis, screenshot, gambar ilustrasi, gambar pendukung, foto asli) lalu cari CELAHNYA: subtopik yang tidak ia bahas, pertanyaan yang tidak ia jawab, media yang tidak ia miliki. Refresh WAJIB MELAMPAUI mereka semua — bukan hanya jumlah teks yang lebih banyak, tetapi juga media pendukung yang lebih lengkap (infografis, screenshot, ilustrasi, foto asli, dan lainnya). Adaptasi dari yang terbaik itu sah — meniru tanpa melampaui tidak.

### 3.3 Pembeda — satu kalimat, sebelum menulis

3.3.1 Artikel refresh WAJIB punya minimal SATU pembeda: satu hal yang tidak dimiliki satu pun halaman otoritas di peta — fakta terverifikasi yang mereka lewatkan; data sendiri (pengukuran, pengamatan, hitungan dari sumber primer); visual yang mereka tidak tawarkan; mitos yang mereka biarkan hidup dan artikel ini meluruskan; atau cakupan pasar/aturan spesifik yang mereka tidak miliki.
3.3.2 Pembeda ditulis dalam SATU kalimat di brief SEBELUM menulis. Sesudah draf selesai, kalimat itu harus terbukti oleh draf yang sudah ada — bila tidak terbukti, artikel belum komprehensif.
3.3.3 Pembeda yang TIDAK sah: klaim tanpa bukti; superlatif ("terbaik", "paling lengkap") tanpa isi yang membuktikannya; hiasan yang tidak menjelaskan apa-apa; dan parafrasa dari butir peta yang sama.

### 3.4 Daftar periksa 9 butir — semua harus lolos

3.4.1 **Subtopik 100%.** Setiap subtopik di peta tercakup. Bukan 90%, bukan "hampir semua".
3.4.2 **Pertanyaan terjawab atau dinyatakan tidak terjawab.** Setiap pertanyaan yang dikumpulkan (SERP top 10 + People Also Ask + forum + dukungan resmi) dijawab di badan atau FAQ — ATAU dinyatakan eksplisit tidak terjawab beserta alasannya (tidak ada sumber; sumber bertentangan dan selisihnya diungkap) di FAQ atau seksi batas. Pertanyaan yang hilang diam-diam = gagal.
3.4.3 **Angka terverifikasi.** Setiap angka disertai sumber bernama + tahun di kalimat yang sama; setiap klaim dari sumber utama punya entri Referensi yang dipakai di badan (0 yatim). Angka tanpa sumber = gagal.
3.4.4 **Satu visual per seksi atau per langkah.** Setiap seksi temuan / langkah / gerakan punya visualnya sendiri — infografik, tabel visual, diagram alir, atau tangkapan — yang dibangun dari angka artikel itu sendiri.
3.4.5 **Data penuh, bukan ringkas.** Bila inti topik adalah dataset acuan (bagan, tabel tarif, jadwal, daftar lengkap), dataset LENGKAP wajib ada. Versi ringkas = GAGAL untuk "komprehensif".
3.4.6 **Versi cetak untuk artikel referensi.** Bila artikel adalah referensi yang pembaca kembali padanya, wajib ada versi yang bisa dicetak — varian latar terang dari visual yang sama, atau berkas cetak yang sama isinya.
3.4.7 **FAQ menutup peta.** FAQ menjawab semua pertanyaan yang dijawab halaman otoritas — DITAMBAH pertanyaan yang mereka hindari atau jawab setengah. FAQ yang hanya mengulang badan = gagal.
3.4.8 **Referensi primer/tepercaya saja.** Referensi hanya sumber primer atau sumber tepercaya yang dipakai di badan; nama sumber tidak dipromosikan di intro, badan, atau caption.
3.4.9 **Celah alat dipadankan.** Setiap ALAT di peta otoritas (kalkulator, pelatih/drill, bagan interaktif, unduhan) dipadankan dengan aset yang bisa dipakai pembaca — di artikel ini, atau di artikel saudara satu klaster yang DITAUT langsung dari badan dan menjawab kebutuhan yang sama. Celah yang dicatat tetapi tidak dipadankan membatasi verdict maksimal LENGKAP.

### 3.5 Bar kejujuran

3.5.1 **Mitos dinamai dan diluruskan.** Bila topik punya mitos yang diyakini pembaca, artikel WAJIB menamai dan meluruskannya dengan angka: apa yang benar, seberapa besar efeknya, di mana batasnya.
3.5.2 **Batas diungkap di tempatnya.** Setiap batas yang memengaruhi klaim terkuat ditulis di paragraf yang sama dengan klaim itu, dan dirangkum di seksi "Apa yang Data Ini Tidak Katakan" — minimal 2 batas terverifikasi, atau pernyataan eksplisit "batas tidak ditemukan".
3.5.3 **Klaim berlebih = GAGAL otomatis.** Satu klaim yang melebih-lebihkan bukti ("tidak terkalahkan", "dijamin menang", "100% aman", angka tanpa sumber yang dilebih-lebihkan) menggagalkan verdict KOMPREHENSIF betapa pun lengkap petanya.

### 3.6 Verdict — dan apa arti "lolos" untuk refresh

3.6.1 Tiga verdict, hanya tiga kata ini yang dipakai:
  - **KOMPREHENSIF** — peta 100% + ≥1 pembeda + daftar periksa 9/9 + bar kejujuran lolos + melampaui artikel global terbaik (§3.2.6: cakupan DAN media) + inventaris klaster + taut silang (§3.7) + kebaruan (§3.8).
  - **LENGKAP** — peta 100% + daftar periksa lolos, TAPI 0 pembeda — atau ada celah alat yang dicatat tetapi tidak dipadankan.
  - **BELUM LENGKAP** — satu pun syarat di atas tidak terpenuhi.
3.6.2 Artikel yang menyamai tetapi tidak MENGALAHKAN peta otoritas adalah LENGKAP — bukan KOMPREHENSIF. Kata "komprehensif" tidak boleh dipakai untuknya di brief, laporan, gate, maupun percakapan dengan pemilik.
3.6.3 **Arti "lolos" untuk refresh (putusan pemilik 8 Des 2026 ~13:15 WIB — "setuju" atas usulan):** refresh hanya memperbaiki **bagian yang disentuh + apa pun yang ia rusak**. Pelanggaran pra-ada (mis. awalan 3× atau kalimat duplikat yang sudah ada sebelum refresh) **dicatat sebagai observasi P3** untuk gate penuh di masa depan — BUKAN penghalang lolos refresh. LOLOS 0 berarti *refresh-nya* lolos, bukan artikelnya bersih. Preseden: QC atas refresh dua artikel statistik 8 Des 2026 (Board 844) — LOLOS 0 dengan 6 pelanggaran awalan pra-ada + 2 kalimat duplikat pra-ada sebagai observasi P3.
3.6.4 Verdict ditulis di brief dan di laporan verifikasi dengan rumus persis §3.6.1. Peta diperbarui bersama draf — peta basi yang tidak memuat tambahan terbaru TIDAK SAH sebagai bukti verdict yang baru.

### 3.7 Pilar, klaster, sub-klaster — inventaris + taut silang (putusan pemilik 9 Des 2026 ~23:24 WIB)

3.7.1 Setiap refresh/pendalaman WAJIB menginventaris pilar, klaster, dan sub-klaster topiknya — artikel payung (pilar), anggota klaster, dan sub-klaster — dicatat di peta (§3.2.2) SEBELUM menulis. Tanpa inventaris, draf TIDAK BOLEH disebut "siap".
3.7.2 Terapkan standar internal link building LANGSUNG (Seni Internal Link Building): kombinasi tautan kontekstual + "Baca juga:" per §9.3; minimal 1 tautan masuk per artikel (Pasal 1.4); tautan ke URL akhir tanpa redirect (Pasal 7.7); istilah definisi → halaman definisi (Pasal 4.8); "Baca juga:" → artikel klaster/pilar (Pasal 4.7).
3.7.3 Semua saling taut silang — pilar ↔ klaster, klaster ↔ klaster yang relevan, sub-klaster → klaster/pilar. Sesudah refresh, tidak ada anggota klaster yang yatim (0 tautan masuk), tidak ada tautan ke diri sendiri, dan tidak ada tautan ke URL yang redirect.
3.7.4 Berlaku juga untuk artikel yang SUDAH di-refresh: pendalaman artikel-artikel itu memuat inventaris + taut silang ini — bukan hanya artikel baru.

### 3.8 Kebaruan — sesuaikan dengan perkembangan terbaru (putusan pemilik 9 Des 2026 ~23:36 WIB)

3.8.1 Setiap refresh/pendalaman WAJIB menyesuaikan artikel dengan perkembangan terbaru — khususnya perkembangan teknologi (fitur baru, perubahan algoritma/platform, data terbaru, praktik yang sudah usang diganti) dan tren terbaru (tren yang sedang berjalan di topik itu).
3.8.2 Ini titik utama refresh: artikel yang diperbarui harus mencerminkan kondisi TERKINI, bukan sekadar merapikan tulisan lama. Data, angka, dan contoh yang sudah kedaluwarsa diganti dengan yang terbaru dan terverifikasi (sumber + tahun).
3.8.3 Bila topiknya tidak punya perkembangan baru sejak versi lama, catat itu di peta (§3.2.2) — jangan mengarang pembaruan.

---

## 4. Isi — struktur, suara, dan penulisan

### 4.1 Struktur artikel definisi

4.1.1 Struktur mengikuti artikel itu sendiri (tiap definisi punya struktur dan sudut sendiri — §0.1.2). Refresh TIDAK menyeragamkan struktur semua definisi ke satu templat. Yang ditambah hanya seksi yang dituntut peta (§3.2); yang dihapus hanya seksi yang premisnya terbukti salah (§3.1).
4.1.2 Unsur yang wajib ada di tiap artikel definisi sesudah refresh:
  - **Definisi langsung di pembuka** — jawaban atas "apa itu X" dalam 1–2 kalimat pertama, tanpa pembuka definisional berpola (§4.12).
  - **Cara kerja / cara pakai** — bagaimana istilah itu bekerja atau dipakai, dengan contoh yang bisa diikuti.
  - **Fakta dan angka terverifikasi** (§4.4) — bukan klaim tanpa sumber.
  - **FAQ — tepat 5 butir** (§4.8), menutup peta (§3.4.7).
  - **Ringkasan — di AKHIR, sebelum Referensi** (§4.9; aturan pemilik 2 Des 2026 ~22:57 untuk artikel non-statistik; statistik mempertahankan Ringkasan kartu di awal — bukan urusan standar ini).
  - **Referensi** — hanya sumber yang dipakai di badan (§4.10).
4.1.3 Satu kalimat tidak pernah dipecah ke dua blok paragraf; tidak ada `<br>` antar kalimat di dalam paragraf (§4.5).
4.1.4 **Dua rezim suara — jangan dicampur** (Format Penulisan v2.1 §1, BERLAKU 29 Nov 2026, md5 `35e31b04`). Artikel definisi memakai **rezim SEO / link building**: persona praktisi blak-blakan, "saya". Artikel data/statistik memakai rezim netral-bersumber — BUKAN rezim artikel definisi. Mencampur keduanya adalah kesalahan format.
4.1.5 **H2 sebagai pertanyaan pengguna bila natural** (aturan pemilik 28 Nov 2026, langkah 8): H2 ditulis sebagai pertanyaan pembaca bila bagiannya memang menjawab pertanyaan itu; H2 data tetap pernyataan — jangan dipaksakan.

### 4.2 Suara Garuda — inventaris gaya yang dipertahankan (Format Penulisan v2.1 §2)

4.2.1 **Definisi pemilik (29 Nov 2026 ~06:31, MENGIKAT, menaungi seluruh §4.2):** "Garuda itu, tegas, lugas dan langsung, berdasarkan pengalaman. Paragraf random. Sebagian satu atau dua kata dalam satu paragraf. Sedikit humor cerdas terkait topik." Uji pertama setiap draf: bila artikel Garuda tidak terasa tegas, lugas, langsung, dan berdasarkan pengalaman — dengan paragraf yang panjangnya acak termasuk yang sangat pendek — gayanya belum dapat, betapa pun benar faktanya.
4.2.2 Penanda gaya (semuanya **tidak boleh diubah** — format baru TIDAK BOLEH menggantinya):
  1. **Pembuka definisi fungsional + "Singkat saja!"** — definisi (apa + gunanya, maks 2 kalimat), disusul klaim pengalaman "saya", lalu satu paragraf yang memadatkan seluruh metode. Tanpa basa-basi ("Di era digital…") dan tanpa definisi ensiklopedis murni.
  2. **Suara "saya" si praktisi** — penulis tampil sebagai orang pertama yang sudah melakukannya; klaim otoritas sekali di awal, lalu dibuktikan detail teknis.
  3. **Sapaan "Anda" + pertanyaan retoris + perintah langsung** — pembaca diajak bicara seperti teman ngobrol. "Anda" sapaan baku; "kamu" hanya di momen paling akrab.
  4. **Tawa khas Indonesia** — "Hoho", "Hohoo" — beberapa kali per artikel, tersebar tidak beraturan, tidak menggantikan fakta.
  5. **Blak-blakan soal risiko, tapi tidak menggurui** — risiko dikatakan di depan dengan kalimat pendek menohok, lalu tutorial tetap diberikan lengkap. Sikap: "ini berisiko, kamu sudah dewasa, ini caranya, ini konsekuensinya." Tanpa klaim "100% aman". **JANGAN JADI POLISI GOOGLE** (revisi pemilik 4 Des 2026): risiko tetap dikatakan blak-blakan, TAPI jangan berkhotbah/melarang soal kebijakan Google — apalagi sambil menjual jasa backlink; jangan mengklaim Google tahu soal pembayaran — Google tidak melihat pembayaran, yang ia nilai polanya; tulis mekanismenya, bukan larangannya.
  6. **Anti-kemapanan: membela bisnis kecil** — pembaca (bisnis kecil) diposisikan melawan raksasa; ditulis sebagai PENDAPAT penulis ("saya berpendapat"), bukan sebagai fakta bersumber — fakta soal Google tetap harus bersumber resmi.
  7. **"Gerbang pertimbangan" sebelum tutorial berisiko/mahal** — satu H2 khusus yang menahan pembaca sebelum bagian cara-membuat. Wajib untuk tutorial berisiko/mahal.
  8. **Angka konkret + contoh bernama di setiap klaim penting** — harga, rasio, persentase, jumlah, tahun, nama tool, nama kasus nyata. Minimal 3 angka konkret per artikel. Angka tanpa sumber dilarang.
  9. **Ritme: kalimat pendek menohok + pengulangan dramatis + elipsis** — kalimat sangat pendek diseling kalimat panjang berliku, lalu jeda elipsis ("…", ".."). **Paragraf 1–2 kata adalah bentuk yang sah dan diharapkan, bukan pelanggaran; panjang paragraf acak (random), bukan simetris.**
  10. **Tesis "layak dikutip" + uji "di hadapan orang Google"** — patokan mutu tautan: apakah ia berani dibuat tepat di hadapan orang Google sendiri.
  11. **Meluruskan kesalahpahaman umum** — satu kesalahpahaman yang benar-benar diyakini pembaca per artikel, dinamai eksplisit, lalu diganti kerangka berjenjang + contoh bernama.
  12. **Drama/pertarungan + bukti dari situs sendiri + contoh buruk vs natural** — klaim peringkat dari situs sendiri harus benar dan bisa diperiksa. Contoh promosi buruk ditampilkan utuh berdampingan dengan versi natural.
  13. **Suara data-driven** (untuk seksi berdata): jawaban dulu, angka bersumber + bertahun, jujur soal batas.
  14. **Struktur + penutup khas** — penutup berjudul keputusan ("Sebelum Memutuskan") berisi sintesis + disclaimer + penenang ("Jangan panik!"), FAQ 5, Referensi otoritas tinggi, CTA komersial HANYA di akhir.
4.2.3 **Perangkat "RANDOM":** gaya, struktur paragraf, dan ritme tidak berpola — perangkat dipakai bergerombol di satu bagian lalu hilang berparagraf-paragraf; dua bagian yang terasa kembar harus diubah salah satunya. Ini bagian dari identitas, bukan kekacauan: **tidak boleh diubah** menjadi penyebaran merata yang rapi.
4.2.4 **Yang membunuh rasa Garuda** (kebalikan yang harus dihindari): pembuka teori panjang ("Di era digital…"), netral di semua hal, klaim tanpa angka/sumber, humor terjadwal merata, ritme simetris, penutup template ("Sebagai kesimpulan…"), CTA di tengah artikel, dan mengganti suara "saya" yang blak-blakan dengan suara formal-netral.

### 4.3 Pembuka

4.3.1 Rezim SEO (penanda §4.2.2 no. 1): definisi fungsional (apa + gunanya, maks 2 kalimat) → klaim pengalaman "saya" → "Singkat saja!" yang memadatkan metode. Tanpa basa-basi, tanpa definisi ensiklopedis murni.
4.3.2 **Pembuka diadaptasi, bukan disalin** (putusan pemilik 5 Des 2026 ~11:36): tiap pembuka diadaptasi dari SATU artikel eksternal bertopik serupa, memakai sumber berbeda per artikel, dan ditulis ulang dengan fakta terverifikasi kita. "Definisi fungsional + klaim pengalaman" hanya satu sudut yang diizinkan, bukan wajib. **Dua artikel dalam satu batch tidak boleh membuka dengan gaya yang sama.**
4.3.3 Pembuka yang semuanya storytelling dilarang. Pembuka definisi ("X adalah…") dilarang sebagai pola (§4.12).
4.3.4 Focus keyword wajib ada di paragraf pembuka (§2.3.4 — ditegakkan QC sejak gate U7, temuan F3).
4.3.5 **Nama topik sekali di pembuka, rujukan jelas** (aturan pemilik 30 Nov 2026 ~03:0x, preseden Domain Authority): jangan mengulang nama topik dengan konstruksi "bernama X" yang sama di paragraf berurutan — sebut istilahnya sekali di pembuka; setiap kalimat harus punya rujukan yang jelas ("Bacaan semacam itu" tanpa pendahulu yang tegas = tidak jelas). Periksa awalan sebelum memilih kata pembuka kalimat baru: awalan yang sudah 2× tidak bisa dipakai lagi.
4.3.6 **Pemeriksaan frasa pembuka di checker kanonik** (diterapkan 30 Nov 2026, disetujui pemilik ~03:35): pembuka = 3 paragraf prosa pertama sebelum H2 pertama. TEMUAN: n-gram 2–3 kata ≥2× di pembuka, focus keyword ≥2× dengan 1× gratis. Berlaku untuk draf baru — termasuk teks pembuka yang ditulis ulang dalam refresh. Artikel yang sudah terbit tidak disentuh kecuali pembukanya ditulis ulang dalam refresh ini.

### 4.4 Penyajian data dan bukti (Format Penulisan v2.1 §5)

4.4.1 **Angka selalu dengan sumber + tahun di kalimat yang sama** — tanpa pengecualian. Sumber disebut sebagai label faktual ("menurut APJII 2026"), bukan sebagai promosi.
4.4.2 **Satu klaim = satu contoh konkret yang terukur.** Setiap klaim penting disertai angka, harga, rasio, atau contoh bernama yang bisa diperiksa pembaca. Klaim tanpa contoh konkret dikembalikan ke drafter.
4.4.3 **Selisih antar-sumber diungkap, bukan disembunyikan.** Bila dua penerbit berbeda atas angka yang sama, selisihnya dilaporkan di badan + Metodologi — selisihnya sendiri bisa jadi temuan.
4.4.4 **Contoh buruk vs natural berdampingan:** contoh promosi yang buruk ditampilkan utuh berdampingan dengan versi naturalnya — pembaca belajar dari kontras, bukan dari larangan abstrak.
4.4.5 **Merek luar hanya lewat Referensi.** Merek/kompetitor di badan TIDAK disebut sebagai bukti kisah sukses. Pengecualian: merek itu sendiri adalah subjek berita, atau nama tool/kasus yang memang bagian dari fakta (mis. kasus bernama sebagai fakta sejarah, bukan sebagai promosi).
4.4.6 **Data dan fakta dari halaman Statistik kita bila ada yang relevan** (perintah pemilik 28 Nov 2026 ~20:03): selama kita punya halaman Statistik yang relevan dengan angka yang dibutuhkan artikel, angka dan fakta itu diambil dari halaman Statistik kita — BUKAN dari sumber luar — dan tautannya mengarah ke halaman Statistik kita. Berlaku untuk SEMUA rezim. Bila TIDAK ada halaman Statistik yang relevan, sumber luar yang terverifikasi tetap dipakai seperti biasa (label nama + tahun di kalimat yang sama).
4.4.7 **Aturan statistik sendiri (pemilik 5 Des 2026 ~11:54):** bila artikel statistik Garuda yang relevan ada, pakai angkanya dan tautkan internal ke sana. Sumber luar terverifikasi (nama + tahun) hanya bila tidak ada artikel statistik sendiri yang relevan.
4.4.8 **Posisi ganda PBN/beli backlink — diputuskan pemilik 28 Nov 2026 ~17:19, BUKAN kontradiksi.** PBN dan beli backlink dilarang (oleh aturan Google) bila orang tidak memahami caranya — KITA melakukannya karena kita memahami caranya. Peringatan di depan bahwa itu melanggar panduan Google, lalu tutorial lengkap, lalu keputusan diserahkan ke pembaca. Artikel lama yang mengajarkan PBN/beli backlink TIDAK dihapus dan TIDAK diubah pendiriannya. Drafter yang menemukan "kontradiksi" ini di artikel lama TIDAK BOLEH "memperbaikinya" — itu posisi yang disengaja.
4.4.9 Jangan menulis klaim yang belum terverifikasi — ketiadaan sumber adalah jawaban yang sah dan ditulis sebagai jawaban ("tidak ditemukan sumber primer untuk angka ini").
4.4.10 Definisi angka dijaga persis di setiap kemunculan (contoh: 240 juta = jangkauan iklan 18 tahun ke atas, BUKAN jumlah pengguna).

### 4.5 Paragraf + kalimat (Format Penulisan v2.1 §6)

4.5.1 **Maks 2 kalimat per paragraf, target 20–25 kata per kalimat, kalimat terpanjang 25 kata.** Satu kalimat tidak pernah dipecah ke dua blok paragraf; tidak ada `<br>` antar kalimat di dalam paragraf.
4.5.2 **Awalan kalimat:** dihitung manual dengan metode gabungan (prosa + jawaban FAQ bersama) — maksimum 2× di prosa, 3× di daftar. Penghitung awalan kanonik dipakai sebagai alat bantu, bukan pengganti hitungan manual. Token pertama utuh dengan tanda baca menempel, kecuali tanda akhir kalimat `.?! "` dikupas.
4.5.3 **Kalimat tanya sebagai transisi — BOLEH, secukupnya.** Satu kalimat tanya per seksi, sebagai judul transisi atau pembuka paragraf. Bukan template — bila setiap H2 diawali pertanyaan, itu pola baru dan harus dipecah (perangkat RANDOM §4.2.3).
4.5.4 **Variasikan awalan di seksi baru.** Perubahan struktur (§4.7) menambah kalimat prosa baru sehingga tekanan awalan naik — variasikan awalan di seksi-seksi baru itu; jangan biarkan semua simpulan tebal atau semua paragraf batas dibuka dengan awalan yang sama.
4.5.5 **Variasikan panjang kalimat:** ritme tidak boleh rata — kalimat pendek menumpuk (burst) lalu kalimat panjang, acak, tidak berpola. Tetap dalam aturan paragraf maks 2 kalimat.

### 4.6 Penutup

4.6.1 Rezim SEO (penanda §4.2.2 no. 14): penutup berjudul keputusan ("Sebelum Memutuskan") berisi sintesis + disclaimer + penenang ("Jangan panik!") + SATU langkah konkret yang bisa dikerjakan pembaca.
4.6.2 **Penutup = implikasi/aksi, bukan ringkasan ulang** (Perubahan 7, Format Penulisan v2.1 §3). Ringkasan ulang di akhir adalah pengulangan — dan pengulangan adalah musuh nilai lebih. Bila penutup hanya mengulang Ringkasan dengan kata berbeda, hapus penutupnya.
4.6.3 CTA komersial HANYA di akhir. Pola promosi jasa di penutup artikel edukasi dilarang (lihat juga §6.1.3).

### 4.7 Tujuh perubahan struktur yang dipakai refresh (Format Penulisan v2.1 §3)

4.7.1 **Ringkasan memuat 3 unsur: jawaban + angka kunci + kenapa penting.** Ketiganya hadir dalam 2–3 kalimat yang sama: (a) jawaban langsung atas pertanyaan artikel, (b) angka kunci dengan label sumber + tahun di kalimat yang sama, (c) kenapa angka itu penting (ketegangan/perbandingan/kejutan). Angka pembuka HARUS angka dari Referensi terverifikasi; Ringkasan tetap maks 3 kalimat, tiap kalimat maks 25 kata.
4.7.2 **Satu temuan = satu grafik + satu kalimat simpulan.** Tiap seksi temuan (H2) ditutup dengan SATU kalimat simpulan tebal (1 kalimat, paragraf sendiri). Kalimat simpulan itu DIHITUNG sebagai prosa (masuk hitungan awalan + batas 25 kata). Simpulan harus menyatakan ARTI temuan (implikasi/perbandingan/kejutan), bukan mengulang angka. Bagan/grafik hanya untuk seksi berdata: H2 tanpa data tabular tidak wajib punya grafik — simpulan tebalnya tetap ada.
4.7.3 **Teks di sekitar grafik MENAF SIRKAN, bukan mengulang angka.** Kalimat badan yang menyertai tabel/grafik/motion WAJIB memuat satu dari: (a) relasi antarangka yang tidak terlihat di grafik (rasio, selisih, perbandingan), (b) koreksi asumsi umum, (c) implikasi angka itu. SATU angka kunci per tabel BOLEH muncul di prosa sebagai jangkar, selama prosa tidak menyalin borongan isi tabel — penyalinan >50% sel tabel kata demi kata tetap dilarang. Angka jangkar harus disertai tafsir di kalimat yang sama atau berikutnya.
4.7.4 **Kejujuran metodologis bergerak maju: "Apa yang Data Ini Tidak Katakan".** Seksi batas WAJIB ada sebelum Metodologi — memuat HANYA batas yang terverifikasi, minimal 2 batas; bila tidak ada batas terverifikasi yang ditemukan, tulis "batas tidak ditemukan" secara eksplisit — jangan mengarang batas; panjang seksi 3–5 paragraf. Batas yang memengaruhi klaim TERKUAT artikel harus disebut di paragraf yang sama dengan klaim itu (bukan hanya di Metodologi).
4.7.5 **Antisipasi keberatan pembaca, lalu jawab dengan data.** Tiap artikel WAJIB mengantisipasi 1–2 keberatan alami pembaca dan menjawabnya dengan data di badan (bukan hanya di FAQ). Keberatan ditulis sebagai kalimat pembaca ("Bukankah…?", "Kalau begitu, berarti…?") lalu dijawab dengan angka + sumber. Jawaban keberatan yang paling kuat BOLEH menjadi salah satu FAQ.
4.7.6 **Temuan negatif dilaporkan, bukan disembunyikan.** Bila data menunjukkan TIDAK ADA perbedaan, TIDAK ADA korelasi, atau selisih yang tidak signifikan, laporkan apa adanya — itu temuan, bukan kegagalan. Jangan memolesnya menjadi klaim ("hampir menang", "nyaris unggul") dan jangan membuangnya diam-diam.
4.7.7 **Penutup = implikasi/aksi** (§4.6.2).
4.7.8 **Yang TIDAK diadopsi** (dicatat supaya pekerja tidak menirunya): studi kasus merek nyata sebagai bukti di badan (aturan internal melarang merek disebut di intro/badan/caption/Metodologi — hanya lewat Referensi); suara orang pertama "I" personal + opini kasar; variasi panjang kalimat ekstrem (kalimat 40+ kata — batas 25 kata tetap); ringkasan temuan mentah bernomor di depan; esai caveats panjang di tengah artikel.

### 4.8 FAQ

4.8.1 Tepat 5 butir FAQ. Jawaban dihitung sebagai prosa untuk hitungan awalan (§4.5.2).
4.8.2 FAQ menutup peta (§3.4.7) — termasuk pertanyaan yang dihindari otoritas.
4.8.3 Skema FAQPage diperiksa di dalam blok JSON-LD saja — jangan pernah mencari teks FAQ di halaman.
4.8.4 Kerangka Metodologi (rangka) boleh dipakai ulang verbatim antar-artikel — ia kelas bukan-temuan dalam sapuan, bukan retensi. Yang harus baru adalah isi Metodologi yang spesifik untuk artikel itu (sumber, angka ditolak, selisih antar-sumber).

### 4.9 Ringkasan

4.9.1 Ringkasan di akhir, sebelum Referensi (§4.1.2). Isinya: jawaban + angka kunci + kenapa penting (§4.7.1) — bukan ringkasan ulang penutup.
4.9.2 Pembuka Ringkasan bervariasi per artikel, tidak diulang dengan pola yang sama.

### 4.10 Referensi

4.10.1 Hanya sumber primer atau tepercaya yang dipakai di badan; 0 entri yatim (tiap entri dipakai di badan).
4.10.2 Referensi ke artikel belum terbit DILARANG. Kata pemilik 2 Des 2026 ~23:28: "Kalau belum live tidak perlu di tulis. Kalau sudah live, tambahkan tautan nya."
4.10.3 Referensi merek luar di Referensi berita berupa teks polos tanpa tautan — untuk artikel definisi, tautan Referensi ke sumber primer mengikuti skill refresh (tiap tautan Referensi diperiksa mengembalikan 200 sebelum terbit).
4.10.4 Satu entri tanpa baris bukti sitasi di CATATAN = peringatan; dua entri atau lebih = gagal (§3.4.8).
4.10.5 Nama sumber tidak dipromosikan di intro, badan, atau caption (§3.4.8).

### 4.11 Larangan + dapur redaksi (Format Penulisan v2.1 §9)

4.11.1 **Larangan baku:** mengacak kata supaya lolos checker; menjadikan lolos checker sebagai fokus/tujuan penulisan (checker adalah alat ukur dan pengaman, bukan tujuan — §0 Format v2.1 butir 1); mengganti suara Garuda dengan suara penulis Inggris; mencampur dua rezim suara dalam satu artikel (§4.1.4); menyebut kisah sukses merek sebagai bukti di badan; menutup artikel dengan ringkasan ulang Ringkasan; "memperbaiki" posisi ganda PBN/beli backlink di artikel lama (§4.4.8); menyalin borongan angka grafik/tabel ke prosa (>50% sel tabel); menyembunyikan temuan negatif (§4.7.6).
4.11.2 **Isi dapur redaksi — 0 di badan artikel** (aturan baku pemilik 2 Des 2026; pelanggaran = TEMUAN dan GAGAL di gate, di semua situs). Definisi: segala kalimat tentang sejarah atau proses editorial situs sendiri. Pembaca tidak perlu tahu dapur redaksi — ia membaca artikel untuk jawabannya, bukan untuk riwayat pembuatannya.
4.11.3 Empat kelas yang dilarang: (1) artikel lama yang keliru; (2) framing refresh/perbaikan ("Artikel ini merupakan refresh dari artikel tahun 2022…"); (3) proses kerja / berkas internal; (4) catatan untuk pembaca tentang proses — segala bentuk "Catatan:", "Catatan jujur:", atau kalimat yang diawali penanda catatan. Label "Catatan jujur:" DIPENSIUNKAN 2 Des 2026.
4.11.4 **Yang BOLEH — bukan dapur redaksi:** pernyataan metodologi yang umum tentang cara angka disumberkan; kejujuran soal batas DATA topik itu sendiri ("Apa yang Data Ini Tidak Katakan", data NIHIL, selisih antar-sumber); kalimat risiko/posisi soal topik — semuanya sebagai prosa biasa, tanpa label catatan, tanpa menyebut proses redaksi.
4.11.5 Bila ada masalah atau kekurangan data, cari solusinya — pembaca tidak perlu tahu tentang proses itu. Koreksi dilakukan diam-diam di badan; daftar perbaikan hanya di CATATAN internal.

### 4.12 Anti-pola — disalin dari Standar Artikel Komprehensif §11 (BERLAKU; md5 berkas sumber `bd7ecbea`)

4.12.1 **Tesis.** Tulisan yang manusiawi dan tulisan yang bernilai berasal dari sumber yang sama: pengalaman dan penilaian penulisnya. Tulisan yang terpola adalah tulisan yang bisa ditulis siapa saja, kapan saja, tentang apa saja — tinggal ganti nama topiknya. Tidak ada jejak orang di dalamnya. Satu kalimat menjadi inti: bila nama penulis dan nama situsnya ditukar, dan artikelnya tetap terasa sama — artikel itu belum manusiawi dan belum bernilai. Standar ini tidak mengukur alat yang dipakai menulis. AI boleh membantu riset, draf, dan hitungan. Yang dinilai adalah teks yang terbit.
4.12.2 **Larangan pola AI — dapat dihitung, 0 toleransi:**
  1. Pembuka definisi ("X adalah…") — 0. Pembuka harus memuat focus keyword dan membawa fakta, adegan, atau pertanyaan yang spesifik.
  2. Pembuka yang berpola sama dengan artikel lain — tiap artikel pembukanya unik dan bervariasi; tidak ada dua pembuka yang berpola sama. Untuk artikel "contoh": satu website untuk satu artikel — tiap pembuka diadaptasi dari SATU website populer yang berperingkat, berbeda untuk tiap artikel.
  3. Penutup template — bukan blok yang sama di semua artikel ("Sebagai kesimpulan…", blok layanan + CTA WhatsApp yang diulang). Tiap penutup beda bentuknya: tips, pertanyaan, pendirian, adegan, gambaran hasil.
  4. Frasa klise — 0 di prosa. Daftar 20 frasa larangan (Audit #1 QC): "di era digital", "penting untuk dicatat", "tidak dapat dipungkiri", "sebagai kesimpulan", "dalam dunia yang terus berkembang", "secara keseluruhan", "sangat penting", "menjadi salah satu", "perlu diingat bahwa", "tidak hanya itu", "dengan demikian", "dalam era modern", "dapat disimpulkan bahwa", "perlu diketahui", "sebagai penutup", "tak heran", "menariknya", "yang perlu diperhatikan", "di era modern", "dalam dunia modern". Pengecualian: "di era digital" 1× di baris tautan wajib ke pilar Bunda Usaha (frasa itu berasal dari judul pilar).
  5. Awalan kalimat berulang — awalan yang sama maks 2× di prosa, maks 3× di butir daftar (§4.5.2).
  6. Kalimat generik — kalimat yang lolos uji pindah artikel (§4.12.3 uji 1) — 0.
  7. Pengulangan frasa/jangkar yang sama — terutama di paragraf yang berdekatan.
  8. Label meta yang mengumumkan isi ("Pendirian artikel ini:", "Kesimpulan artikel ini:", "Artikel ini akan membahas…") — 0. Pendirian, kesimpulan, dan struktur dinyatakan langsung, bukan diumumkan. Artikel yang baik tidak bercerita tentang dirinya sendiri.
  9. Kalimat yang mengungkapkan bantuan AI — 0 di artikel mana pun, di Metodologi maupun di bagian lain.
  10. Isi dapur redaksi — 0 di badan artikel (§4.11).
4.12.3 **Uji manusiawi — 11 uji, dinilai manusia.** Checker dan gate memeriksa larangan (§4.12.2); uji di bawah ini diperiksa manusia — penulis, QC, dan akhirnya pemilik di HP. Penilaian "terasa manusia" adalah penilaian manusia.

| # | Uji | Pertanyaan | Lolos bila |
|---|---|---|---|
| 1 | Uji pindah artikel | Bila kalimat ini dipindah ke artikel lain tanpa diubah, apakah tetap masuk akal? | Tidak — kalimat itu hanya masuk akal di artikel ini, karena menyebut nama, angka, tanggal, tempat, atau kejadian spesifik |
| 2 | Uji tukar nama | Bila nama situs dan nama penulisnya ditukar dengan situs lain, apakah artikelnya tetap terasa sama? | Tidak — artikel ini hanya bisa ditulis situs ini, dengan pengalaman dan pendiriannya |
| 3 | Uji satu kalimat | Bisakah kamu menunjuk SATU kalimat yang hanya penulis ini yang bisa menulisnya? | Ya — ada minimal satu kalimat berisi pengalaman, pengamatan, atau penilaian yang spesifik |
| 4 | Uji kerangka | Bila kerangka artikel ini (urutan bagiannya) dipakai untuk topik lain, apakah tetap jalan? | Tidak — urutan bagian artikel ini lahir dari isi dan logikanya sendiri, bukan dari template |
| 5 | Uji pembuka | Apakah pembuka artikel ini bisa dipakai untuk artikel lain dengan mengganti kata kuncinya saja? | Tidak — pembukanya terikat pada fakta atau adegan artikel ini |
| 6 | Uji pulang | Setelah membaca, apa SATU hal yang pembaca bawa pulang? | Bisa dijawab dalam satu kalimat, dan hal itu ada tertulis eksplisit di artikel |
| 7 | Uji "kenapa tidak Google saja" | Kenapa pembaca harus membaca artikel ini, bukan hasil pencarian lain? | Ada minimal satu hal yang hanya ada di sini: data sendiri, pengalaman sendiri, pendirian sendiri |
| 8 | Uji kejujuran | Apakah artikel ini menulis yang gagal, yang tidak diketahui, dan yang mahal? | Ya — ada bagian yang mengakui batas, kegagalan, atau biaya |
| 9 | Uji keputusan | Apakah penulis berani memilih? | Ya — ada kalimat yang menyatakan pilihan dan alasannya, bukan netral di semua hal |
| 10 | Uji bukti | Apakah setiap klaim penting di artikel ini punya bukti yang terlihat (data, tabel, infografik, media, atau kutipan)? | Ya — klaim yang tidak punya bukti ditandai jujur sebagai pendapat atau pengalaman, bukan disajikan sebagai fakta |
| 11 | Uji tuntas | Setelah membaca artikel ini, apakah pembaca masih perlu mencari sumber lain untuk pertanyaan yang sama? | Tidak — semua pertanyaan wajar dari topik ini sudah terjawab di sini |

4.12.4 **Enam pola "tulisan AI" yang dicari QC:** (1) awalan kalimat berulang; (2) ritme terlalu rapi/simetris — paragraf dan kalimat yang seragam panjangnya; (3) kalimat generik yang bisa pindah artikel; (4) pembuka definisi generik ("X adalah…"); (5) penutup template ("Sebagai kesimpulan…"); (6) tanpa pendirian tegas / tanpa ketidaktahuan jujur. Detektor AI (GPTZero dan sejenisnya) dipakai sebagai sinyal pendukung, bukan vonis — skor detektor sering salah, terutama untuk bahasa Indonesia. Vonisnya tetap pola yang dihitung manusia/QC. Pola #2 diukur dengan `cek-ritme-paragraf.py` (standar QC §4.1.7): TEMUAN bila ≥ 60% paragraf tepat 2 kalimat DAN ≥ 50% paragraf ≥ 26 kata DAN ≤ 5% paragraf ≤ 5 kata (n ≥ 20); alat ini WAJIB di gate draf dan live.
4.12.5 **Standar keunikan — kerangka tidak boleh sama.** Berlaku: semua artikel abadi (pilar, klaster, refresh) di semua situs. Tidak berlaku: berita harian (strukturnya sesuai kaidah jurnalistik — piramida terbalik, 5W+1H).
  1. **Satu artikel, satu situs referensi.** Tiap artikel diadaptasi dari SATU situs populer yang berperingkat untuk kata kuncinya (boleh luar negeri). Situs referensi TIDAK dicantumkan di Referensi dan tidak disebut di badan artikel. QC mencatat situs referensi tiap artikel secara internal (berkas draf/gate) supaya bisa diaudit.
  2. **Kerangka tidak boleh sama.** Tidak ada dua artikel dalam satu klaster yang berbagi urutan/kerangka H2 yang sama. Tiap artikel wajib punya minimal satu bagian yang hanya ada di artikel itu (sudut, data, contoh, atau suara pelaku sendiri).
  3. **Pembuka bervariasi.** Tidak semua artikel dibuka dengan definisi, dan tidak semua dibuka dengan tahun + angka. Jenis pembuka dipilih sesuai topik.
  4. **Penutup bervariasi.** Tidak semua artikel ditutup dengan pola yang sama.
  5. **Struktur referensi tidak disalin.** Yang diadaptasi adalah substansinya — disusun ulang dengan struktur kita sendiri, ditulis ulang dengan suara kita, faktanya diverifikasi ulang. Referensi luar negeri dilokalkan (contoh, data, konteks Indonesia), bukan diterjemahkan.
  6. **Suara tetap per situs.** Aturan keunikan menyamakan larangan kerangka sama — bukan gayanya.
  7. **Pemeriksaan (gate QC):** keunikan menjadi butir gate sebelum artikel dilaporkan "selesai + terverifikasi" — QC memetakan kerangka artikel (urutan H2, jenis pembuka, jenis penutup) dan membandingkannya dengan artikel lain satu klaster + dengan situs referensinya. Bila kerangka sama dengan artikel lain atau menyalin struktur referensi: gate GAGAL, artikel dikembalikan untuk dirombak.
4.12.6 **Cara membuat tiap artikel unik:**
  1. Sudut pandang berbeda per artikel: tiap artikel punya sudut yang tidak dipakai artikel lain.
  2. Perangkat RANDOM (§4.2.3): gaya, struktur paragraf, dan ritme tidak berpola — perangkat dipakai bergerombol di satu bagian lalu hilang berparagraf-paragraf; dua bagian yang terasa kembar harus diubah salah satunya.
  3. Variasikan panjang kalimat: ritme tidak boleh rata — kalimat pendek menumpuk (burst) lalu kalimat panjang, acak, tidak berpola. Tetap dalam aturan paragraf maks 2 kalimat.
  4. Satu pendirian tegas per artikel: artikel harus berani bersikap di satu hal (bukan netral di semua hal).
  5. Fakta spesifik bertanggal + sumber bernama di badan. Angka harus bisa dilacak ke sumber yang disebut namanya (bukan "menurut penelitian").
  6. Ketidaktahuan jujur di tengah artikel: bila ada yang belum diketahui/tidak terverifikasi, tulis apa adanya — jangan ditutup dengan kalimat generik.
  7. Kutipan verbatim dengan atribusi: suara manusia asli masuk lewat kutipan, bukan parafrase halus.
  8. Daftar tanpa pilihan dilarang: daftar 5–10 hal yang semuanya "penting" dan "tergantung kebutuhan" tanpa satu pun yang diunggulkan — 0. Daftar harus diakhiri dengan pilihan penulis.
  9. Saran yang berlaku untuk semua orang dilarang: tiap saran harus menyebut SIAPA yang cocok dan SIAPA yang tidak.
  10. "Biaya" yang disembunyikan dilarang: harga, waktu, dan risiko harus ditulis jujur — termasuk yang tidak enak. Artikel yang hanya menulis sisi baiknya belum jujur.
4.12.7 **Bank kata Garuda** (dibuat 29 Nov 2026 atas perintah pemilik; berkas `~/workspace/rnd/bank-kata-garuda.md` — aturannya disalin di sini supaya berkas ini mandiri):
  1. Pilih kata yang PAS dengan kalimatnya — jangan tukar kata hanya demi beda. Bila tidak ada yang pas, pakai kata lama daripada memaksakan yang aneh.
  2. Satu kata bank maksimal dipakai di SATU artikel. Bila satu kata sudah muncul di 3 artikel, kata itu istirahat — pindah ke kata lain di baris yang sama.
  3. Bank ini hidup: tiap kali pemilik atau QC menemukan kata yang berulang, tambahkan satu baris baru (kata lama + alternatifnya).
  4. Gaya tetap Garuda: tegas, lugas, langsung, dari pengalaman. Kata yang terlalu puitis atau terlalu formal tidak masuk bank.
  5. "Hoho" adalah tanda tangan dan tidak pernah divariasikan.
  6. Pakai maksimum satu kata bank per artikel; kata yang dipakai di tiga artikel beristirahat.
4.12.8 **Bank variasi judul** (dibuat 5 Des 2026 atas perintah pemilik "Jangan terpola.."; berkas `~/workspace/rnd/bank-variasi-judul.md` — aturannya disalin di sini):
  1. Dalam satu kluster/batch (7–8 artikel), tiap kata pemikat max 1×, tiap frasa janji max 1×.
  2. "Raih" sebagai kata kerja janji max 1× per kluster — ganti dengan kata kerja lain (Mulai, Bangun, Wujudkan, Tambah, Untung, Dapatkan, Kuasai, Capai).
  3. "Cuan" max 1× per kluster — ganti dengan Untung / Penghasilan / Laris / Omzet / Pemasukan.
  4. Ekor judul ("dari Rumah", "Pertama", "2026") tidak boleh identik di 2 artikel satu kluster.
  5. Tiap batch baru: cek tabel pemakaian, coret yang sudah dipakai di kluster itu, pilih dari sisa bank. Bila bank habis dipakai di satu kluster, tambah kata baru ke bank (jangan memaksa memakai ulang).

---

## 5. Media — disalin dari Standar Media Pendukung Ilustrasi (BERLAKU 1 Des 2026, md5 `1570e37192d0ce7a0743cbb0ae9c75fc`)

### 5.1 Media lama dipertahankan

5.1.1 **Semua media yang sudah ada di artikel dipertahankan** (skill refresh Garuda). Perintah draf untuk menghapus media lama dianggap dibatalkan oleh aturan ini; media yang dipertahankan dilaporkan di brief.
5.1.2 Media lama hanya boleh dihapus atas persetujuan pemilik per media — tanyakan sekali per batch, bukan per artikel sesudah pemilik menjawab untuk batch itu.
5.1.3 Jangan pernah menghapus media yang sudah ada di artikel tanpa konfirmasi.

### 5.2 Gambar utama — diganti di tiap refresh

5.2.1 **Setiap artikel yang diperbarui mengganti gambar utamanya** (aturan baku) — sambil mempertahankan penulis sebelumnya (§2.1.3).
5.2.2 Gambar utama Garuda: sinematik AI, kuning khas Garuda `#FFD400` (BUKAN emas), relevan dengan topik — bukan generik sinematik. Bila ada manusia, perempuan berbaju kuning.
5.2.3 Caption gambar utama: "Ilustrasi." (bukan "Ilustrasi AI" — paragraf badan `<p>Ilustrasi AI</p>` dilarang; kredit hidup di caption, bukan badan).

### 5.3 Prinsip ilustrasi — 8 prinsip

5.3.1 **Ilustrasi saja cukup.** Media pendukung cukup berupa ilustrasi. Tidak perlu lagi mengejar screenshot asli — screenshot asli hanya dipakai bila sudah ada dan memang membuktikan sesuatu (§5.5.2).
5.3.2 **Realistis seperti asli.** Ilustrasi meniru tampilan layar yang sebenarnya: tata letak, kolom, tombol, dan tulisan mengikuti layar aslinya.
5.3.3 **Label "Ilustrasi" saja.** Setiap ilustrasi diberi label **"Ilustrasi"** — cukup satu kata itu. Tanpa tambahan "bukan tangkapan layar" atau "bukan screenshot".
5.3.4 **Tanpa menyebut sumber referensi.** Ilustrasi tidak mencantumkan dari mana referensinya diambil, karena referensi dapat diambil dari mana saja. Daftar referensi hanya disimpan di catatan kerja internal (jejak verifikasi fakta), bukan untuk ditampilkan.
5.3.5 **Isi harus benar.** Teks, label, dan angka di dalam ilustrasi harus sesuai fakta terverifikasi. Tidak ada yang dikarang.
5.3.6 **Satu visual per langkah dalam panduan langkah demi langkah.** Setiap langkah bernomor mendapat satu ilustrasi. Panduan 8 langkah berarti 8 ilustrasi.
5.3.7 **Warna khas situs.** Ilustrasi memakai warna identitas situsnya. Garuda: kuning `#FFD400` + hitam/navy (lihat §5.2.2). Bila warna aksen baru dibutuhkan, tanyakan pemilik sebelum memakainya.
5.3.8 **Tanpa latar putih.** Ilustrasi tidak memakai kartu/latar putih: latar berkas ilustrasi transparan, dan caption hanya ada di artikel (satu kalimat di bawah iframe) — bukan di dalam berkas ilustrasi. Dengan begitu tidak ada kotak putih, tidak ada ruang kosong putih, dan caption tidak tampil dua kali.

### 5.4 Cara membuat ilustrasi

5.4.1 **Cari referensi.** Ambil gambar atau screenshot dari artikel di internet yang membahas topik yang sama. Referensi boleh dari mana saja — bukan dari artikel arsip sendiri.
5.4.2 **Gambar ulang, jangan salin.** Ilustrasi dibuat ulang dari referensi (digambar sendiri dengan HTML + CSS, atau dibuat sebagai gambar baru). Berkas gambar artikel sumber **tidak** disalin.
5.4.3 **Kolom dibiarkan kosong.** Kolom formulir dan isian di ilustrasi dibiarkan kosong — tanpa contoh data karangan. Tidak ada nominal bonus, kode promo, atau angka yang tidak terverifikasi.
5.4.4 **Yang belum terverifikasi tidak dimasukkan.** Elemen yang label atau isinya belum bisa dipastikan (mis. langkah lanjutan formulir, tombol kirim, logo) tidak digambar — cukup tampil sebagai tab atau bagian non-aktif, atau tidak ditampilkan sama sekali.
5.4.5 **Verifikasi ke sumber resmi bila bisa.** Data yang diminta, urutan kolom, dan teks tombol dicek ke sumber resmi dan minimal satu panduan independen lain. Bila sumber resmi tidak bisa diakses, ilustrasi hanya memuat elemen yang disepakati dua panduan atau lebih.
5.4.6 **Klaim artikel sumber tidak disalin.** Isi ilustrasi menggambarkan layar, bukan menyalin klaim atau kalimat artikel referensi.

### 5.5 Format, ukuran, jejak AI

5.5.1 **Format:** HTML mandiri (HTML + CSS saja, tanpa JavaScript berat) atau gambar WebP. HTML diutamakan untuk tiruan layar: teks tetap tajam dan terbaca di HP.
5.5.2 **Visual bukti — ilustrasi dulu, tangkapan bila membuktikan.** Tangkapan layar asli hanya dipakai bila SUDAH ADA dan memang membuktikan sesuatu yang ilustrasi tidak bisa buktikan. Tangkapan bukti di-host di Media Library WordPress — jangan pernah dibiarkan di layanan tangkapan eksternal. Jangan pernah menyajikan tangkapan sekunder sebagai bukti.
5.5.3 Tiap klaim penting yang butuh bukti punya visualnya — ilustrasi, infografik dari data terverifikasi, atau tangkapan bila §5.5.2 terpenuhi. Foto asli subjek dipakai bila ada; slot dibiarkan kosong bila tidak ada foto asli yang cocok — jangan diganti AI atau poster.
5.5.4 **Label:** strip "Ilustrasi" tampil jelas di atas gambar. Label dan caption mengikuti bahasa artikel: situs berbahasa Indonesia → "Ilustrasi", situs berbahasa Inggris → "Illustration".
5.5.5 **Caption:** satu kalimat yang menjelaskan apa yang ditunjukkan ilustrasi, dalam bahasa artikel. Caption tidak menyebut sumber.
5.5.6 **Ukuran:** gambar WebP di bawah 100 KB (102.400 byte) — kompresi adalah aturan baku (putusan pemilik 1 Des 2026 ~18:50, "Kompres webp ini aturan baku"): turunkan kualitas bertahap 80 → 70 → 60 sampai di bawah ambang; bila kompresi mengorbankan keterbacaan, LAPORKAN ukuran + gambarnya — jangan serahkan di atas ambang diam-diam. HTML mandiri tidak dibatasi ukuran berkas, tetapi harus ringan.
5.5.7 **Keterbacaan:** teks terbaca di lebar 360 px (HP) maupun desktop, tanpa overflow horizontal.
5.5.8 **Jejak AI — 0.** Semua media baru dibersihkan dari jejak AI (XMP trainedAlgorithmicMedia, C2PA/JUMBF) SEBELUM dipakai — stripper `~/workspace/rnd/metadata-strip/bersihkan-metadata.py` (md5 `a0173c31`); verifikasi WAJIB pemindaian byte independen (laporan "OK" stripper sendiri TIDAK cukup).
5.5.9 **Jenis infografik mengikuti pesan** (putusan pemilik 23 Nov 2026 ~18:12): porsi = donat, perbandingan = batang, perubahan waktu = garis, proses menyusut = corong, urutan = garis waktu, keputusan = pohon keputusan, aturan = kartu, ringkasan = poster, aliran = diagram alir, bagian = diagram berlabel, perbandingan berdampingan = kartu berpasangan, urutan foto = storyboard, lokasi = peta, hierarki = piramida/pohon. Angka/tren/peringkat boleh memakai motion Penjelajah Data. Format divariasikan; jangan satu format untuk semua artikel.
5.5.10 **Motion Penjelajah Data** per istilah inti (gelombang definisi §0.1.2) — dibangun penuh dalam HTML + CSS saja; JANGAN pernah menaruh `<p>` di dalam motion (tema memaksa teks paragraf hitam di latar navy). Fragmen `*-embed.html` tidak boleh memakai selektor telanjang `body{`, `html{`, atau `*{`.

### 5.6 Daftar periksa media sebelum dipakai

- [ ] Label "Ilustrasi" tampil jelas.
- [ ] Tidak ada nama sumber referensi di ilustrasi maupun caption.
- [ ] Tidak ada kata "bukan tangkapan layar" atau "bukan screenshot".
- [ ] Semua teks dan angka di dalam ilustrasi terverifikasi (sumbernya tercatat di catatan kerja).
- [ ] Kolom isian kosong — tanpa data karangan.
- [ ] Elemen yang belum terverifikasi tidak digambar.
- [ ] Render diperiksa di 360 px dan desktop — tanpa overflow, semua teks terbaca.
- [ ] WebP di bawah 102.400 byte (kompresi kualitas 80 → 70 → 60; bila tidak tercapai tanpa mengorbankan keterbacaan, laporkan — jangan serahkan di atas ambang diam-diam).
- [ ] Jejak AI 0 (pindai byte independen).
- [ ] Catatan kerja menyimpan: referensi yang dipakai, elemen yang terverifikasi + sumbernya, dan elemen yang sengaja tidak dimasukkan beserta alasannya.

---

## 6. Tautan — disalin dari Seni Internal Link Building (skill + `seni-internal-link-building.md`; Pasal 4.8 putusan pemilik 8 Des 2026 ~13:02, standar baku)

### 6.1 Tesis — tautan yang berani dibuat di depan orang Google

6.1.1 Sebuah backlink haruslah tautan yang akan Anda buat tepat di depan orang-orang Google sendiri — tak terbedakan dari tautan editorial yang diperoleh secara alami. **Uji satu kalimat:** "Apakah tautan ini berani dibuat tepat di hadapan orang Google? Bila jawabannya ragu, jangan dibuat. Bila jawabannya ya, buat — dan catat tanggal, sumber, dan alasannya, supaya tiga bulan lagi Anda masih bisa menjelaskan kenapa tautan itu ada."
6.1.2 Google tidak menghitung tautan — Google **menilai** tautan: siapa yang menaut, dari mana di halaman, apakah tautan itu diklik, dan seberapa dekat sumbernya dengan situs yang dipercaya. (PageRank, TrustRank, Reasonable Surfer, Reduced Link Graph, Hilltop.)
6.1.3 **Caveat yang harus tetap menempel:** tautan berbayar tetap melanggar kebijakan Google betapa pun bagusnya tampilannya. Definisi link spam Google: tautan yang dibuat "primarily for the purpose of manipulating search rankings". Satu-satunya jalan yang diakui Google untuk tautan berbayar: kualifikasi `rel="nofollow"` atau `rel="sponsored"`. Garuda Website menjual KEAHLIAN dan DEDIKASI WAKTU dalam membuat tautan yang aman sesuai standar SEO — BUKAN menjual tautan.
6.1.4 **Delapan Aturan Inti** (saringan pertama untuk setiap tautan):
  1. Buat konten yang layak dikutip dulu.
  2. Kejar relevansi.
  3. Minta tautan di dalam isi artikel.
  4. Pilih sumber yang dipercaya. (DA/PA bukan metrik Google dan bukan faktor peringkat.)
  5. Pakai anchor yang wajar — variasikan teks tautan.
  6. Terima campuran dofollow dan nofollow.
  7. Rapikan tautan internal dulu.
  8. Jangan membeli tautan untuk peringkat.

### 6.2 Relevansi — dua kaki, empat tingkat, tiga uji

6.2.1 Relevansi punya **DUA KAKI** — kemiripan topik DAN kegunaan bagi pembaca. Kebanyakan panduan hanya memakai kaki pertama, sehingga relevansi direduksi menjadi "niche ke niche". Itu penyederhanaan yang menyesatkan.
6.2.2 **EMPAT TINGKAT relevansi:** domain → domain, halaman → domain, halaman → halaman, tautan → halaman. Tautan bisa lemah di tingkat domain tetapi kuat di tingkat halaman — dan justru di tingkat halaman itulah pembaca memutuskan mengklik atau tidak.
6.2.3 **TIGA UJI sebelum meminta tautan** — lolos ketiganya berarti hampir selalu relevan: (1) baca isi halaman sumber (bukan hanya judul/niche-nya); (2) periksa siapa pembacanya; (3) uji posisi tautan — di tengah pembahasan, tempat pembaca sedang bertanya, bukan di footer.
6.2.4 **Uji pembaca:** apakah pembaca halaman sumber bisa MEMAKAI halaman tujuan? Bukan "apakah topiknya sama", melainkan "apakah halaman tujuan menjawab rasa penasaran pembaca di titik itu?"
6.2.5 **Empat ciri tautan kontekstual:** (1) halaman sumbernya se-topik dengan halaman tujuan; (2) kalimat sekitarnya menjelaskan kenapa halaman tujuan layak dibuka; (3) anchor-nya deskriptif, menyebut nama topik halaman tujuan, bukan "klik di sini"; (4) penempatannya editorial, dipilih penulis atau editor, bukan template, widget, atau footer.
6.2.6 **Lima uji "Contoh Backlink"** — otoritas, relevansi, penempatan, anchor, nilai editorial. **Gagal ≥2 → jangan kejar.**
6.2.7 **Kecocokan bahasa adalah syarat keras untuk tautan editorial.** Pembaca harus bisa membaca halaman tujuan. **PENGECUALIAN: sitasi DATA/angka.** Angka bisa dipakai lintas bahasa, karena yang dibutuhkan pembaca adalah **angkanya** — dan angka itu tertulis di teks pensitasi itu sendiri, bukan hanya di balik tautan.

### 6.3 Kombinasi "Baca juga:" + tautan kontekstual (Pasal 2)

6.3.1 **Satu tautan kontekstual di badan + satu baris "Baca juga:" per bagian** (norma berkas ini); target boleh bertopik berbeda; hanya bila lolos uji pembaca (§6.2.4); jangan dipaksakan.
6.3.2 **Pengecualian 7 Desember 2026 (putusan pemilik).** Draf boleh dipasang TANPA baris "Baca juga:" bila baris itu menggagalkan LOLOS 0 checker — dengan syarat tautan kontekstual inline tetap ada di tiap seksi. Pengecualian ini per artikel, dicatat di laporan, dan bukan norma baru.
6.3.3 **Pilar lama (grandfathering).** Artikel yang terbit sebelum 5 Desember 2026 dan belum pernah di-refresh tidak wajib dirombak hanya demi baris "Baca juga:". Saat artikel itu di-refresh, §6.3.1 berlaku penuh.
6.3.4 **Penunjuk lama "Baca:".** Bentuk "Baca: [judul tertaut]" adalah pendahulu "Baca juga:". Jangan mencampur keduanya dalam satu artikel baru. Saat refresh, penunjuk "Baca:" diganti bentuk §6.3.1 bila seksi itu dirombak; bila tidak dirombak, dibiarkan apa adanya.
6.3.5 **Tidak pernah menaut di dalam H2/H3.** Judul seksi harus bersih. Bila judul seksi diadaptasi dari suatu sumber, tautan sumbernya diletakkan di kalimat badan di bawah judul itu — bukan di dalam judul.
6.3.6 **Bila tidak ada jangkar, tambah kalimat — jangan paksa tautan.** Bila suatu topik penting belum punya kalimat yang bisa ditautkan, tambahkan SATU kalimat baru yang jujur tentang topik itu di seksi yang tepat, lalu tautkan frasa topikal di kalimat baru itu. Kalimat baru memakai awalan yang belum pernah dipakai sebagai awalan di artikel itu (hitung dulu — batas 2× per awalan tetap berlaku). Kalimat tambahan harus benar isinya dan nyambung dengan seksi itu — bukan kalimat tempelan demi tautan.

### 6.4 Aturan jangkar (Pasal 3)

6.4.1 **Jangkar "Baca juga:" = judul target verbatim.** Kata demi kata, termasuk angka dan tanda baca judul target.
6.4.2 **Jangkar kontekstual = frasa topikal yang alami.** Jangkar menyebut nama topik halaman tujuan di dalam kalimat yang mengalir. Bukan "klik di sini", bukan "baca selengkapnya", bukan URL polos.
6.4.3 **Variasikan jangkar untuk target yang sama.** Satu halaman tujuan boleh ditaut berkali-kali dalam satu artikel dengan jangkar berbeda-beda — asalkan tiap kemunculannya lolos uji pembaca. Jangan mengulang satu jangkar exact-match yang sama berkali-kali.
6.4.4 **Jangkar harus dirawat.** Bila judul halaman tujuan berubah, jangkar verbatim yang menunjuknya ikut kedaluwarsa. Saat refresh, periksa jangkar "Baca juga:" terhadap judul target saat ini.
6.4.5 **Jangkar tidak boleh salah eja.** Periksa ejaan jangkar sebelum pasang.
6.4.6 **Jangan menaut ke diri sendiri.** Artikel tidak menaut ke dirinya sendiri — kecuali jangkar dalam halaman yang sama (daftar isi).
6.4.7 **Label tebal di daftar boleh ditautkan.** Label yang dicetak tebal di awal butir daftar boleh dibungkus tautan — jangkarnya label itu sendiri, titik di luar anchor tetapi di dalam tebal. Syaratnya sama: label itu harus menamai topik halaman tujuan, dan halaman tujuan harus relevan dengan seksi itu.
6.4.8 **Periksa dulu apa yang sudah tertaut.** Sebelum menambah tautan, periksa apakah frasa itu sudah tertaut di seksi yang sama — tautan yang sudah ada tidak ditambah lagi.
6.4.9 **Jangkar menyesatkan adalah temuan.** Jangkar harus menggambarkan halaman tujuan — jangkar yang mengarahkan pembaca ke halaman yang bukan itu adalah cacat, berapa pun relevansi katanya. Uji: "bila pembaca mengklik ini, apakah ia mendapat halaman yang ia kira?"
6.4.10 **Jangkar HANYA di teks tampak** — JANGAN PERNAH di atribut alt atau figcaption.
6.4.11 **Jangkar WAJIB contiguous di raw** — bila terbelah tag inline, jangan bungkus dengan replace posisi; perbaiki manual.
6.4.12 **Jangkar kontekstual dinilai dari frasa natural penama topik + uji pembaca — BUKAN verbatim H1** (adjudikasi QC gate live 35046, board 783, 7 Des 2026 ~04:0x). Aturan jangkar umum (jangkar = H1 atau kutipan verbatim) mengikat jangkar "Baca juga:" dan jangkar Referensi. Untuk tautan KONTEKSTUAL, yang mengikat adalah rumusan §6.3.1 sendiri: "natural-phrase anchor naming the destination topic" + uji pembaca. Syaratnya: jangkar menamai topik tujuan (atau konsep intinya) dengan kata-kata kalimat itu sendiri, lolos uji pembaca, bukan judul SEO target, bukan susunan ulang H1, dan tidak menyesatkan tentang tujuan tautan. Adjudikasi WAJIB diungkap per jangkar (tabel jangkar vs H1) di laporan.

### 6.5 Relevansi dan sasaran (Pasal 4)

6.5.1 **Aturan relevansi (putusan pemilik 4 Desember 2026).** Tautan harus relevan dengan topik artikel. Artikel bertopik X menaut ke halaman X, bukan ke layanan lain. Bila ragu, tautkan ke beranda. Pelanggaran adalah temuan.
6.5.2 **Tabel sasaran: topik artikel → halaman layanan yang benar (contoh Garuda Website).**

| Topik artikel | Halaman layanan yang benar |
|---|---|
| Backlink (membeli, membuat, mengukur, strategi) | /backlink/ |
| Backlink premium | /backlink/premium/ |
| Backlink pyramid | /backlink/pyramid/ |
| Backlink media nasional | /backlink/media-nasional/ |
| Backlink bergaransi | /backlink/seo-bergaransi/ |
| Guest post | /guest-post/ |
| Jasa SEO umum | /jasa-seo/ |
| Konsultan SEO | /jasa-seo/konsultan/ |
| Iklan Google Ads | /jasa-iklan-google-ads/ |
| Iklan Facebook Ads | /jasa-iklan-facebook-ads/ |

6.5.3 **Tautan layanan TIDAK PERNAH ke /services/.** Di Garuda Website, /services/ bukan halaman layanan — tautan layanan selalu ke halaman layanan yang relevan (tabel di atas) atau ke beranda.
6.5.4 **Kecocokan kata bukan kecocokan topik.** Kata yang sama belum tentu topik yang sama — periksa MAKNA kata itu di kalimatnya, bukan sekadar kehadirannya.
6.5.5 **Identitas penulis bukan CTA topikal.** Ada dua jenis tautan ke halaman layanan: (a) **tautan identitas** — kalimat yang memperkenalkan SIAPA penulisnya atau apa mereknya (targetnya mengikuti identitas itu; TIDAK tunduk pada Pasal 6.5.1); (b) **tautan topikal (CTA)** — kalimat yang merekomendasikan layanan untuk KEBUTUHAN pembaca (targetnya HARUS halaman layanan yang sesuai topik artikel — Pasal 6.5.1 berlaku penuh). Uji pembeda: "Apakah kalimat ini merekomendasikan layanan untuk kebutuhan pembaca (topikal), atau memperkenalkan siapa penulisnya (identitas)?"
6.5.6 **Jangkar merek mengikuti apa yang dibicarakan kalimat.** Jangkar yang sama boleh menunjuk target berbeda bila konteks kalimatnya berbeda — yang menentukan bukan jangkarnya, melainkan isi kalimatnya.
6.5.7 **Target "Baca juga:" mengikuti topik seksi yang PALING relevan — bukan artikel yang kebetulan terkait (putusan pemilik 8 Desember 2026, Pasal 4.7).** Bila seksi membahas suatu topik umum, baris "Baca juga:"-nya menunjuk ke PANDUAN topik itu — bukan ke artikel khusus yang hanya bersinggungan dengan topik itu. Uji: "bila pembaca selesai membaca seksi ini, halaman apa yang PALING ia butuhkan selanjutnya?" — bukan "halaman apa yang masih ada kaitannya?" **Jangan memakai "Baca juga:" sebuah seksi untuk mendorong artikel yang sudah ditindaklanjuti program lain.**
6.5.8 **Istilah definisi menaut ke halaman definisi (putusan pemilik 8 Desember 2026 — standar baku, Pasal 4.8).** Setiap kata/istilah yang menyangkut definisi di dalam tautan WAJIB menaut ke halaman definisi — artikel definisi ("Apa Itu …" / hub definisi klaster) — BUKAN ke sub-klaster, merek, atau panduan terkait. Uji: "bila pembaca mengklik istilah ini, apakah ia mendapat definisi istilahnya?" Contoh: "franchise" → "Apa Itu Franchise", bukan "Franchise Chatime"; "dropshipping" → halaman definisi dropshipping, bukan artikel peluang usaha bermodel dropshipping. Bila istilah itu belum punya halaman definisi, jangan mengarang target — catat sebagai kesenjangan konten dan biarkan tautan itu tidak dipasang sampai artikel definisinya ada. Aturan ini berlaku untuk tautan kontekstual maupun baris "Baca juga:" — dan melengkapi Pasal 6.5.7: bila halaman definisi sekaligus hub klaster, ia adalah target yang benar di kedua sisi.

### 6.6 Pola pemilik menaut ke landing page (Pasal 5 — referensi yang sudah terbukti)

6.6.1 **Prinsip yang mengikat semua pola ini (arahan pemilik 7 Desember 2026): promosi landing page SANGAT HALUS** — tautan layanan dibungkus sebagai rujukan alami di dalam kalimat yang memang membahas topik itu, sampai tidak terlihat seperti promosi. Bila pembaca merasa sedang ditawari sesuatu, tautannya sudah terlalu kasar.
6.6.2 Pola yang dipakai pemilik (tiru polanya, jangan tiru kalimatnya kata demi kata): **kredensial** (paragraf perkenalan penulis — tiap peran/layanan yang disebut ditautkan); **tanda tangan** (nama merek di `<cite>` penutup blockquote — sekali per merek per artikel); **inline saat layanan menjadi topik** (tautan di kalimat yang MEMANG membahas layanan itu); **jawaban FAQ** (jawaban "bagaimana memulai" boleh ditutup penawaran layanan bila layanan itu memang jawabannya); **atribusi** (nama merek di baris atribusi → BERANDA, bukan halaman layanan).
6.6.3 **Jangkar selalu bervariasi.** Untuk satu halaman landing yang sama, pemilik tidak pernah mengulang satu jangkar yang sama dalam satu artikel.
6.6.4 **Yang TIDAK dilakukan pemilik:** memakai jangkar "klik di sini"; menautkan layanan di tengah kalimat yang tidak membahas layanan itu; mengulang satu jangkar exact-match untuk satu target; menautkan layanan ke /services/; menaruh tautan layanan di dalam judul seksi.

### 6.7 Semua tautan internal manual

6.7.1 **Semua tautan internal adalah MANUAL — tersimpan di konten.** Tidak ada tautan otomatis saat render. Tautan yang dihitung sebagai tautan artikel adalah tautan yang TERSIMPAN di konten — hanya itu.
6.7.2 **Bila brief lama masih menyebut daftar kata kunci tautan otomatis, abaikan.** Pekerja tidak menambah, meninjau, atau mencabut daftar itu. Laporkan ke induk supaya brief diperbaiki.
6.7.3 **Tautan otomatis lama yang masih tampil di render (bila ada) adalah sisa — bukan tautan artikel.** Laporkan ke room Garuda Website; jangan menyisipkan tautan manual untuk menutupinya, dan jangan menghitungnya sebagai tautan artikel.

### 6.8 Larangan tautan (Pasal 7)

6.8.1 Tautan di dalam H2/H3. 6.8.2 Tautan paksa. 6.8.3 Tautan ke /services/ (Garuda). 6.8.4 Jangkar umum ("klik di sini", "baca selengkapnya", "di sini", URL polos). 6.8.5 Duplikasi tanpa alasan. 6.8.6 Tautan ke diri sendiri (kecuali jangkar daftar isi). 6.8.7 Tautan internal berantai redirect — tautan internal harus menunjuk langsung ke URL akhir. 6.8.8 Nofollow untuk tautan internal. 6.8.9 Tautan template massal sebagai pengganti tautan editorial. 6.8.10 Exact-match berulang. 6.8.11 Menautkan kata yang maknanya tidak cocok (§6.5.4).

### 6.9 Tautan keluar lama dipertahankan — pelajaran Video SEO

6.9.1 **Refresh TIDAK BOLEH membuang tautan keluar lama tanpa pengganti yang diperiksa.** Preseden 8 Des 2026: refresh Video SEO membuang 9 tautan `/blog/`; 6 di antaranya adalah satu-satunya sumber terindeks bagi artikel tujuan — diperbaiki 01:47 WIB dengan mengembalikan keenamnya, lalu lolos gate live susulan Board 829.
6.9.2 Inventaris tautan keluar dicatat SEBELUM menulis (§7.1): tiap tautan `/blog/` di isi lama dicatat targetnya; tiap tautan yang dihapus dalam draf baru wajib dicatat alasannya + hasil cek grafnya.
6.9.3 **"Baca juga:" adalah klaster, bukan sub-klaster** (ajaran pemilik 8 Des 2026 ~02:53): baris "Baca juga:" di akhir seksi mengarah ke artikel payung topik seksi itu. Sub-klaster hanya sebagai tautan kontekstual contoh di badan. Bila tidak ada artikel klaster, baris "Baca juga:" dihapus.

### 6.10 Cek graf pra-PUT — wajib

6.10.1 Setiap paket refresh Garuda WAJIB lolos cek graf SEBELUM dinyatakan siap/dipasang — dijalankan sesudah `verifikasi-paket.py` LOLOS. Alat: `~/workspace/rnd/cek-graf/cek-graf-pra-put.py`.
6.10.2 CEK 1 — JANGAN PUTUS: tautan `/blog/` yang dihapus dicek ke graf; GAGAL bila target hanya punya 1 sumber terindeks dan sumber itu artikel yang diubah.
6.10.3 CEK 2 — KLASTER GELAP (Content Marketing 97,1%, Social Media Marketing 94,1%, PPC 93,3% tidak terjangkau): artikel paket di kategori gelap WAJIB menambah ≥1 tautan ke artikel yatim se-kategori.
6.10.4 Exit 2 = paket DIKEMBALIKAN dengan daftar temuan; exit 3 = periksa berkas masukan, jangan memaksa lolos. Graf disegarkan harian 06:00 (cron `refresh-graf-cek-graf-harian`) + manual sesudah tiap batch besar.

### 6.11 Referensi hidup

6.11.1 Setiap tautan Referensi diperiksa mengembalikan **200** sebelum terbit.
6.11.2 Satu domain luar hanya satu tautan live — pilih satu halaman yang mewakili domain itu.

### 6.12 Daftar periksa tautan (Pasal 8 — QC)

6.12.1 **Hitungan per seksi.** Untuk tiap H2: hitung tautan kontekstual + baris "Baca juga:". Seksi dengan 0 tautan dicatat alasannya.
6.12.2 **Uji pembaca per tautan.** Baca kalimat yang memuat tautan dan tanyakan: apakah pembaca di titik ini memang membutuhkan halaman tujuan? Tautan yang gagal uji ini dicabut.
6.12.3 **Verifikasi target live.** Setiap tautan internal diperiksa: targetnya publish, judulnya cocok dengan jangkar verbatim, dan tidak me-redirect. Target yang 404 atau berubah judul dicatat sebagai temuan.
6.12.4 **Periksa judul seksi.** Tidak ada tautan di dalam H2/H3.
6.12.5 **Periksa jangkar.** Ejaan jangkar benar; jangkar "Baca juga:" sama kata demi kata dengan judul target saat ini; jangkar untuk satu target bervariasi.
6.12.6 **Periksa landing page.** Setiap tautan layanan diperiksa terhadap tabel §6.5.2: topik artikelnya cocok dengan halaman layanannya?
6.12.7 **Periksa penghitung awalan.** Kalimat penunjuk navigasi ("Baca juga:", "Lihat juga:", "Pelajari juga:", "Baca:") TIDAK dihitung sebagai prosa — bila penghitung memasukkannya, adjudikasi dengan metode QC yang mengikat.
6.12.8 **Periksa halaman yatim.** Setelah artikel terbit, periksa apakah artikel itu punya minimal satu tautan masuk dari artikel lain yang relevan. Artikel tanpa tautan masuk dicatat untuk disambungkan.
6.12.9 **Periksa target "Baca juga:" paling relevan (Pasal 4.7).** Untuk tiap baris "Baca juga:", baca isi seksi di atasnya dan tanyakan: apakah halaman tujuan adalah yang PALING dibutuhkan pembaca sesudah seksi itu — atau hanya masih ada kaitannya?
6.12.10 **Periksa target istilah definisi (Pasal 4.8).** Untuk tiap tautan yang jangkarnya menyebut istilah yang punya halaman definisi, periksa: apakah targetnya halaman definisi itu? Jangkar istilah definisi yang menunjuk ke sub-klaster, merek, atau panduan terkait adalah temuan — targetnya diganti ke halaman definisi, atau tautan dicabut bila halaman definisinya belum ada.

---

## 7. Paket, verifikasi, instal, QC

### 7.1 Paket — apa yang dibangun

7.1.1 Satu paket per artikel: draf (§4) + media (§5) + peta (§3.2) + pembeda (§3.3) + inventaris baseline: isi live `content.raw` (diambil segar dari REST), daftar tautan keluar `/blog/` isi lama, daftar media lama.
7.1.2 Media dibuat LANGSUNG dan PARALEL dengan penulisan draf — tidak menunggu gate (aturan baku pemilik 30 Nov 2026, diperluas "standar untuk semua"). Yang menunggu gate bila gate berlaku: paket instal dan instalasi.
7.1.3 Cadangan rollback (isi live pra-instal) disimpan di `~/workspace/tmp-verif/` — BUKAN `/tmp` (cadangan di `/tmp` hilang total 8 Des 2026 ~06:53 WIB; rollback dianggap tidak tersedia).

### 7.2 Verifikasi — berurutan, semua LOLOS 0

7.2.1 Urutan wajib sebelum paket dinyatakan siap:
  1. Paragraph checker (`~/workspace/cek-aturan-paragraf.py`) atas draf.
  2. Checker kanonik (`~/workspace/rnd/checker-kanonik/checker-kanonik.py`, md5 `b5a3786a`) — WAJIB `--banding-dir` atau `--banding-file`; `--tanpa-set` bukan bukti gate.
  3. Penghitung awalan kanonik (`~/workspace/rnd/tiga-ide-baru/penghitung-awalan-kanonik.py`, md5 `176f190d`) + hitungan manual metode gabungan (§4.5.2).
  4. Package verifier (`~/workspace/rnd/package-verifier/verifikasi-paket.py`, md5 `db455d40`) dengan `--media-dir` supaya md5 media ikut diperiksa.
  5. Cek graf pra-PUT (§6.10) — sesudah verifier LOLOS.
7.2.2 Verifier dijalankan atas berkas paket yang SUDAH ditulis; keluarannya ditempel ke bagian verifikasi paket. Jangan merangkai patch-dan-jalan; verifikasi penulisan patch dulu, lalu jalankan terpisah.
7.2.3 Md5 diverifikasi dari berkas di disk pada giliran yang sama — jangan pernah mengutip md5 dari ingatan.
7.2.4 Satu pun alat di atas gagal = paket BELUM siap. Perbaikan ditulis ulang sungguhan, bukan mengacak kata; sesudah perbaikan, hitung ulang awalan dari teks baru (perbaikan bisa menciptakan pelanggaran baru).
7.2.5 **Retensi vs teks lama — sapuan kalimat-vs-kalimat PENUH, checker saja TIDAK SAH** (aturan ini disalin lengkap di bawah ini). Untuk refresh, verifikasi pra-gate WAJIB menjalankan sapuan kalimat-vs-kalimat penuh vs teks-lama — checker saja TIDAK SAH sebagai bukti bersih retensi (checker kanonik hanya menangkap 20 dari 87 retensi pilot, 23%). Retensi vs teks live artikel sendiri di atas ambang ADALAH temuan (B-3). Kelas bukan-temuan tertulis HANYA: judul cluster, rangka Metodologi, pertanyaan FAQ, caption tabel. Pengecualian retensi HANYA: restorasi atas perintah pemilik, ATAU retensi atas perintah pemilik yang DIUNGKAPKAN di Metodologi. Penyusun set sapuan WAJIB mengizinkan pendaftaran teks-lama eksplisit sebagai pembanding.

### 7.3 Instal — lewat SI saja, satu per satu

7.3.1 Instal Garuda HANYA lewat server SI (bukan cloud browser) — putusan pemilik 4 Des 2026 ~23:58.
7.3.2 PUT WordPress berbasis `content.raw`: GET `context=edit`, edit raw, PUT raw. Jangan pernah memakai `content.rendered` sebagai basis PUT.
7.3.3 Instal SATU artikel per satu waktu; verifikasi live (§7.4) sebelum artikel berikutnya dimulai.
7.3.4 Jangan menjalankan editor browser dan PUT REST bersamaan atas artikel yang sama — pola lost-update (preseden revert Early Payout Bongda, 8 Des 2026 ~01:15 WIB).
7.3.5 Sesi wp-admin Garuda di SI diprobe dengan Chrome port 9223 (profil utama) + header X-WP-Nonce — 401 tanpa nonce BUKAN bukti sesi mati. Bila SI benar-benar tidak bisa masuk sesudah probe yang benar, berhenti + laporkan apa yang dibutuhkan pemilik; jangan hammer login, jangan mengarang kredensial, jangan fallback ke cloud browser tanpa putusan pemilik.
7.3.6 **Pelajaran instal pilot (disalin lengkap di bawah ini):** komentar blok Gutenberg terbuang saat simpan — verifikasi pakai multiset, bukan panjang karakter; jangan pakai `atob()` mentah untuk konten non-ASCII (gunakan `TextDecoder('utf-8')`); jangan jalankan checker live melawan set yang hanya berisi artikel itu sendiri (pasangan-diri bukan temuan); id TOC FAQ adalah H3, bukan hanya H2.

### 7.4 Verifikasi live — 2× dari sumber segar

7.4.1 Periksa dari REST segar + front (bukan dari laporan pekerja): HTTP 200; gambar utama baru tampil; alt benar; 5 FAQ ada; tautan Referensi hidup; excerpt = meta persis; judul, slug, tanggal terbit sesuai §2; penulis tetap.
7.4.2 Periksa tiap gambar di URL persis yang dirujuk HTML live (termasuk akhiran ukuran seperti `-601x1024`) dan URL `og:image` — berkas dasar 200 bukan bukti varian ukurannya hidup.
7.4.3 Periksa TOC: hitung `<li` vs `</li>` (harus sama persis) + `<<` (0×) + `li>` telanjang (0×) atas isi live — kecocokan href dan panjang render TIDAK cukup.
7.4.4 Periksa tidak ada lagi tautan otomatis yang tampil sesudah PUT. Render hanya menampilkan tautan yang tersimpan di konten. Bila ada tautan yang muncul di render tetapi tidak ada di konten tersimpan, CATAT sebagai temuan (sisa tautan otomatis) dan laporkan — jangan menyisipkan manual untuk menutupinya.
7.4.5 Periksa JSON-LD front memuat node yang benar (FAQPage di dalam blok JSON-LD saja).
7.4.6 Tulis TERBIT.md per artikel (templat Lampiran B) sesudah verifikasi live lolos.
7.4.7 **Karakter ">" di multiset kalimat BUKAN artefak — itu paragraf stray nyata.** Karakter ">" (atau token markup lain) yang muncul di multiset kalimat WAJIB diperiksa sebagai isi nyata — hitung `<p>></p>` (dan bentuk stray sejenis `<p>&gt;</p>`) eksplisit di REST + front; JANGAN pernah menyaringnya sebagai artefak TOC/H2-merge.
7.4.8 **Ekstraksi H2 front dibatasi antara blok TOC dan `cs-entry__footer`.** Halaman depan memuat carousel "featured posts" DI ATAS artikel (judul artikel lain sebagai H2) dan sidebar/related DI BAWAH footer — ekstraksi H2 dari seluruh halaman depan memberi H2 artikel lain, bukan isi. REST rendered tetap otoritas utama untuk urutan H2.
7.4.9 **Artefak excerpt REST — hyphen ber-spasi jadi `&#8211;` di excerpt.rendered, BUKAN cacat isi.** Untuk meta yang mengandung ` - `, yang mengikat adalah FRONT (subtitle + meta + deskripsi JSON-LD menampilkan hyphen polos, HTML front memuat `&#8211;` 0×). Cek strict REST rendered BUKAN temuan.
7.4.10 **Md5 REST `_fields` ≠ md5 REST JSON penuh — BUKAN selisih isi.** Room membaca REST dengan filter `_fields` (tanpa stempel "modified"); QC membaca JSON penuh (memuat "modified"). Selisih md5 JSON REST antara room dan QC BUKAN temuan — yang mengikat adalah multiset kalimat + md5 media + excerpt/meta.
7.4.11 **Penyisipan figure Gutenberg selalu meninggalkan jejak 4 newline di sim strip-figure.** Menyisipkan satu blok figure mengubah sim strip-figure +4 kar (4 newline di celah penyisipan). Untuk light re-gate penyisipan figure, yang mengikat adalah multiset kalimat 0 selisih + diff karakter-per-karakter hanya newline di celah penyisipan — BUKAN md5 sim byte-identik.

### 7.5 QC — langsung tayang, QC menyusul

7.5.1 **Garuda Website tidak memakai gate draf** (putusan pemilik 4 Des 2026 ~23:58). Untuk refresh definisi: **langsung tayang, QC menyusul** — putusan pemilik 8 Des 2026 ~00:37: "QC lambat.. langsung tayang... Biar QC menyusul saja... Ini sudah saya katakan berkali-kali ya" (untuk refresh 14 definisi Kelompok A dan B).
7.5.2 Sesudah live + terverifikasi (§7.4), minta **gate live QC** mengikuti antrean QC yang berlaku (lane ditentukan QC; jangan mengarang nomor lane). Verdict LOLOS 0 berarti refresh-nya lolos (§3.6.3).
7.5.3 Perbaikan atas temuan QC: satu save per artikel, tanggal terbit tidak berubah (kecuali §2.2 memerintahkan lain untuk batch itu), lalu **light re-gate diff-only** — diff harus TEPAT sama dengan perbaikan yang diresepkan, tidak lebih.

### 7.6 Indeks (GSC) — lewat antrean, bukan langsung

7.6.1 Jangan meminta indeks langsung. Permintaan indeks lewat antrean FIFO GSC sesudah gate live lolos; nomor antrean dicadangkan sesudah gate (preseden: S9 #344 dicadangkan sesudah #343).
7.6.2 Antrean FIFO lama didahulukan; pengecualian hanya atas putusan pemilik (seperti eksperimen indeks 8 Des 2026).

### 7.7 Larangan

7.7.1 **Jangan sentuh 10 artikel eksperimen indeks** sampai eksperimen selesai sekitar 22 Des 2026 (eksperimen disetujui pemilik 7 Des 2026 ~23:32; hari ke-14 ~22 Des). Refresh yang menyentuh artikel eksperimen dilewati dan dilaporkan.
7.7.2 Jangan mengubah artikel di luar brief; jangan menyentuh pekerjaan room lain; jangan meminta indeks di luar antrean.
7.7.3 Jangan pernah meminta QC untuk post 3544 (pemilik adalah QC-nya).

---

## 8. Delegasi — cara menyerahkan pekerjaan ini

### 8.1 Brief per artikel — yang diterima pekerja

8.1.1 Tiap artikel refresh diserahkan dengan satu brief berisi:
  - Identitas: judul, slug, post ID, URL live, focus keyword, kategori.
  - Pemicu (§1.2): kenapa artikel ini di-refresh sekarang.
  - Baseline: berkas isi live `content.raw` segar + inventaris tautan keluar + inventaris media lama.
  - Target: verdict yang dituju (KOMPREHENSIF / LENGKAP, §3.6) + kalimat pembeda (§3.3).
  - Batasan: tanggal yang dipakai (§2.2 — pilihan a/b/c per batch); media baru yang sudah disetujui; artikel eksperimen yang dilarang disentuh (§7.7.1).
  - Jadwal: tanggal pasang yang dituju + antrean QC yang berlaku.
8.1.2 Brief ditulis di berkas, bukan di chat — supaya pekerja, induk, dan QC membaca sumber yang sama.

### 8.2 Definisi "selesai"

8.2.1 Pekerjaan per artikel SELESAI bila SEMUA terpenuhi:
  1. Paket dibangun + diverifikasi §7.2 (semua LOLOS 0, cek graf LOLOS).
  2. Terpasang live via SI (§7.3) + terverifikasi live 2× (§7.4) + TERBIT.md ditulis.
  3. Gate live QC diminta; verdict LOLOS 0 (atau temuan diperbaiki + light re-gate LOLOS 0).
  4. Nomor antrean GSC dicadangkan (§7.6).
  5. Laporan diserahkan (§8.4).
8.2.2 "Paket siap" BUKAN selesai. "Terpasang" BUKAN selesai. Selesai = §8.2.1 butir 1–5.

### 8.3 Yang TIDAK BOLEH diputuskan sendiri oleh pekerja

8.3.1 Mengubah judul, slug, kategori, atau penulis.
8.3.2 Menghapus media lama (§5.1) atau menambah cakupan di luar brief.
8.3.3 Memilih tanggal di luar pilihan §2.2 yang ditetapkan brief batch.
8.3.4 Menyentuh artikel eksperimen (§7.7.1) atau artikel di luar brief.
8.3.5 Membelanjakan uang, mengubah template/tema, atau mengubah jadwal cron/job.
8.3.6 Hal di atas dikembalikan ke induk/pemilik — pekerjaan lain tidak berhenti karenanya.

### 8.4 Laporan — yang diserahkan pekerja

8.4.1 Laporan per artikel (singkat, konkret): apa yang berubah, apa yang tidak disentuh, apa yang masih menunggu (daftar pending) — dengan judul artikel, bukan kode.
8.4.2 Laporan melampirkan: berkas peta + verdict (§3.6), keluaran verifier (§7.2), TERBIT.md, dan nomor antrean GSC.
8.4.3 Observasi P3 (§3.6.3) ditulis terpisah dari temuan — jangan dicampur ke dalam klaim "lolos".

---

## 9. Daftar periksa satu halaman — tempel di tiap paket

- [ ] Premis diverifikasi dari sumber resmi (§3.1) — konflik dilaporkan
- [ ] Peta otoritas 3–5 halaman di `peta-cakupan-<slug>.md` (§3.2) — cakupan subtopik 100%
- [ ] Pembeda satu kalimat, terbukti di draf (§3.3)
- [ ] Daftar periksa 9 butir lolos (§3.4) + bar kejujuran (§3.5)
- [ ] Verdict ditulis dengan rumus §3.6.1
- [ ] Keyword verbatim di judul, pembuka, slug, alt, meta (§2.3.4); judul ≤60 kar (§2.3.6)
- [ ] Paragraf ≤2 kalimat; awalan dihitung manual metode gabungan (§4.5)
- [ ] Pembuka unik, diadaptasi dari satu sumber eksternal berbeda per artikel (§4.3.2)
- [ ] FAQ tepat 5; Ringkasan di akhir sebelum Referensi (§4.8–4.9)
- [ ] Angka + sumber bernama + tahun di kalimat yang sama (§4.4.1)
- [ ] Excerpt = meta persis (§2.4)
- [ ] Larangan anti-pola 0: pembuka definisi, penutup template, 20 klise, label meta, kalimat bantuan AI, dapur redaksi (§4.12.2 + §4.11)
- [ ] 11 uji manusiawi diperiksa manusia (§4.12.3)
- [ ] Kerangka tidak sama dengan artikel lain satu klaster; satu situs referensi per artikel (§4.12.5)
- [ ] Bank kata + bank judul dipakai sesuai aturan (§4.12.7–4.12.8)
- [ ] Media lama dipertahankan; gambar utama baru kuning Garuda (§5.1–5.2)
- [ ] Media baru WebP <102.400 B + jejak AI 0 (pindai byte independen) + label "Ilustrasi" (§5.5–5.6)
- [ ] Tautan keluar lama dipertahankan / dihapus dengan alasan + cek graf (§6.9)
- [ ] Pasal 4.8: istilah definisi → halaman definisi (§6.5.8)
- [ ] "Baca juga:" = klaster + target paling relevan (§6.9.3 + §6.5.7)
- [ ] Jangkar: verbatim untuk "Baca juga:", kontekstual alami, hanya di teks tampak, contiguous (§6.4)
- [ ] Paragraph checker + checker kanonik + counter + package verifier — semua LOLOS 0 (§7.2)
- [ ] Sapuan retensi kalimat-vs-kalimat penuh vs teks lama (§7.2.5)
- [ ] Cek graf pra-PUT LOLOS (§6.10)
- [ ] Instal via SI, satu per satu, PUT `content.raw` (§7.3)
- [ ] Verifikasi live 2× + TOC seimbang + varian gambar diperiksa (§7.4)
- [ ] TERBIT.md ditulis; gate live QC diminta; nomor GSC dicadangkan (§7.4–7.6)
- [ ] Observasi P3 dicatat terpisah (§3.6.3)

---

## Lampiran A — Templat brief refresh per artikel

```markdown
# Brief Refresh — <judul artikel> (<slug>, post <ID>)

- URL live:
- Focus keyword:
- Kategori:
- Pemicu (§1.2):
- Verdict yang dituju (§3.6):
- Pembeda — satu kalimat (§3.3):
- Situs referensi adaptasi (§4.12.5 — dicatat internal, TIDAK dicantumkan di Referensi):
- Tanggal yang dipakai (§2.2 — a tetap / b hari pasang / c sebar mundur):
- Baseline: `content.raw` live di <berkas>; tautan keluar <jumlah>; media lama <jumlah>
- Media baru yang disetujui:
- Larangan: <artikel eksperimen / hal lain>
- Jadwal pasang yang dituju:
```

## Lampiran B — Templat TERBIT (diisi sesudah verifikasi live)

```markdown
# TERBIT — <judul artikel> (<slug>)

- Live: <URL> | post <ID> | status Published
- Terbit: <tanggal> (pilihan §2.2: tetap / hari pasang / sebar) | Modified: <tanggal>
- Judul <N> kar; meta <N> kar verbatim; excerpt = meta persis
- Media: <daftar ID media baru + yang dipertahankan>
- Tautan: <N> tautan /blog/ baru, <N> dipertahankan, <N> dihapus (alasan)
- Verdict: <rumus §3.6.1> | Cek graf: LOLOS | QC live gate: <board, verdict>
- GSC antrean: #<nomor>
- Observasi P3: <daftar, terpisah>
```

## Lampiran C — Templat peta cakupan (salin ke folder draf)

```markdown
# Peta Cakupan — <judul artikel> (<slug>)

- Focus keyword:
- Otoritas dipetakan (3–5):
- Tanggal pemetaan:

## Peta

| # | Butir peta | Halaman otoritas | Ada di artikel | Pembeda |
|---|---|---|---|---|
| 1 | | | | |

## Angka cakupan

- Subtopik: tercakup / total = %
- Pertanyaan: terjawab / total = % (tidak terjawab: sebutkan + alasannya)

## Pembeda (satu kalimat)

-

## Daftar periksa §3.4 (centang + bukti letak)

- [ ] 3.4.1 Subtopik 100% —
- [ ] 3.4.2 Pertanyaan terjawab / dinyatakan —
- [ ] 3.4.3 Angka terverifikasi —
- [ ] 3.4.4 Satu visual per seksi/langkah —
- [ ] 3.4.5 Data penuh —
- [ ] 3.4.6 Versi cetak —
- [ ] 3.4.7 FAQ menutup peta —
- [ ] 3.4.8 Referensi primer/tepercaya —
- [ ] 3.4.9 Celah alat dipadankan —

## Verdict

- KOMPREHENSIF / LENGKAP / BELUM LENGKAP — <rumus §3.6.1>
```

## Lampiran D — Stempel sumber + cara sinkronisasi (bukti kemandirian)

Tiap bagian yang disalin dari dokumen lain dicatat di sini. Bila satu dokumen sumber berubah, R&D menyalin perubahan itu ke bagian yang bersangkutan dan memperbarui stempelnya di bawah ini. Pekerja TIDAK menyalin sendiri dari sumber.

| Bagian berkas ini | Dokumen sumber | Stempel (tanggal + md5) |
|---|---|---|
| §2.3 (keyword → judul → slug) | `~/workspace/rnd/standar-urutan-keyword-judul-url.md` | 3 Des 2026, md5 `2de0d88c` |
| §3 (uji komprehensif) | `~/workspace/your_files/standar-definisi-komprehensif.md` | 5 Des 2026, md5 `a522d426` |
| §4.2–4.7, §4.11 (format penulisan) | `~/workspace/rnd/format-penulisan-v2.1.md` | 29 Nov 2026, md5 `35e31b04` |
| §4.12 (anti-pola) | `~/workspace/your_files/standar-artikel-komprehensif.md` | 5 Des 2026, md5 `bd7ecbea` |
| §4.12.7 (bank kata) | `~/workspace/rnd/bank-kata-garuda.md` | 29 Nov 2026 |
| §4.12.8 (bank judul) | `~/workspace/rnd/bank-variasi-judul.md` | 5 Des 2026 |
| §5 (media) | `~/workspace/rnd/standar-media-pendukung-ilustrasi.md` | 1 Des 2026, md5 `1570e37192d0ce7a0743cbb0ae9c75fc` |
| §6 (tautan) | `~/workspace/your_files/seni-internal-link-building.md` + skill `seni-link-building` | 8 Des 2026 (Pasal 4.8); §6.7 DITULIS ULANG 8 Des 2026 ~13:31 — semua tautan internal manual |
| §7.2 (verifier) | checker-kanonik md5 `b5a3786a`; counter md5 `176f190d`; package-verifier md5 `db455d40` | 8 Des 2026 |
| §6.10 (cek graf) | `~/workspace/rnd/cek-graf/cek-graf-pra-put.py` | 8 Des 2026, md5 `2fb432988e668de7d03a679071379845` |
| §2.3.1a, §4.1.5, §4.3.5–4.3.6, §6.4.12, §7.4.7–7.4.11 (aturan rumah workspace) | `~/workspace/AGENTS.md` | 8 Des 2026 (aturan 28 Nov–8 Des 2026) |

## Lampiran E — Glosarium (semua istilah internal, satu kalimat per istilah)

| Istilah | Arti |
|---|---|
| LOLOS 0 | Verdict QC: 0 temuan wajib — refresh-nya lolos. |
| TIDAK LOLOS N | Verdict QC: N temuan wajib — harus diperbaiki. |
| Gate | Pemeriksaan QC. Gate draf = sebelum terbit; gate live = sesudah terbit. |
| Light re-gate | Gate ulang yang hanya memeriksa selisih (diff-only) — bukan seluruh artikel. |
| Lane | Jalur/antrean pemeriksaan QC (mis. lane-4); nomornya ada di board. |
| Board | Nomor antrean QC untuk satu pemeriksaan (mis. Board 829). |
| P3 / observasi P3 | Pelanggaran pra-ada (sudah ada sebelum refresh) — dicatat untuk gate penuh masa depan, BUKAN penghalang lolos refresh. |
| Checker kanonik | Alat pemeriksa kalimat duplikat/verbatim antara draf dan artikel lain. |
| Penghitung awalan | Alat hitung awalan kalimat (maks 2× di prosa, 3× di daftar). |
| Package verifier | Alat verifikasi paket instal (isi + media + tautan). |
| Cek graf | Alat cek keterjangkauan: memastikan refresh tidak memutus satu-satunya tautan masuk artikel lain. |
| SI | Server kerja (sorax/zubai) tempat instal Garuda dijalankan — bukan cloud browser. |
| REST | Antarmuka WordPress untuk membaca/menulis isi artikel lewat API (bukan lewat editor). |
| PUT / content.raw | Cara menyimpan isi artikel lewat REST: isi mentah (`content.raw`), bukan tampilan (`content.rendered`). |
| GSC | Google Search Console — tempat permintaan indeks artikel diajukan lewat antrean. |
| FIFO | Antrean urut masuk-keluar (first in, first out) — yang antre duluan dilayani duluan. |
| Yatim | Artikel tanpa tautan masuk dari artikel lain yang relevan. |
| Klaster | Kelompok artikel se-topik; artikel payung = artikel klaster yang menaungi topik itu. |
| Sub-klaster | Artikel anggota yang lebih sempit dari klaster (mis. satu merek dalam satu topik). |
| Jangkar | Teks yang diklik pada sebuah tautan. |
| "Baca juga:" | Baris tautan di akhir seksi, menunjuk ke artikel payung topik seksi itu. |
| Tautan kontekstual | Tautan di dalam kalimat badan artikel. |
| Excerpt | Ringkasan singkat artikel, tampil sebagai subtitle di bawah judul — harus sama persis dengan meta description. |
| Meta description | Deskripsi 140–160 karakter untuk hasil pencarian; wajib memuat focus keyword verbatim. |
| Slug | Alamat URL artikel (mis. `apa-itu-backlink`). |
| Focus keyword | Kata kunci utama artikel — ditentukan di awal dari riset, tidak pernah diubah agar cocok judul. |
| H1 / H2 / H3 | Judul utama artikel / judul seksi / sub-judul seksi. |
| Peta otoritas | Berkas yang memetakan 3–5 halaman otoritas teratas + apa saja yang mereka miliki. |
| Pembeda | Satu hal yang dimiliki artikel ini tetapi tidak dimiliki satu pun halaman otoritas di peta. |
| Bar kejujuran | Bagian yang mengakui mitos dan batas data (mis. "Apa yang Data Ini Tidak Katakan"). |
| Dapur redaksi | Kalimat tentang sejarah/proses editorial situs sendiri — dilarang di badan artikel. |
| Perangkat RANDOM | Gaya/ritme yang dipakai bergerombol di satu bagian lalu hilang berparagraf-paragraf — bukan penyebaran merata. |
| Bank kata / bank judul | Daftar variasi kata dan judul supaya tidak berulang di banyak artikel. |
| Backdate | Tanggal terbit yang dimundurkan ke belakang (1–14 hari) supaya tidak menumpuk di satu hari. |
| TERBIT.md | Berkas bukti per artikel: sudah terbit, terverifikasi live, gate QC, dan antrean GSC. |
| Nofollow | Atribut tautan yang menyuruh mesin pencari tidak mengikuti tautan itu — bukan untuk tautan internal. |
| JSON-LD / FAQPage | Data terstruktur di halaman (mis. skema FAQ) — diperiksa di dalam blok JSON-LD, bukan di teks halaman. |
| TOC | Daftar isi artikel. |
| Cron | Pekerjaan terjadwal yang berjalan otomatis (mis. refresh graf harian 06:00). |
| Room | Chat kerja per topik (Garuda Website, QC, SI, R&D). |
| MD5 | Sidik jari berkas — dua berkas dengan md5 sama berarti isinya identik. |
| Verbatim | Kata demi kata sama persis (tanpa diubah satu huruf pun). |
| Retensi | Kalimat lama yang tertinggal di draf baru tanpa ditulis ulang. |
| Orphan Referensi | Entri Referensi yang tidak dipakai di badan artikel. |

## Lampiran F — Contoh artikel yang sudah jadi (URL live, terverifikasi 8 Des 2026 ~13:34 WIB)

Buka dan baca artikel-artikel ini sebelum mengerjakan refresh pertama Anda. Inilah hasil akhir yang benar — bandingkan draf Anda dengan contoh ini, bukan dengan bayangan Anda sendiri. Semua URL di bawah ini diverifikasi live 8 Des 2026 ~13:34 WIB (REST publik, judul + tanggal modified cocok). Bila satu URL tidak bisa dibuka saat Anda membacanya, laporkan — jangan ganti dengan URL lain dari ingatan.

| Artikel | URL live | Mencontohkan |
|---|---|---|
| Video SEO | https://www.garuda.website/blog/apa-itu-video-seo/ | Refresh Kelompok A yang lolos gate live (Board 823); contoh perbaikan 6 tautan yang dikembalikan (Board 829) |
| Apa Itu TLD | https://www.garuda.website/blog/apa-itu-tld/ | Refresh Kelompok A (Board 822); tanggal terbit tetap seperti aslinya |
| Mobile First Indexing | https://www.garuda.website/blog/apa-itu-mobile-first-indexing/ | Refresh Kelompok A (Board 824) |
| Algoritma Google | https://www.garuda.website/blog/apa-itu-algoritma-google/ | Refresh Kelompok A (Board 827, sesudah perbaikan satu temuan) |
| Apa Itu Buyer Persona | https://www.garuda.website/blog/apa-itu-buyer-persona/ | Refresh mendalam (Board 828); penulis dipertahankan; tanggal terbit baru 2026-12-08 |
| Apa Itu Backlink | https://www.garuda.website/blog/apa-itu-backlink/ | Refresh yang lolos gate live lane-4 (6 Des 2026); contoh pembuka, Ringkasan di akhir, dan tautan internal yang hidup |
| Link Building: Panduan Komprehensif | https://www.garuda.website/blog/metode-link-building/ | Contoh terbaik tautan internal: 65 tautan blog (51 unik) + 8 tautan landing; jangkar bervariasi; 0 tautan render-time |
| Apa Itu Content Marketing | https://www.garuda.website/blog/apa-itu-content-marketing/ | Contoh penguatan artikel tipis (840 kata → 2.505 kata) |

## Riwayat putusan pemilik yang dicatat di standar ini

| Tanggal | Putusan | Letak |
|---|---|---|
| 4 Des 2026 ~23:58 | Gate draf Garuda DITIADAKAN; instal hanya lewat SI | §7.3, §7.5 |
| 8 Des 2026 ~00:37 | Refresh 14 definisi: langsung tayang, QC menyusul | §7.5 |
| 8 Des 2026 ~13:02 | Istilah definisi → halaman definisi dijadikan standar baku (Pasal 4.8) | §6.5.8 |
| 8 Des 2026 ~13:13 | Tanggal terbit refresh dibuat bervariasi, tidak mengikat | §2.2 |
| 8 Des 2026 ~13:15 | Refresh mendalam (satu tingkat) | §1.4 |
| 8 Des 2026 ~13:15 | Refresh hanya memperbaiki bagian yang disentuh; pelanggaran pra-ada dicatat P3 | §3.6.3 |
| 8 Des 2026 ~13:26 | Standar ini MANDIRI — termasuk internal link building dan lainnya | Header, §0.2, Lampiran D |
| 8 Des 2026 ~13:26 | Semua tautan internal manual; tidak ada lagi tautan otomatis (menggantikan Pasal 6 Seni ILB) | §6.7, §7.4.4 |
| 8 Des 2026 ~13:33 | Standar ditulis untuk awam / AI baru + URL contoh artikel yang sudah jadi | §0.3, Lampiran F |
| 8 Des 2026 ~17:22 | Artikel refresh WAJIB lebih lengkap dari Wikipedia Bahasa Indonesia tentang topik yang sama (Wikipedia dipetakan sebagai otoritas + pembeda) | §3.2.5 |
| 9 Des 2026 ~23:15 | Patokan komprehensif naik ke skala global: lampaui artikel terbaik dunia (cakupan + media) — Wikipedia hanya patokan minimum | §3.2.6, §3.6.1 |
| 9 Des 2026 ~23:24 | Pendalaman artikel yang sudah di-refresh + standar internal link building langsung + inventaris pilar/klaster/sub-klaster + taut silang | §3.7, §3.6.1 |
| 9 Des 2026 ~23:36 | Kebaruan: setiap refresh wajib menyesuaikan dengan perkembangan terbaru — khusus teknologi + tren terbaru — titik utama refresh | §3.8, §3.6.1 |
| 10 Des 2026 ~00:46 | §3.2.5 diperbaiki: Wikipedia BUKAN patokan komprehensif (bukan patokan minimum) — "lebih lengkap dari Wikipedia" dicabut; patokan adalah otoritas terbaik dunia (§3.2.6) + definisi otoritatif 5 Des 2026 | §3.2.5 |
