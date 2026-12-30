# Standar Garuda /stat — Sekali Baca untuk Agen Baru

**Status: BERLAKU.** Disusun ulang atas perintah pemilik 26 Desember 2026:
"Susun standar ini agar agen apa pun dapat menggunakan nya.. walaupun masih
baru." Formatnya wajib dapat ditindaklanjuti agen lain nanti tanpa bertanya
ulang hal yang sudah diputuskan di sini.

Dokumen ini satu-satunya pintu masuk kerja Garuda /stat. Agen yang baru
pertama kali menyentuh /stat cukup membaca dokumen ini dari atas ke bawah,
lalu bisa mengerjakan tugasnya. Bila ada keputusan pemilik yang lebih baru
dari dokumen ini, keputusan terbaru menang — dan dokumen ini wajib diperbarui
di GitHub pada hari yang sama, lalu ringkasannya dishare ke ruangan Garuda
/stat.

---

## 0. Mulai di sini (10 menit pertama agen baru)

1. **Apa ini.** Garuda /stat adalah situs statistik dwibahasa di
   `https://stat.garuda.website/` (kanonis tanpa `www`), bagian dari Garuda
   Website (`garuda.website`, blog di `/blog/`, tema di
   `themes.garuda.website`). Bukan Garuda Indonesia. Ruangan kerjanya
   terpisah dari Garuda Blog, Garuda Citizen, Neurolism, bordir/sablon, dan
   PBN — jangan campur merek, data, atau strategi antar-ruangan.
2. **Tujuan utama: tautan pulang.** /stat dibangun agar orang mengutip dan
   menyematkan (embed) data kita, dan setiap kutipan/embed membawa tautan
   kembali ke halaman /stat dan ke root Garuda Website. Fitur embed, CSV,
   sitasi siap salin, PDF edisi, dan arsip tahunan semua melayani tujuan
   ini. Kualitas data adalah caranya: angka primer, label metrik jelas,
   tanggal jelas — audiens tidak perlu disuruh mengutip; data yang penting
   membuat mereka mau melakukannya sendiri.
3. **Satu kalimat sistem.** News menangkap angka bertanggal; halaman
   Statistik adalah halaman hidup yang selalu diperbarui; Top 10 adalah
   peringkat satu metrik; payung (umbrella) merangkum angka utama dan
   menaut turun ke kluster; edisi tahunan mengarsipkan keadaan tiap tahun
   sebagai halaman online + PDF. Audiens melihat angka dan informasi, bukan
   proses editorial kita.
4. **Sebelum bekerja:** cek keadaan live dulu (URL polos, bukan hanya REST
   atau cache-bust). Jangan percaya ingatan, ringkasan lama, atau laporan
   agen lain tanpa verifikasi. Angka yang akan diterbitkan wajib dicek ke
   sumber primer pada hari bangun.
5. **Sesudah bekerja:** setiap pekerjaan live atau artikel sapuan wajib
   dishare URL-nya di ruangan Garuda /stat per artikel begitu selesai,
   untuk koreksi pemilik. Jangan menunggu seluruh gelombang selesai.
   Laporan selesai wajib berisi bukti: URL live, judul, meta, hasil QC,
   dan tangkapan mobile untuk pekerjaan visual. "Selesai" tanpa bukti live
   bukan selesai.
6. **Jangan berhenti di kegagalan pertama.** Satu rute login/akses/alat
   gagal → otomatis pakai alternatif sah berikutnya, tanpa menunggu
   diminta. Berhenti hanya bila semua alternatif sah sudah dicoba, lalu
   laporkan penghalangnya persis. Sebaliknya: jangan mengklaim berhasil
   yang belum terverifikasi — "belum terbukti" selalu lebih baik daripada
   klaim percaya diri yang salah.

### Glosarium (istilah yang dipakai di dokumen ini)

- **Kluster** — halaman Statistik satu topik (mis. statistik TikTok).
  Data lengkap, hidup, diperbarui terus.
- **News** — artikel berita satu angka/pertanyaan, bertanggal, jurnalistik,
  multi-sumber. Bukan duplikat kluster.
- **Top 10** — halaman peringkat; satu peringkat = satu metrik yang sama
  untuk semua baris.
- **Pilar** — halaman payung topik besar (mis. website teratas di dunia).
- **Payung tahunan** — laporan tahunan (mis. Digital Indonesia 2027):
  angka utama saja, menaut turun ke kluster, tidak mengkanibal kluster.
- **Edisi / arsip** — potret tahun tertentu dari kluster: halaman arsip
  online + PDF komprehensif, kanonis sendiri, tetap online selamanya.
  Arsip tahun berjalan dibuat di akhir tahun (§7).
- **Explorer** — penjelajah data interaktif di halaman (grafik/tabel yang
  bisa disematkan).
- **Metrik tertukar** — dua angka yang sering dikira sama padahal beda
  penggaris (mis. jangkauan iklan vs pengguna bulanan). Selalu dilabeli
  dan dipisahkan, tidak pernah dicampur jadi satu garis tren.
- **Kata kunci nyata** — frasa yang terbukti diketik orang di mesin
  pencari: disarankan autocomplete (Google/Bing Suggest), tampil di
  People Also Ask/"Orang lain juga bertanya", tampil di "Orang lain
  juga menelusuri"/penelusuran terkait SERP, atau terlihat di tangkapan
  SERP pemilik. Judul/frasa media atau kompetitor, kata kunci karangan
  penulis, dan kueri GSC milik sendiri **bukan** bukti kata kunci
  nyata (§5).
- **Rumah intent** — satu-satunya halaman yang berhak menjawab satu
  maksud pencarian: News untuk angka bertanggal spesifik, kluster
  hidup untuk intent evergreen tahun berjalan, edisi arsip untuk
  intent tahunnya (§5, gerbang kanibal).
- **Fokus News** — satu frasa kata kunci nyata yang menjadi target
  utama satu News (judul/meta/slug; anchor internal yang menunjuk
  ke News itu). Fokus News tidak boleh
  memakai kata kunci kluster yang didukung News itu, walau frasa
  kluster itu terbukti nyata di autocomplete; News menjangkau
  audiens dari kata kunci lain yang relevan isinya (§5).
- **Anchor keluar** — teks tautan dari satu halaman ke halaman/
  domain lain di luar halaman itu (sumber, media, kompetitor,
  ekosistem Garuda lain). Fokus keyword halaman itu sendiri
  tidak boleh menjadi anchor keluar, termasuk anchor yang
  memuat frasa fokus secara utuh (§3). Anchor internal yang
  menunjuk ke halaman ini memakai fokus keyword halaman ini —
  itu benar dan dipertahankan.
- **TANPA-BUKTI** — vonis audit long tail: sesudah seed yang wajar
  dicoba, tidak ada frasa nyata yang relevan dan lulus gerbang
  kanibal. Halaman tetap slug/fokus lama, seed yang dicoba dicatat;
  frasa tidak dikarang agar terlihat selesai (§5).
- **Sumber primer** — penerbit asli angka: perusahaan pemilik platform,
  BPS, APJII, Bank Indonesia, OJK, Kemendag, Kementerian UMKM, PANDI,
  BSSN, BAKTI/Komdigi, laporan investor. Panel (StatCounter, Ookla,
  Similarweb, GWI) boleh dipakai sebagai pelengkap **berlabel panel**.
  Kompetitor statistik (DataReportal/We Are Social/Meltwater, GoodStats,
  Databoks, dsb.) tidak pernah jadi sumber headline; disebut hanya untuk
  menjelaskan perbedaan definisi.

---

## 1. Struktur situs dan bahasa

- **Identitas situs terkunci (pemilik, 2026-12-29).** Nama situs
  `GARUDA /stat`. Tagline Pengaturan Umum: **Statistik Digital Indonesia
  & Dunia**; judul homepage ID `Statistik Digital Indonesia & Dunia –
  GARUDA /stat`, deskripsi `Data pengguna, demografi, dan peringkat
  platform digital Indonesia dan dunia.` Padanannya EN: **Digital
  Statistics: Indonesia & the World**; judul homepage EN `GARUDA /stat –
  Digital Statistics: Indonesia & the World`, deskripsi `User data,
  demographics, and digital platform rankings for Indonesia and the
  world.` Identitas ini satu bunyi di judul/meta/OG/Twitter homepage dua
  bahasa, schema WebSite (`alternateName` per bahasa), dan kalimat
  identitas About/Tentang. Bunyi lama `Statistics Website & Data
  Statistics` dan `Situs Statistik & Data Statistik Indonesia` tidak
  dipakai lagi di tempat identitas. Logo `GARUDA /stat` dan payung
  tahunan Digital Indonesia 2027 tidak berubah oleh identitas ini.
- EN: home `/`, statistik `/statistics/`, News `/news/`, Top 10 `/top-10/`,
  pilar `/best-websites-in-the-world/`.
- ID: home `/id/`, statistik `/statistik/`, News `/berita/`, Top 10
  `/10-teratas/`, pilar `/website-teratas-di-dunia/`.
- Tanpa plugin multibahasa; pasangan bahasa diatur meta tema. Penukar
  bahasa wajib menuju artikel pasangannya, tidak pernah ke homepage bahasa
  lain. **Bila pasangan tidak ada, pilihan bahasa lain tidak tampil sama
  sekali.**
- Halaman Indonesia-spesifik boleh berdiri sendiri tanpa versi Inggris
  (mis. domain `.id`, IMDI, pembelajaran online). Statistik global/
  internasional berbahasa Inggris **wajib** punya pasangan Indonesia.
- Versi global (EN) tidak berkepentingan dengan Indonesia: tidak ada seksi
  daftar Indonesia terpisah di halaman EN, kecuali peringkat global yang
  memang memuat Indonesia sebagai baris peringkat.
- "Dampak bisnis Indonesia" hanya ada di News versi Indonesia, tidak
  pernah di versi Inggris/global.
- Homepage adalah payung juga: kartu statistik otomatis dari halaman
  Statistik terbit sebahasa, angka hari ini/terbaru/naik-turun otomatis
  dari meta News, baris Top 10 dari arsip. Judul/deskripsi situs wajib
  menyebut apa situs ini — "situs statistik / statistics website" — bukan
  frasa audiens atau frasa dapur ("setiap sumber disebut nama" dilarang).
  Homepage tidak boleh mengkanibal kata kunci artikel.

## 2. Sumber dan angka (aturan paling keras)

1. **Satu level dengan kompetitor, lalu lebih baik.** Kalau kita mengutip
   kompetitor, tidak ada alasan audiens lebih percaya kita. Headline wajib
   dari sumber primer yang sama levelnya dengan yang dipakai kompetitor,
   disajikan lebih jelas: label metrik, penyebut (denominator), periode,
   tanggal rilis, penerbit.
2. **Setiap angka membawa labelnya:** nilai, metrik persisnya, penyebut,
   periode/tanggal data, penerbit. Angka tanpa label metrik tidak boleh
   tampil. Contoh benar: "160 juta+ pengguna bulanan, klaim TikTok Q1
   2025". Contoh salah: "pengguna TikTok 240 juta" tanpa menyebut itu
   jangkauan iklan.
3. **Bila perusahaan tidak menerbitkan angka Indonesia, katakan itu apa
   adanya** di halaman, lalu beri angka terukur terdekat yang berlabel
   (mis. survei APJII). Jangan mengarang angka negara.
4. **Metrik berbeda tidak disambung.** Tren tahun-ke-tahun hanya dari
   penggaris yang sama; bila penggaris berganti atau alat merevisi
   hitungan, tampilkan sebagai bacaan terpisah berlabel per baris.
5. **Registri metrik untuk payung:** setiap angka headline payung wajib
   punya baris registri (nilai, penyebut, periode, tanggal rilis,
   penerbit, URL primer, definisi, kluster tujuan, jadwal update,
   pemeriksa). Tidak ada baris registri = angka tidak boleh masuk payung.
6. **Referensi:** bernomor urut tanpa celah/kosong, tanpa nomor manual
   ganda, tanpa kalimat dapur. **Setiap butir Referensi wajib bertautan
   hidup ke sumbernya** (sumber primer; bila sumber persisnya tidak
   publik, tautkan laporan bernama terdekat dan catat apa adanya di
   laporan kerja, bukan di halaman). Tanggal akses dicantumkan.
   Judul sumber yang sama dengan atau memuat utuh fokus keyword
   halaman ini tidak dijadikan anchor Referensi: judul tetap
   teks biasa, tautan diletakkan pada nama penerbit/tanggal
   agar atribusi akurat (§3, anchor keluar).
7. **Tidak ada baris "Sumber:" di bawah tabel.** Sumber hidup di Referensi
   bertanggal di akhir halaman (Statistik) atau ditaut di badan (News).
8. **Nama sumber wajib cocok dengan tautannya (QC nama sumber, pemilik
   26 Desember 2026).** Media yang disebut sebagai pelapor — "X
   melaporkan", "dilaporkan X", "menurut X", anchor persis nama media,
   atau "via X" di meta sumber — wajib menaut ke domain media itu
   sendiri. Menyebut ANTARA sambil menaut Validnews/Investor.id adalah
   kegagalan, walau beritanya tentang hal yang sama; sebut media yang
   benar-benar diterbitkan tautan itu, dan periksa tanggalnya di
   halaman tujuan (bukan tanggal kejadian). Sindikasi ditulis
   eksplisit: hub yang menerbitkan ulang media lain disebut di anchor,
   mis. "ANTARA, via Jawawa, reported…" dan "CNBC Indonesia via
   Jawawa" — nama asal tanpa hub-nya gagal QC. Pemilik data yang
   tautannya ke media pelapor wajib menyebut keduanya: "estimasi
   Sensor Tower yang dilaporkan PPC Land", "riset Jakpat yang
   dilaporkan IndoTelko", bukan pemilik data saja. Sebelum publish
   dan sebelum share URL, jalankan pemeriksa mesin
   `cek-nama-sumber.py` di repo standar ini pada draf HTML
   (`python3 cek-nama-sumber.py draf-id.html draf-en.html`); keluar 1
   = gagal = tidak boleh publish. Peringatan pemilik-data wajib
   dibaca pemeriksa terpisah dan dibetulkan atau dicatat alasannya.
   Sapuan berkala: jalankan mode `--semua-json` pada inventaris REST
   seluruh halaman; hasil 26 Desember 2026: 422 halaman, 11 gagal
   dibetulkan live, tanggal terbit tidak berubah.
9. **Bahasa audiens:** jangan menyuruh audiens mengutip. Tulis "membaca
   dengan benar", bukan "mengutip dengan benar". Label fitur boleh
   menyebut sitasi sebagai benda ("Kutipan siap tempel", "Salin sitasi"),
   bukan perintah. Jangan pernah mengklaim "jujur/honest" tentang diri
   sendiri di /stat — biarkan angka, label, sumber, dan tanggal yang
   bicara.

## 3. Penulisan umum (semua jenis halaman)

- **Verdict dulu.** Pembuka menjawab intent dan memberi vonis/angka utama
  segera; tidak ada pembuka definisi kaku, tidak ada "Artikel ini
  membahas…", tidak ada label "Ringkasan."/"Summary.".
- **Hero verdict bombastis (pemilik, 26 Desember 2026).** Kalimat di
  bawah judul hero halaman Statistik/Top 10/pilar wajib lebih bombastis
  dan mendorong orang ingin tahu lebih, dan mengandung kata kunci
  halaman. Keluhan pemicunya: bahasa hero lama janggal karena dipadatkan
  sampai kalimat patah. Aturan pakainya:
  - **16–32 kata, kalimat utuh subjek-predikat.** Jangan memadatkan
    sampai kalimat patah atau kata penghubung hilang demi ringkas; bila
    tidak muat, tulis ulang kalimatnya, bukan memotongnya.
  - **Mengandung kata kunci fokus halaman secara alami**, bukan
    stuffing. Halaman edisi arsip memuat kata kunci + tahun edisinya.
  - **Ada ketegangan, kontras, atau pertanyaan pemancing** yang membuat
    pembaca ingin lanjut membaca. Polanya bervariasi antarhalaman:
    tidak semua diakhiri tanda tanya, tidak satu templat untuk semua.
  - **Hanya fakta dari halaman itu sendiri.** Angka/metrik yang disebut
    tetap berlabel benar — jangkauan iklan bukan pengguna; label metrik
    tidak pernah ditukar demi terdengar bombastis (§2.2).
  - Tanpa kata "jujur/honest" tentang kita, tanpa menyuruh mengutip
    (§2.9). Nama sumber tidak masuk verdict; sumber hidup di caption
    dan Referensi (§2.6–2.7).
  - Contoh disetujui pemilik: "WordPress masih menguasai Indonesia dan
    dunia, tapi angkanya turun sepanjang 2026. Siapa yang mulai
    menggerusnya?"
- **Bahasa manusia ke pembaca (pemilik, 28 Desember 2026).** Pemilik
  menemukan di statistik Tokopedia: "Catatan News bertanggal menjaga
  sumber, periode, dan peringatan tetap bersama", lalu berkata:
  "Catatan news bertanggal, itu janggal.. Gunakan bahasa manusia
  saja". Istilah dapur redaksi boleh hidup di dokumen standar ini,
  tetapi **tidak boleh tampil ke pembaca** — di prosa, judul bagian,
  anchor, caption, meta, hero, explorer, tabel, maupun Referensi.
  Kata yang tampil ke pembaca:
  - ID: berita terkait (bukan Catatan News/News bertanggal/posting
    News bertanggal); halaman yang terus diperbarui / halaman utama
    (bukan halaman hidup); angka utama (bukan angka kepala);
    ukuran/metrik (bukan penggaris); dasar perhitungan — persentase
    itu dari apa (bukan penyebut); keterangan definisi / arti istilah
    di halaman ini (bukan berlabel/labelnya/label metrik/Label di
    halaman ini); platform iklan (bukan alat iklan); data/angka
    (bukan bacaan); dilengkapi sumber / ditampilkan bersama
    sumbernya (bukan membawa sumber); menempatkan (bukan menaruh);
    lisensi berbayar (bukan kursi berbayar); kelompok usia (bukan
    pita usia); jumlah orang (bukan jumlah kepala/satuan jiwa);
    halaman statistik terkait (bukan kluster ke pembaca).
  - EN: related news article (not dated news post/note/record);
    page we keep updated / main page (not living page); main figure
    (not headline number); measure/metric (not ruler); base — what
    the percentage is of (not denominator); definition / what the
    terms on this page mean (not labelled/metric label/labels on
    this page); advertising platform (not ad tool); figure/data
    (not reading); shown with its source (not carries its source);
    paid licences (not paid seats); age group (not age band);
    number of people (not headcount); related statistics page
    (not cluster page).
  - Kalimat janggal ditulis ulang utuh, bukan hanya ganti kata:
    "menjaga sumber, periode, dan peringatan tetap bersama" ->
    "mencatat sumber, periode, dan catatan pentingnya sekaligus";
    "menetapkan angka itu pada waktunya" -> "mencatat angka itu
    sesuai tanggal rilisnya"; "sisa sunyi" / "diremehkan domain"
    -> sebut persis yang tidak terhitung dan akibatnya. Kata kerja
    benda mati yang janggal (menjaga/menahan/memegang/duduk/
    berdiri/melawan untuk angka) diganti kata kerja manusiawi.
  - Halaman arsip edisi tidak boleh mengaku terus diperbarui:
    "Edisi ini disimpan apa adanya; angka terbarunya tampil di
    halaman utama." Salinan teks halaman utama di arsip wajib
    disesuaikan, bukan dibiarkan.
  - Sapuan bahasa wajib menjangkau **seluruh** konten: ID+EN,
    hidup+arsip, Statistik+News+Top 10+legal, termasuk meta dan
    explorer. Sapuan 27 Desember 2026 hanya menjangkau ID hidup +
    News ID, sehingga arsip ID dan seluruh EN tetap janggal sampai
    sapuan 28 Desember 2026 (687 konten diaudit, 679 berubah).
  - Gerbang QC bahasa: pemeriksa terpisah menghitung sisa istilah
    dapur di teks tampil (di luar judul sumber/nama resmi) dan
    memvonis contoh kalimat per halaman; sisa istilah inti bukan
    nol = belum selesai. Angka, href, tanggal terbit, dan nama
    sumber tidak berubah oleh sapuan bahasa.
- **Paragraf maksimal 35 kata** di /stat. Variasi organik, tidak berpola
  satu-kalimat-per-paragraf. Pengecualian: jawaban FAQ, butir Referensi,
  tabel, caption.
- **Long tail = kata kunci nyata, diriset dulu, lalu dioptimasi natural
  di badan artikel** — termasuk halaman yang sudah live bila disapu.
  Pemilik, 27 Desember 2026 dini hari: "saya ingin kata kunci nyata di
  ketik orang di mesin pencari". Setiap kueri target wajib terbukti
  nyata dari autocomplete, People Also Ask/"Orang lain juga bertanya",
  "Orang lain juga menelusuri"/penelusuran terkait SERP, atau tangkapan
  SERP pemilik, dan buktinya dicatat (jenis bukti, seed/kueri pemicu,
  frasa persis, tanggal panen, locale) — definisi, langkah panen, dan
  contoh lulus/gagal lengkap di §5. **GSC bukan alat riset kata kunci
  baru**: GSC hanya menunjukkan kueri yang sudah kita miliki, jadi GSC
  hanya untuk pengukuran sesudah publish (28 hari). Judul/frasa media
  atau kompetitor hanya petunjuk topik/angka, tidak pernah disebut
  kata kunci target sebelum terbukti di autocomplete/PAA/terkait.
  Tidak ada stuffing, tidak ada kueri karangan, tidak ada skor/volume
  karangan. Tiap maksud pencarian diberi satu rumah intent (§5):
  judul/meta, judul bagian, tabel, FAQ, atau anchor internal halaman
  pemilik intent itu — bukan frasa ditumpuk dan bukan dua halaman
  mengejar intent yang sama.
- **Judul Statistik pola SERP:** `[Statistik/Data Pengguna + topik +
  tahun]: [angka utama + metrik]`. Kata kunci fokus di depan, ada power
  word/angka yang dipenuhi isi, tanpa clickbait murahan ("Mengejutkan",
  "Wajib Tahu"), tanpa pembuka "Berapa". Meta description SEO + layak
  klik, sedikit bombastis, ada power word.
- **Judul News jurnalistik berisi angka, tanpa nama sumber di judul —
  kecuali nama sumber itu sendiri intent pencarian nyata.** Nama
  sumber boleh masuk judul/slug News hanya bila frasa persis
  sumber+topik terbukti disarankan autocomplete/PAA/terkait,
  relevan dengan isi/angka utama News, dan lulus gerbang kanibal
  (mis. `napoleoncat instagram indonesia 2026`, §5). Bila nama
  sumber bukan intent pencarian, aturan lama berlaku penuh: nama
  sumber tidak di judul News, hidup di badan/caption/tautan.
- **Slug dari kata kunci fokus.** Slug Top 10 tanpa angka "10" karangan di
  tengah; slug edisi memuat tahunnya.
- **Tanggal terbit mengikuti tanggal data/peristiwa dan divariasikan**
  dalam gelombang agar tidak terlihat konten massal. Tidak memalsukan
  tanggal peristiwa. Sapuan perbaikan (tautan, CSV, label) **tidak**
  mengubah tanggal terbit; tanggal naik hanya untuk perubahan substansial
  yang dicatat satu baris.
- **Tautan internal kontekstual saja.** Tidak ada kotak "Baca juga/Read
  also" di /stat. Angka menaut ke halaman Statistiknya; kluster dan pilar
  menaut dua arah; penyebutan sumber menaut ke News lalu keluar ke sumber
  asli. Tautan statistik tidak pernah menunjuk artikel statistik Blog
  lama — selalu ke /stat. Istilah penting yang punya halaman sendiri
  wajib tertaut pada kemunculan pertamanya yang bermakna.
- **Fokus keyword bukan anchor tautan keluar (aturan baku seluruh
  situs, pemilik 27 Desember 2026).** Pemilik: "Aturan baku.. fokus
  keyword tidak boleh jadi anchor teks untuk tautan keluar.." lalu
  "Masukkan standar untuk seluruh situs." Di /stat bunyinya:
  - **Definisi.** Fokus keyword halaman itu sendiri — frasa target
    judul/slug/meta halaman tersebut (kluster, News, Top 10, pilar,
    payung, edisi) — tidak boleh menjadi anchor teks tautan keluar:
    tautan ke domain mana pun di luar halaman itu, termasuk sumber
    data, media, kompetitor statistik, dan ekosistem Garuda (root/
    blog/themes/layanan). Anchor yang memuat frasa fokus secara
    utuh juga dilarang, bukan hanya yang persis sama; beda huruf
    besar-kecil tetap dihitung sama.
  - **Alasan.** Anchor fokus keyword adalah sinyal relevansi
    terkuat; memberikannya ke halaman orang lain menguatkan
    pesaing/sumber untuk kata kunci kita sendiri. Fokus keyword
    dipakai untuk judul, slug, meta, H2/FAQ halaman ini, dan
    anchor tautan internal yang menunjuk ke halaman ini.
  - **Cara benar.** Sumber tetap dinamai dan ditaut di badan —
    standar News multi-sumber (§5) dan Referensi bertautan hidup
    (§2.6) tidak berubah — anchor diganti frasa deskriptif spesifik
    sumber/peristiwa/tanggal. Contoh gagal (kasus pemicu pemilik):
    News `digital-2027-global-overview-report-pengguna-internet-`
    `tiongkok-india-indonesia-keempat`, fokus `digital 2027 global
    overview report` dipakai sebagai anchor tautan keluar ke
    DataReportal di badan artikel. Contoh lulus: anchor sudut
    laporan + penerbit (+ bulan terbit terverifikasi), mis.
    "laporan DataReportal tentang pengguna internet Tiongkok,
    India, dan Indonesia" — sumber tetap tertaut, fokus keyword
    tidak diserahkan.
  - **Referensi.** Judul sumber yang sama dengan atau memuat utuh
    fokus keyword tidak dijadikan anchor; judul tetap teks biasa,
    tautan pada nama penerbit/tanggal (§2.6).
  - **Batas.** Anchor internal ke halaman /stat lain memakai fokus
    keyword halaman tujuan itu benar dan wajib dipertahankan
    (kluster→News berintent bertanggal, News→kluster berintent
    kluster, §5); yang dilarang hanya fokus halaman sendiri
    sebagai anchor keluar. Nama sumber boleh di judul/slug bila
    nama sumber itu intent pencarian nyata terbukti (pengecualian
    NapoleonCat/DataReportal §3/§5) — aturan anchor ini tidak
    membatalkannya: nama sumber di judul sah, fokus keyword
    sebagai anchor keluar tetap dilarang.
- **Tautan layanan jangan memaksa di tempat tidak relevan (pemilik,
  26 Desember 2026 malam).** Pemicunya paragraf News pembelajaran online
  yang ditempeli jasa SEO — pemilik: "Ini terlalu memaksa", lalu
  "Tautan jangan memaksa di tempat tidak relevan, masukkan standar."
  Akar masalahnya: bunyi lama "satu tautan layanan alami bila relevan,
  tidak dipaksa" ditafsir sapuan sebagai kuota wajib tepat satu di
  semua halaman, memakai paragraf templat generik. Aturan penutup
  celah tafsir itu:
  - **Nol tautan layanan adalah hasil yang benar** bila topik artikel
    tidak relevan dengan layanan mana pun. Tidak ada kuota
    tepat-satu-per-artikel. QC tidak boleh menggagalkan artikel karena
    nol tautan layanan, dan tidak boleh memaksa menambah demi angka.
    Maksimal satu bila lulus uji di bawah — bukan target yang harus
    dicapai.
  - **Uji relevansi sebelum menaut, ketiganya wajib lulus
    (ditajami pemilik, 28 Desember 2026 23:10 WIB):**
    (a) **topik halaman ini memang wilayah layanan itu** — halaman
    membahas hal yang layanan itu kerjakan, bukan sekadar
    bersinggungan kata atau sama-sama soal bisnis/penjualan;
    (b) **titiknya adalah titik ketertarikan pembaca** — pembaca
    artikel ini wajar butuh layanan itu tepat pada titik ini,
    bukan di paragraf tempelan yang dibuat-buat untuk menampung
    tautan; (c) **paragrafnya pengamatan nyata, bukan tempelan** —
    menyebut kaitan spesifik dengan topik/angka artikel ini dan
    tanpa tautan pun tetap memberi nilai ke pembaca, bukan kalimat
    generik yang bisa ditempel ke artikel mana pun.
    Gagal satu saja = jangan taut; catat alasan lewatinya di laporan/
    registri, itu hasil sah, bukan kekurangan. **Relevansi
    mendahului bingkai:** uji ini diputuskan lebih dulu, sebelum
    pola bingkai pengalaman di bawah dipertimbangkan — bingkai
    yang benar tidak pernah menyelamatkan tautan yang tidak
    relevan, dan nol tautan layanan tetap hasil yang benar.
  - **Paragraf templat generik dilarang.** Pola terlarang antara lain:
    "Kami sering melihat bisnis membaca angka besar lalu berhenti di
    kagum. Yang membedakan hasil adalah eksekusi, dan [layanan] adalah
    salah satu pintu masuk yang paling sering kami pakai bersama
    klien." dan "Di titik keputusan itu, [layanan] membantu …" yang
    ditempel berganti nama layanan saja. Kalimat layanan yang sah
    spesifik topik, suara "kami" (bukan "saya") di /stat, dibungkus
    pengalaman/keputusan nyata yang nyambung dengan angka artikel,
    bukan promo recehan.
  - **Contoh tidak relevan — jangan ditempeli jasa SEO:** statistik
    pembelajaran online, televisi, pinjaman online, QRIS/dompet
    digital, game, streaming, smartphone, demografi/populasi.
    **Contoh relevan:** statistik SEO/pencarian → jasa SEO; harga
    backlink/link building → backlink; CMS/WordPress/hosting/website
    → jasa web; biaya iklan → jasa iklan; konten/copywriting →
    penulis konten. Di luar contoh ini, uji (a)–(c) yang memutuskan,
    bukan kemiripan kata.
- **Tautan layanan tanpa kesan promosi (pemilik, 28 Desember 2026
  malam; ditajami 23:10 WIB).** Pemicunya paragraf keputusan Top 10
  e-commerce yang berbunyi klaim orang ketiga — pemilik: "Hindari
  kesan promosi", lalu memberi pola finalnya sendiri. **Bingkai
  pengalaman hanya untuk tautan yang sudah lulus uji relevansi
  tiga bagian di atas.** Relevansi mendahului bingkai: paragraf
  berbunyi "biasanya sebagai salah satu ..." di halaman yang
  topiknya bukan wilayah layanan itu tetap tautan memaksa, sehalus
  apa pun bunyinya — perbaikannya hapus paragraf/tautannya, bukan
  menghaluskan bingkainya. Tautan layanan yang lulus uji relevansi
  wajib dibingkai sebagai pengalaman rendah hati:
  - **Pola wajib:** "biasanya sebagai salah satu [peran] di
    Indonesia, kami ..." diikuti pengamatan atau pekerjaan nyata
    yang spesifik konteks halaman itu (angka/topiknya), suara
    "kami". Kata "biasanya" dan "salah satu" adalah intinya:
    pengalaman praktik, bukan klaim jualan. EN global: pengalaman
    tanpa lokasi, mis. "In our work as SEO consultants, we
    usually ..." — nol kata "Indonesia" di halaman Inggris global.
    Variasikan pembuka dan kata kerja pengamatannya antarhalaman;
    jangan satu templat identik disapu ke semua halaman.
  - **Dilarang:** klaim generik orang ketiga ("Di titik itu
    konsultan SEO membantu ...", "That is where an SEO consultant
    helps ...", "[peran] mengurus ..."), klaim kebutuhan
    ("biasanya membutuhkan konsultan SEO ..."), dan ajakan jualan
    langsung ("bila Anda ingin ...", "lihat layanan ...", "di
    sini").
  - **Contoh gagal (versi lama pemicu):** "Marketplace menyewa
    panggung; pencarian Google di luar marketplace adalah aset
    yang dimiliki sendiri. Di titik itu konsultan SEO membantu
    penjual ditemukan pembeli yang sedang membandingkan."
  - **Contoh lulus (teks final pemilik, live di
    e-commerce-paling-banyak-dikunjungi):** "Marketplace menyewa
    panggung; pencarian Google di luar marketplace adalah aset
    yang dimiliki sendiri. Di titik ini, biasanya sebagai salah
    satu konsultan SEO di Indonesia, kami membantu penjual
    ditemukan pembeli yang sedang membandingkan." Lulus karena
    halaman Top 10 e-commerce itu membahas kanal penemuan penjual
    dan pembeli yang membandingkan — pencarian memang wilayah
    layanannya, titiknya titik keputusan pembaca.
  - **Contoh gagal relevansi (koreksi pemilik, 28 Desember 2026
    23:10 WIB, News survei APJII Shopee):** "Biasanya sebagai salah
    satu konsultan SEO di Indonesia, kami melihat toko yang
    ditemukan lewat pencarian tetap butuh katalog rapi ..." —
    beritanya soal pilihan responden marketplace dan konten TikTok
    Shop, bukan soal pencarian Google/SEO; topik halaman bukan
    wilayah konsultan SEO, titiknya bukan titik ketertarikan
    pembaca berita itu, dan paragrafnya tempelan untuk menampung
    tautan. Bingkai pengalamannya benar, relevansinya gagal —
    hasil benarnya nol tautan layanan di News itu.
  - **Rotasi peran layanan menurut relevansi topik (pemilik,
    29 Desember 2026 10:03 WIB: "Mengapa tautan semua ke layanan
    konsultan SEO? Kita punya beberapa layanan?").** Konsultan SEO
    BUKAN peran bawaan. Topik halaman menentukan peran dan halaman
    layanan: pencarian/SEO umum dan visibilitas jawaban AI ke jasa
    SEO (/jasa-seo/); konsultan SEO (/jasa-seo/konsultan/) hanya
    bila konteksnya konsultasi/strategi (peta kanal, daftar
    pertimbangan pembeli); backlink/link building ke hub /backlink/
    dan guest post ke /guest-post/ di titik ketertarikan;
    website/WordPress/CMS/domain ke jasa web (/jasa-web/) atau web
    developer (/web-developer/), keamanan/pembaruan ke maintenance
    (/maintenance/), portal berita ke /jasa-web/portal-berita/;
    konten/copywriting/video ke jasa penulis (/content-writer/);
    iklan Meta/segmentasi audiens ke jasa iklan Facebook Ads,
    iklan pencarian/CPC ke jasa iklan Google Ads. Platform iklan
    halaman harus cocok dengan layanan iklannya (halaman TikTok/
    YouTube bukan Facebook Ads). Halaman tanpa relevansi layanan
    tetap nol tautan. Audit distribusi per tujuan dilakukan tiap
    sapuan tautan layanan; satu peran mendominasi tanpa alasan
    topik adalah temuan QC.
  - **Peta topik ke layanan terkunci sebelum menulis (pemilik,
    31 Desember 2026 03:30 WIB).** Pemicunya News We Are Social
    media sosial beranchor "penyedia jasa SEO" — pemilik: "Media
    sosial tidak relevan dengan jasa SEO. Tapi relevan dengan
    layanan ads." Pasangan topik-peran-destinasi diputuskan dan
    ditulis di brief tiap artikel SEBELUM menulis, bukan dipilih
    saat paragraf keputusan ditulis: media sosial/segmentasi
    audiens/jangkauan iklan ke layanan iklan (Meta ke Facebook
    Ads, pencarian/CPC ke Google Ads, platform halaman cocok
    layanan iklannya); pencarian/SEO/visibilitas jawaban AI ke
    jasa SEO; website/WordPress/CMS/domain ke jasa web atau web
    developer; konten/copywriting/video ke content writer;
    backlink/link building ke backlink, guest post ke guest
    post; strategi/konsultasi/peta kanal ke konsultan SEO;
    keamanan/pembaruan ke maintenance; portal berita ke portal
    berita. Topik di luar peta atau tanpa pasangan relevan = nol
    tautan layanan. Brief wajib menyebut tiga hal: topik
    halaman, peran layanan, destinasi persisnya. Pemeriksa wajib
    memvonis pasangan topik-peran-destinasi itu eksplisit per
    artikel dan MENGGAGALKAN pasangan yang salah walau bingkai
    kalimatnya alami dan tidak promosi — alami tidak menutupi
    salah peran. Audit distribusi peran dilakukan per topik tiap
    sapuan: tabel topik x peran x destinasi, peran yang muncul
    di topik bukan wilayahnya adalah temuan QC walau jumlahnya
    satu.
  - **Dua keluarga bingkai + bank ide (pemilik, 30 Desember 2026
    23:34–23:37 WIB).** Pemicunya paragraf keputusan statistik
    Messenger: "Kami menjalankan jasa iklan Facebook Ads dari
    segmen usia dan minat yang terukur" — pemilik: "Mengapa masih
    terkesan promosi?" Klaim menjalankan jasa langsung dilarang
    ("Kami menjalankan/mengerjakan [jasa] ...", "We run/deliver/
    manage ...", "Pengujian itu bagian dari jasa ... yang kami
    kerjakan"). Subjek kalimatnya data, pekerjaan mengukur, atau
    observasi — bukan klaim menjual jasa. Tautan pada frasa
    layanan/pekerjaan yang relevan. Dua keluarga dipakai
    bergantian sesuai topik halaman, kata divariasikan per
    konteks, jangan satu templat seragam:
    1. "Kami di Garuda Website biasanya menggunakan data ini
       untuk [pekerjaan relevan]. Data ini berguna sebagai
       [manfaat konkret dari konteks halaman]." Contoh lulus
       (live statistik Messenger): "Kami di Garuda Website
       biasanya menggunakan data ini untuk layanan kampanye
       iklan kami. Data ini berguna sebagai pembanding ukuran segmen
       Messenger sebelum anggaran kampanye dibagi."
    2. "Sebagai perusahaan yang menyediakan layanan [layanan
       relevan], kami dapat mengukur [hal yang diukur dari data
       halaman] dan menyusun strategi berdasarkan data ini."
    Bank ide bingkai, dipakai bergiliran disesuaikan topik,
    subjek data/pekerjaan/observasi: (1) data sebagai alat ukur
    awal sebelum keputusan; (2) angka ini yang kami buka pertama
    saat klien bertanya pasar; (3) dari data ini terlihat segmen
    yang layak dikejar dan yang dibiarkan; (4) angka ini
    mengubah cara kami menyusun prioritas; (5) di lapangan angka
    sebesar ini sering menipu bila basisnya tidak dibaca; (6)
    data ini kami pakai membandingkan janji platform dengan
    jangkauan nyata; (7) keputusan anggaran biasanya mulai dari
    tabel ini bukan dari tebakan; (8) angka ini penanda kapan
    strategi harus digeser; (9) kami membaca data ini bersama
    data penjualan klien sebelum menyentuh kampanye; (10) tabel
    ini yang memisahkan audiens besar dari audiens yang membeli.
    Anchor layanan eksplisit tetap ada — "layanan kami",
    "layanan kampanye iklan kami", "kampanye iklan bagi klien"
    (EN "our ... services") — yang dijaga bingkai kalimatnya:
    data/pekerjaan mengukur, kontekstual, alami, tidak terkesan
    promosi (pemilik, 30 Desember 2026 23:42–23:43 WIB).
  - **Anchor peran menunjuk halaman peran itu sendiri** bila ada
    (konsultan SEO → /jasa-seo/konsultan/, bukan /jasa-seo/ umum);
    anchor tidak boleh memakai fokus keyword halaman sendiri
    untuk tautan keluar (aturan di atas).
  - **Gerbang QC:** pemeriksa terpisah dari penulis wajib memvonis
    eksplisit **dua hal terpisah** tiap paragraf bertautan layanan
    sebelum artikel/batch dilaporkan selesai: (1) **relevansi**
    tiga bagian di atas — topik halaman wilayah layanan itu,
    titiknya titik ketertarikan pembaca, paragrafnya pengamatan
    nyata bukan tempelan; (2) **kesan promosi** bingkainya.
    Lulus kesan promosi tidak menutupi gagal relevansi, dan
    sebaliknya; pasangan topik-peran-destinasi dari peta terkunci
    di atas divonis eksplisit dan salah pasangan menggagalkan
    walau bingkainya alami. Satu paragraf gagal salah satunya = gagal;
    perbaiki dulu — gagal relevansi diperbaiki dengan menghapus
    tautan/paragrafnya (nol tautan layanan hasil benar), bukan
    menghaluskan bingkai.
- **Data kompetitor tidak digunakan sama sekali; kompetitor tidak
  ditaut; referensi hanya resmi dan otoritas (pemilik, 28 Desember
  2026 malam, ditajami 23:07 WIB; diperluas 29 Desember 2026
  00:12–00:13 WIB).** Pemilik: "Saya tidak mau anda menautkan ke
  kompetitor.. seedbacklink itu kompetitor", lalu "Sumber
  referensi, hanya dari situs resmi dan otoritas", lalu
  penajamannya: "Jangan gunakan data seedbacklink", lalu
  "Bersihkan seedbacklink dari arsip juga" dan "Bukan hanya
  seedbacklink. Seluruh situs kompetitor juga ya".
  - **Data kompetitor TIDAK digunakan sama sekali di /stat** —
    bukan hanya tidak ditaut, dan **termasuk arsip edisi beku**
    (Desember 2026, 2025, 2024, semua bahasa) serta PDF/CSV/embed
    turunannya. Arsip yang dibersihkan tetap label edisi dan
    tanggal terbitnya, ditambah catatan koreksi singkat
    berbahasa manusia — arsip tidak berubah diam-diam.
  - **Definisi kompetitor terkunci:** situs Indonesia niche
    digital marketing; agensi/penyedia jasa sejenis (SEO,
    backlink, web, iklan); vendor hosting/domain Indonesia;
    marketplace jasa/direktori agensi; media niche digital
    marketing yang bermonetisasi jasa/kursus/afiliasi. Uji:
    klik bisa berakhir membeli jasa sama dari orang lain =
    kompetitor. Contoh jelas: seedbacklink, backlinkku.id,
    penjual backlink Indonesia lain, marketplace jasa, agensi
    digital Indonesia yang datanya dikutip.
  - **Bukan kompetitor:** sumber resmi global, penyedia data
    murni, produk resmi, pemerintah, universitas, media umum.
    Wilayah abu-abu sudah divonis pemilik 29 Desember 2026
    02:25–02:27 WIB: "Hapus media, agensi, direktori, vendor
    tautan", "Datarepoltal tetap", "Dan sejenisnya", dan
    "Ahref, backlinko, semrush itu Ok". Artinya:
    - **Dihapus (tautan DAN data/sitasi, hidup + arsip):**
      media niche SEO/marketing bermonetisasi jasa/kursus/
      afiliasi (mis. Search Engine Land, Search Engine Journal,
      Social Media Today, Content Marketing Institute), agensi
      penyedia jasa sejenis termasuk agensi luar (mis. Dentsu,
      LocaliQ, Orbit Media), direktori agensi/marketplace jasa
      (mis. GoodFirms, Toptal), dan vendor tautan/penempatan
      tautan (mis. Editorial.link, Orbink, Geoboom, BuzzStream).
      Angka dari mereka diganti primer resmi/otoritas atau
      dihapus bersih; arsip yang diubah wajib catatan koreksi.
    - **Dipertahankan terlabel:** DataReportal dan penyedia
      data sejenisnya — vendor data/panel besar seperti
      StatCounter, Similarweb, ECDB, NapoleonCat, We Are
      Social, technologychecker — datanya boleh dipakai dengan
      label metrik/panel yang jelas, fokus News yang sudah
      disetujui tidak diubah, dan pemakaian baru tidak
      diperluas tanpa alasan.
    - **Pengecualian bernama pemilik:** Ahrefs, Backlinko,
      dan Semrush dipertahankan. Backlinko adalah pengecualian
      eksplisit dari kategori media niche yang dihapus; jangan
      menghapusnya atas nama kategori itu.
    - Domain abu-abu baru di luar daftar ini tetap didaftarkan
      untuk vonis pemilik, tidak dihapus/ditambah diam-diam.
  - Angka, peringkat, daftar,
    tabel, dan grafik dari kompetitor tidak boleh tampil di
    halaman /stat dalam peran apa pun: bukan headline, bukan
    pendamping/pelengkap, bukan pembanding, bukan pengisi tabel,
    dan bukan atribusi nama+tanggal tanpa tautan — menyebut nama
    kompetitor sebagai sumber angka di halaman pun penggunaan
    data, dilarang. Kompetitor juga tidak ditaut di mana pun —
    badan artikel, Referensi, dan News sama saja.
  - **Bila metrik hanya tersedia dari kompetitor:** ganti dengan
    metrik resmi/otoritas yang menjawab maksud pencarian yang
    sama, atau nyatakan bolong dan catat menunggu vonis pemilik.
    Jangan pakai data kompetitornya sebagai pendamping sambil
    menunggu, dan jangan pertahankan teratribusi tanpa tautan.
  - **Sitasi/tautan referensi keluar hanya ke situs resmi dan
    otoritas:** pemerintah/lembaga negara (BPS, Bank Indonesia,
    Komdigi, Kemendag, OJK), asosiasi penyelenggara (APJII),
    institusi riset bereputasi, universitas, badan standar, dan
    situs resmi platform/perusahaan pemilik data (laporan
    investor, ruang pers resmi).
  - **Berita umum bukan sitasi.** Bisnis.com, Katadata/Databoks,
    Kompas, Detik, Antara, IDN Times, dan sejenisnya hanya
    petunjuk untuk menemukan sumber primernya — bukan sitasi dan
    bukan tautan referensi. Bila berita umum mengutip data resmi,
    kejar dokumen resmi aslinya dan sitasi itu. Primer resmi/
    otoritas tidak ketemu = angka bolong menunggu vonis pemilik;
    jangan disitasi ke berita umum dan jangan ke kompetitor.
  - **Contoh gagal:** Referensi Top 10 e-commerce menaut
    id.seedbacklink.com untuk daftar kunjungan marketplace —
    sama gagalnya bila angka kunjungan itu dipertahankan di
    halaman disebut nama+tanggal tanpa tautan, atau dipakai
    sebagai pendamping angka resmi. **Contoh lulus:** angka
    kunjungan kompetitor itu dibuang; halaman memakai metrik
    resmi/otoritas (angka survei menaut survei APJII, otoritas
    asosiasi; angka transaksi menaut Bank Indonesia, lembaga
    negara), dan metrik yang belum ada pengganti resminya
    dinyatakan bolong menunggu vonis pemilik.
- **Arsitektur paket: data kluster bersumber News kita sendiri
  (pemilik, 28 Desember 2026 malam).** Pemilik: "Saya ingin
  sebagian besar data itu bersumber dari artikel news kita.
  Makanya, satu paket pilar, top 10 atau data statistik, memiliki
  beberapa artikel news dengan menargetkan keyword long tail
  untuk menjangkau audiens dari kata kunci yang relevan lainnya."
  - **Satu paket** = pilar/payung + Top 10 + halaman statistik
    kluster + beberapa artikel News pendukung. Tiap News
    menargetkan kata kunci long tail nyata yang berbeda
    (rilis/sumber/metrik/peristiwa, terbukti autocomplete/PAA/
    pencarian terkait — §5), menjangkau audiens dari kata kunci
    relevan lain, dan tidak kanibal dengan kluster/Top 10 yang
    didukungnya maupun antar-News.
  - **Rantai sumbernya:** halaman statistik/Top 10/pilar menaut
    ke artikel News kita sendiri yang menangkap angka bertanggal
    itu (anchor kontekstual, bukan fokus keyword halaman
    sendiri); News menaut keluar ke sumber resmi/otoritas.
    Sebagian besar data kluster bersumber News sendiri, bukan
    kluster menaut langsung ke sumber luar untuk sebagian besar
    datanya. Sumber luar tetap disebut nama+tanggal di teks
    kluster agar label metrik jelas.
  - **Peta paket wajib dicatat** per paket yang dikerjakan:
    angka utama → News pendukung (URL) → sumber luar
    resmi/otoritas; mana yang baru dibuat, mana yang masih
    bolong (belum ada News pendukung atau belum ada sumber
    resmi/otoritas) menunggu vonis pemilik. News tidak dikarang
    untuk angka tanpa sumber resmi/otoritas.
- **FORMAT MENGIKAT (pemilik, 28 Desember 2026 malam: "Ya.
  Jadikan ini format yang mengikat untuk Garuda /stat").** Empat
  aturan sesi ini — (1) tautan layanan hanya bila lulus uji
  relevansi tiga bagian (relevansi mendahului bingkai; bingkai
  pengalaman hanya untuk yang lulus, nol tautan layanan hasil
  benar) dan tanpa kesan promosi,
  (2) data kompetitor tidak digunakan sama sekali dan kompetitor
  tidak ditaut di mana pun, (3) arsitektur paket
  data kluster bersumber News pendukung long tail nyata,
  (4) referensi hanya situs resmi dan otoritas — adalah format
  mengikat, bukan anjuran. Paket baru atau refresh yang melanggar
  salah satunya dinyatakan **belum selesai** dan tidak boleh
  dilaporkan selesai sebelum diperbaiki. Pemeriksa terpisah dari
  penulis wajib memvonis keempatnya eksplisit satu per satu
  sebelum laporan selesai, termasuk vonis **nol data
  kompetitor** (bukan hanya nol tautan kompetitor); vonis yang
  hilang = belum selesai, satu angka kompetitor saja = gagal.
- **FAQ polos:** satu H2 "FAQ", pertanyaan H3, jawaban paragraf pendek.
  Tanpa widget akordeon/shortcode, tanpa judul bawaan widget.

## 4. Halaman Statistik (kluster)

- Minimal **±1.500 kata** dengan kedalaman: angka kunci, demografi,
  konteks bisnis, tesis/keputusan, tabel berlabel, FAQ, Referensi
  bertautan hidup. Lebih lengkap dari halaman kompetitor untuk kata kunci
  yang sama — adaptasi dulu, lalu lampaui dalam teks dan media.
- Tabel angka kunci di awal; di bawahnya blok **Unduh CSV · Salin
  sitasi** (lihat §8). Explorer grafik/tabel yang bisa disematkan.
- Demografi wajib bila data ada (usia, jenis kelamin, kota/desa,
  provinsi). Tabel provinsi Indonesia lengkap 38 provinsi bila sumbernya
  menyediakan; bila hanya sebagian terverifikasi, tampilkan yang
  terverifikasi saja — jangan mengarang baris.
- Kartu edisi di halaman hidup menaut **arsip online tepat di dekat
  tautan edisi PDF** (lihat §7).
- Tautan layanan hanya bila lulus uji relevansi §3 — nol tautan
  layanan sah dan bukan kekurangan; tautan naik ke payung tahunan
  bila kluster termasuk bab payung.

## 5. News (mesin long tail otomatis)

News adalah ujung tombak long tail: satu News = satu long tail = satu
angka utama, menjawab satu pertanyaan spesifik, lalu mengalirkan pembaca
ke kluster dan, bila relevan, halaman layanan. News bukan duplikat
kluster: kluster = data lengkap yang hidup; News = satu angka/pertanyaan,
bertanggal, jurnalistik, multi-sumber.

### Prinsip terkunci News

- Long tail = kata kunci nyata (§5 di bawah), diriset dulu dari
  autocomplete + People Also Ask + penelusuran terkait, natural di
  badan; tidak ada stuffing, tidak ada kueri karangan. Setiap kueri
  target punya bukti nyata tercatat di registri antrean sebelum
  produksi. Tanpa bukti nyata, jangan produksi News atas nama long
  tail.
- **±1.000 kata**, jurnalistik, **tidak pernah satu sumber**: perusahaan/
  lembaga resmi bilang X, sementara pihak bernama lain lewat media bernama
  mengungkap Y; sumber saling melengkapi atau berhadapan, disebut dan
  ditautkan di badan. **Tanpa FAQ, tanpa seksi Referensi duplikat.**
- Struktur: judul angka → verdict → konteks/definisi metrik →
  perbandingan sumber → tabel metrik tertukar bila relevan → dampak
  bisnis Indonesia (ID saja) → keputusan/penutup.
- Foto nyata di badan berita bila memungkinkan, caption menyebut sumber
  dan lisensi; gambar unggulan close-up ekstrem (lihat §9). Embed grafik
  angka utama; tangkapan panel sumber bila ada; kutipan langsung bila ada.
- Angka utama menaut ke kluster; kluster menaut balik ke News pada konteks
  yang sama.
- Sumber News tetap disebut dan ditautkan di badan, tetapi
  anchor tautan keluarnya tidak boleh fokus News itu sendiri
  atau memuat frasa fokus secara utuh (§3) — anchor memakai
  frasa deskriptif spesifik sumber/peristiwa/tanggal.
- Tautan layanan di News tunduk uji relevansi §3 penuh: News topik
  tidak relevan (mis. pembelajaran online, televisi, pinjaman online,
  QRIS/dompet digital, game, streaming, smartphone, demografi) terbit
  **tanpa** tautan layanan — jangan ditempeli jasa SEO atau layanan
  lain demi kuota, dan jangan memakai paragraf templat generik.
  Bingkai pengalaman "biasanya sebagai salah satu ..." tidak
  menyelamatkan News yang topiknya bukan wilayah layanan itu
  (contoh gagal News survei APJII Shopee, §3): relevansi
  mendahului bingkai, nol tautan layanan hasil benar.

### Kata kunci nyata (pemilik, 27 Desember 2026 dini hari)

Pemicunya: News Instagram 127,4 juta November 2026 ternyata kata
kuncinya belum terbukti diketik orang — riset gelombang sebelumnya
memakai frasa judul media/kompetitor seolah itu kata kunci. Pemilik:
"saya ingin kata kunci nyata di ketik orang di mesin pencari", riset
long tail memakai autocomplete + People Also Ask. Aturan ini menutup
celah itu untuk semua News dan kluster, bukan hanya Instagram.

**Definisi.** Kata kunci nyata adalah frasa yang terbukti
disarankan/ditampilkan mesin pencari dari perilaku pengetikan orang.
Bukti yang sah hanya empat:

1. **Autocomplete** — saran Google Suggest dan/atau Bing Suggest,
   dipanen dari seed + variasinya (seed pendek, seed + kata tanya,
   seed + tahun/bulan, seed + "di indonesia", huruf awalan a–z bila
   perlu), locale Indonesia (`id`) untuk target Indonesia.
2. **People Also Ask / "Orang lain juga bertanya"** — pertanyaan yang
   ditampilkan SERP untuk kueri pemicu topik kluster.
3. **"Orang lain juga menelusuri" / penelusuran terkait** — blok
   related searches di SERP topik kluster.
4. **Tangkapan SERP pemilik** — tangkapan layar SERP yang diberikan
   pemilik (mis. related searches TikTok) diperlakukan sama: frasa
   yang terlihat di tangkapan itu nyata.

Setiap frasa yang dipanen dicatat apa adanya: **jenis bukti,
seed/kueri pemicu, frasa persis seperti ditampilkan mesin pencari,
tanggal panen, locale**. Frasa persis tidak "dirapikan" jadi bahasa
penulis; penyesuaian kapitalisasi di judul boleh, frasa target di
registri tetap persis.

**Bukan bukti nyata — dilarang disebut kata kunci target:**

- Judul atau frasa media/kompetitor. Frasa media hanya boleh jadi
  petunjuk topik dan angka (ada peristiwa/angka baru), tidak pernah
  jadi kata kunci target sebelum frasa yang sama atau terdekatnya
  terbukti di autocomplete/PAA/terkait.
- Kata kunci karangan penulis, termasuk frasa yang "kedengarannya
  seperti dicari orang" tetapi belum pernah terlihat disarankan
  mesin pencari.
- Skor atau volume karangan/tebakan. Bila tidak ada data volume
  terverifikasi, tulis apa adanya "volume tidak diketahui; bukti =
  autocomplete/PAA/terkait tanggal …" — jangan mengarang angka.
- **GSC.** Google Search Console menunjukkan kueri yang sudah
  dimiliki halaman kita, bukan kueri baru yang diketik orang untuk
  topik yang belum kita jawab. GSC dilarang dipakai riset kata kunci
  baru; GSC hanya pengukuran sesudah publish (hasil 28 hari, tahap 6
  mesin di bawah) dan diagnosis halaman yang sudah live.

**Langkah panen (agen baru, urut):**

1. Tentukan seed dari topik kluster (mis. "pengguna instagram",
   "data pengguna instagram", "jumlah pengguna instagram indonesia").
2. Ketik seed + variasi di autocomplete Google dan Bing, locale
   Indonesia; catat setiap saran yang relevan persis seperti tampil,
   beserta seed pemicunya.
3. Buka SERP seed utama; catat semua People Also Ask/"Orang lain juga
   bertanya" dan "Orang lain juga menelusuri"/penelusuran terkait
   yang relevan, beserta kueri pemicunya.
4. Saring: buang duplikat persis, buang frasa di luar topik/bahasa,
   lalu jalankan gerbang kanibal di bawah untuk menentukan rumah
   intent tiap frasa.
5. Masukkan yang lulus ke registri antrean dengan kolom bukti lengkap
   (jenis bukti, seed, frasa persis, tanggal panen, locale) sebelum
   skor dan produksi. Baris antrean tanpa kolom bukti lengkap tidak
   boleh masuk produksi.

**Angka baru tanpa frasa nyata persis.** Angka bertanggal baru tetap
boleh jadi News jurnalistik — berita tidak menunggu kata kunci.
Tetapi target kata kunci News itu wajib frasa nyata terdekat yang
terbukti (mis. frasa autocomplete/PAA topik yang sama), dicatat di
registri antrean dengan kolom buktinya, dan judul/meta/H2 News
menjawab frasa nyata itu dengan penanda tanggal/angkanya. Dilarang
mengarang frasa target dari judul media lalu melaporkannya sebagai
long tail.

### Fokus News: nyata saja tidak cukup (pilot + sapuan, pemilik 27 Desember 2026)

Pelajaran pilot sesudah aturan kata kunci nyata di atas: frasa yang
terbukti nyata pun bisa tetap salah jadi fokus News. Pilot pertama
News Instagram memakai fokus "data pengguna Instagram di Indonesia
terbaru" — frasanya terbukti autocomplete — dan pemilik menolaknya:
"Saya ingin tidak menggunakan kata kunci pengguna", "Tanpa
menggunakan kata kunci yang sudah digunakan artikel yang di
dukung nya", "Kita bisa menjangkau audiens dari berbagai kata
kunci". Pencari sumber seperti We Are Social/DataReportal justru
audiens yang bagus dijangkau News. Pilot koreksi lalu sapuan 126
News disetujui pemilik ("Sudah oke", "Lanjutkan").

**Aturan inti.** Fokus News dilarang memakai kata kunci kluster
yang didukungnya, walau autocomplete membuktikan frasa itu nyata.
Ujinya intent semantik, bukan beda modifier: mengganti "2026"
menjadi "terbaru", menambah/menghapus "di", atau sinonim dekat
tetap intent yang sama = tetap kanibal. Frasa nyata terdekat pada
"Angka baru tanpa frasa nyata persis" di atas juga tunduk aturan
ini: terdekat yang sah adalah frasa nyata relevan yang bukan kata
kunci kluster, bukan varian modifier kata kunci kluster.

**Fokus alternatif yang sah** — semua wajib frasa persis terbukti
(autocomplete/PAA/terkait/tangkapan pemilik, kolom bukti registri
lengkap) **dan** relevan isi: angka/peristiwa utama News memang
menjawab frasa itu, bukan ditempel:

1. **Sumber + topik (+ tahun)** — pencari nama sumber/lembaga
   penerbit angka itu, mis. `napoleoncat instagram indonesia
   2026`, `datareportal facebook indonesia`, `datareportal tiktok
   2026`, `questmobile deepseek`, `newzoo global games revenue
   2025`, `apjii game online`, `imdi komdigi 2025`. Di sinilah
   pengecualian nama sumber di judul/slug §3 berlaku: nama sumber
   masuk karena ia intent pencarian nyata, bukan karena kita ingin
   menyebut sumber di judul.
2. **Metrik spesifik** — penggaris persis yang dibahas News, mis.
   `biaya per klik google ads`, `perplexity revenue 2026`.
3. **Peristiwa/kuartal** — momen bertanggal yang jadi berita, mis.
   `pinterest earnings q3 2026`, `reddit earnings q3 2026`.
4. **Pertanyaan long tail spesifik** — pertanyaan PAA/terkait yang
   spesifik angka/tanggal/peristiwa News, bukan pertanyaan umum
   intent kluster.

**Langkah memilih fokus (agen baru, urut):**

1. Tulis kata kunci kluster yang didukung News ini; frasa itu dan
   varian modifier/sinonim dekatnya masuk daftar terlarang fokus.
2. Panen frasa nyata dari seed sumber, metrik, peristiwa/kuartal,
   dan pertanyaan spesifik (bukan hanya seed topik kluster);
   catat jenis bukti, seed, frasa persis, tanggal, locale.
3. Saring relevansi isi: buang frasa yang tidak dijawab angka/
   peristiwa utama News, walau nyata dan ramai.
4. Jalankan gerbang kanibal di bawah, termasuk antar-News; yang
   lulus satu jadi fokus, sisanya boleh jadi long tail pendukung
   natural di badan bila relevan.
5. Tidak ada yang lulus = vonis TANPA-BUKTI: slug/fokus lama
   tetap, seed yang dicoba dicatat di laporan/registri, frasa
   tidak dikarang. Koreksi slug yang salah baca angka (preseden
   Messenger 13 → 1,3 miliar) boleh dilakukan tanpa klaim kata
   kunci — itu perbaikan fakta slug, bukan target long tail.

**Mekanik mengganti fokus News yang sudah live** (pemilik, 27
Desember 2026 — slug, tautan, dan anchor semua ikut):

1. Slug diganti mengikuti fokus keyword baru (bot Google membaca
   slug), boleh ditambah angka utama sesudah fokus.
2. URL lama 301 ke slug baru, diverifikasi live satu per satu
   (slug lama benar-benar mendarat di slug baru, bukan rantai/
   halaman lain); sitemap memuat slug baru, slug lama hilang.
3. Tautan di badan artikel lain (kluster dan News lain) yang
   menunjuk slug lama diperbarui ke slug baru — jangan biarkan
   tautan internal hidup dari redirect.
4. Anchor tautan ke News itu = fokus keyword baru, **tanpa kata
   "news"**; anchor News → kluster tetap intent kluster.
5. Title/meta/excerpt mengikuti fokus baru; tanggal terbit, isi,
   angka, dan label metrik tetap utuh — ganti fokus bukan
   kesempatan mengubah tanggal atau angka.

### Gerbang kanibal News ↔ kluster ↔ edisi (satu intent, satu rumah)

Pemilik, 27 Desember 2026: periksa kanibal News Instagram terhadap
klusternya. Aturan umumnya berlaku semua topik: **satu intent hanya
punya satu rumah**, dan halaman lain hanya menaut ke rumah itu,
tidak ikut mengejar intent yang sama di judul/meta/H2-nya.

- **Kluster hidup** memiliki intent evergreen tahun berjalan:
  "data pengguna X di Indonesia 2026", "berapa pengguna X",
  usia/demografi pengguna X, "dari tahun ke tahun", dan pertanyaan
  umum tanpa penanda bulan/peristiwa. Rumahnya seksi/FAQ/tabel
  kluster.
- **News** memiliki intent angka bertanggal spesifik: bulan/tahun +
  angka atau peristiwa tertentu (mis. 127,4 juta November 2026).
  Judul, meta, dan H2 News wajib membawa penanda tanggal/angka/
  peristiwa itu.
- **Edisi arsip** memiliki intent tahunnya ("data pengguna X 2024",
  "usia pengguna X 2025"); arsip tahun berjalan dibuat di akhir
  tahun (§7), bukan di tengah tahun menyaingi kluster hidup.

**Larangan kanibal News:** News dilarang memakai judul/meta/H2
generik intent kluster tanpa penanda tanggal/angka News-nya.
Contoh gagal (kasus Instagram, 27 Desember 2026): H2 News "Berapa
jumlah pengguna Instagram di Indonesia?" dan "Usia pengguna
Instagram di Indonesia" tanpa penanda November/127,4 — dua-duanya
intent kluster statistik Instagram, jadi News itu mengkanibal
klusternya sendiri. Contoh lulus: H2 berpenanda News, mis. "127,4
juta pada November 2026: naik atau turun dari bulan sebelumnya?"
dan "Usia pengguna Instagram pada data November 2026" — intent
bertanggal, rumahnya News, dan seksi demografi evergreen tetap
milik kluster.

**Uji intent semantik (pilot 27 Desember 2026):** beda modifier
bukan beda intent. "Data pengguna Instagram di Indonesia terbaru"
melawan kata kunci kluster "data pengguna Instagram di Indonesia
2026" tetap satu intent walau frasa pertama terbukti autocomplete
— gagal. Fokus News yang lulus harus menjangkau audiens dari kata
kunci lain (sumber/metrik/peristiwa/pertanyaan spesifik, §5 di
atas), bukan varian kata kunci kluster.

**Anti-kanibal antar-News:** dua News tidak boleh memegang fokus
yang sama persis, dan tidak boleh intent semantik yang sama
dengan modifier berbeda. Bila rencana fokus satu News sama persis
dengan fokus News lain, tahan/ganti salah satunya sebelum
eksekusi (preseden sapuan 27 Desember 2026: 1 dari 25 UBAH
ditahan karena fokus rencananya sama persis dengan News lain;
satu fokus lain digeser ke frasa nyata terbukti yang berbeda,
`datareportal tiktok 2026` vs `datareportal tiktok indonesia`).

**Anchor internal mengikuti rumah intent:** tautan kluster → News
memakai anchor intent News bertanggal (menyebut bulan/angka/
peristiwa), tautan News → kluster memakai anchor intent kluster
(evergreen tahun berjalan). Anchor tidak boleh menjanjikan intent
halaman lain.

**Vonis pemeriksa:** pemeriksa terpisah (bukan penulis) memvonis
kanibal secara eksplisit per kueri target sebelum publish dan
sebelum share URL: sebutkan kueri targetnya, rumah pemenangnya
(News/kluster/edisi), dan sinyal yang bertabrakan bila ada (judul,
meta, H2, anchor yang mengejar intent rumah lain). Ada tabrakan =
gagal QC; perbaikannya pindahkan intent ke rumahnya atau beri
penanda tanggal/angka yang sah — bukan mengganti kata sinonim agar
terlihat beda.

### Contoh lulus / gagal kata kunci nyata

- **Gagal — Instagram 127,4 juta (November 2026):** frasa target
  diambil dari judul/frasa media dan kompetitor, belum terbukti
  disarankan autocomplete/PAA/terkait; H2 generiknya ("Berapa jumlah
  pengguna Instagram di Indonesia?", "Usia pengguna Instagram di
  Indonesia") tanpa penanda November/127,4 mengkanibal kluster.
  Perbaikan: panen autocomplete + PAA + terkait seed Instagram,
  catat bukti di registri, targetkan frasa nyata terdekat, H2 diberi
  penanda tanggal/angka News, intent evergreen dikembalikan ke
  kluster.
- **Lulus — TikTok dari tangkapan pemilik:** frasa related searches
  yang terlihat di tangkapan SERP pemilik adalah bukti nyata;
  frasa persis dari tangkapan itu boleh jadi kueri target, dicatat
  jenis buktinya "tangkapan SERP pemilik" + kueri pemicu + tanggal,
  lalu dipetakan rumah intentnya (News bertanggal / seksi-FAQ
  kluster / edisi tahun lama) lewat gerbang kanibal.
- **Gagal — riset dari GSC:** mengambil kueri GSC halaman yang sudah
  live lalu menyebutnya kata kunci long tail baru. Itu kueri yang
  sudah dimiliki; GSC hanya mengukur hasil 28 hari sesudah publish.
- **Lulus — panen autocomplete:** seed "pengguna instagram" di
  Google Suggest locale Indonesia menyarankan frasa tertentu pada
  tanggal panen; frasa persis + seed + tanggal + locale dicatat di
  registri, lulus saring duplikat dan gerbang kanibal, baru masuk
  produksi.

- **Gagal — pilot "data pengguna Instagram di Indonesia terbaru"
  (27 Desember 2026):** frasa terbukti autocomplete, tetapi memakai
  kata kunci kluster yang didukungnya ("data pengguna Instagram di
  Indonesia 2026") dengan modifier "terbaru" — intent semantik
  sama, pemilik menolak. Nyata saja tidak cukup.
- **Lulus — pilot koreksi NapoleonCat (disetujui pemilik):** fokus
  `napoleoncat instagram indonesia 2026`, slug
  `napoleoncat-instagram-indonesia-2026`; frasa persis saran Google
  Suggest, relevan isi (127,4 juta audiens iklan November 2026
  memang angka NapoleonCat), bukan kata kunci kluster, nama sumber
  di judul sah karena nama sumber itu intent pencarian nyata.
  Slug lama 301 ke slug baru terverifikasi live, tautan kluster
  diperbarui, tanggal terbit 6 Desember 2026 dan angka utuh.
- **Lulus — sapuan 126 News (27 Desember 2026):** vonis UBAH 25 /
  TETAP 95 / TANPA-BUKTI 6; 24 UBAH + 2 koreksi slug angka
  dieksekusi, 1 UBAH ditahan anti-kanibal antar-News. Fokus sumber
  yang lulus antara lain DataReportal Facebook/TikTok (pencari
  We Are Social/DataReportal adalah audiens sah News), QuestMobile
  DeepSeek, Newzoo, APJII, IMDI Komdigi; fokus metrik/peristiwa
  antara lain biaya per klik Google Ads, Perplexity revenue 2026,
  Pinterest/Reddit earnings Q3 2026. TANPA-BUKTI 6 tetap slug lama
  dengan seed tercatat, tidak dikarang.

### Mesin otomatis 6 tahap (tidak ada News di luar antrean)

1. **Panen kata kunci nyata (harian).** Urut prioritas: (1)
   autocomplete Google/Bing Suggest dari seed kluster + variasi,
   locale Indonesia; (2) People Also Ask/"Orang lain juga bertanya"
   SERP topik kluster; (3) "Orang lain juga menelusuri"/penelusuran
   terkait SERP topik kluster; (4) tangkapan SERP pemilik bila ada;
   (5) kalender rilis sumber primer (laporan kuartalan, BPS, APJII,
   BI, OJK, PANDI, BSSN, Kemendag) — angka baru = calon News
   jurnalistik hari itu juga, tetapi target kata kuncinya tetap
   frasa nyata terdekat dari panen (1)–(4), bukan frasa judul media.
   Kueri tahun lama ("…2024", "…2025", "dari tahun ke tahun") yang
   terbukti nyata → arsip edisi, bukan News baru, kecuali ada angka
   baru. **GSC tidak masuk tahap panen**: GSC adalah kueri yang sudah
   dimiliki, hanya untuk pengukuran tahap 6. Keluaran: satu baris
   antrean per kueri, kolom bukti lengkap (jenis bukti, seed/kueri
   pemicu, frasa persis, tanggal panen, locale).
2. **Skor dan saring (ambang tetap).** Skor 0–100: bukti permintaan 40,
   kedekatan intent dengan kluster live 25, ketersediaan angka primer
   bertanggal 25, nilai tautan 10. ≥70 masuk produksi; 50–69 simpan,
   panen ulang minggu depan; <50 buang, catat alasan. Saringan keras
   sebelum skor: tidak ada bukti kata kunci nyata tercatat = tolak
   (frasa media/kompetitor, karangan penulis, dan kueri GSC bukan
   bukti); duplikat/kanibal intent dengan News/kluster/edisi live =
   tolak atau pindahkan ke rumah intentnya (gerbang kanibal di atas);
   tidak ada angka primer = tolak; hanya panel tanpa label = tolak.
   Skor bukti permintaan hanya dari bukti nyata yang tercatat, bukan
   volume karangan.
3. **Keputusan bentuk = petakan rumah intent (aturan tetap).**
   Frasa nyata intent angka bertanggal spesifik (bulan/tahun + angka/
   peristiwa) → News baru. Frasa nyata intent evergreen tahun
   berjalan ("data pengguna X di Indonesia 2026", "berapa pengguna
   X", usia/demografi, dari tahun ke tahun) → seksi/FAQ/tabel
   kluster hidup, bukan News. Frasa nyata intent tahun lama → arsip
   edisi tahunan + tautan kluster. Perbandingan dua metrik tertukar
   bertanggal → News tabel metrik-tertukar. Tanpa bukti nyata, jangan
   produksi News atas nama long tail; angka baru tetap boleh News
   jurnalistik dengan target frasa nyata terdekat yang tercatat.
4. **Produksi (pola tetap §5 di atas).** Pasangan EN/ID sesuai aturan
   bahasa §1.
5. **Gerbang QC (pemeriksa terpisah, bukan penulis)** — lihat §11. Satu
   gagal = berhenti di artikel itu, perbaiki, baru lanjut.
6. **Publish, taut, ukur.** Publish → taut dua arah News↔kluster → share
   URL di ruangan /stat → catat registri antrean. Ukur 28 hari: impresi/
   klik kueri target di GSC, posisi, klik ke kluster, domain perujuk baru.
   Pola yang naik diperluas ke kluster tetangga; yang datar dua siklus
   dihentikan dan dicatat, tidak dipaksa.

Skema antrean (satu baris per kueri, satu-satunya sumber kebenaran):

`kueri | bahasa | kluster_tujuan | jenis_bukti | seed_pemicu |
frasa_persis | tanggal_panen | locale | rumah_intent | angka_utama |
sumber_primer | tanggal_data | skor | bentuk | status | url_live |
hasil_28_hari`

Kolom bukti (`jenis_bukti`, `seed_pemicu`, `frasa_persis`,
`tanggal_panen`, `locale`) wajib lengkap sebelum status naik ke
`produksi`; `jenis_bukti` hanya boleh: `autocomplete-google`,
`autocomplete-bing`, `people-also-ask`, `penelusuran-terkait`, atau
`tangkapan-serp-pemilik`. Nilai `gsc`, `judul-media`, `kompetitor`,
atau `karangan` di kolom itu = baris tidak sah, kembalikan ke panen.

Status: `panen → skor → produksi → qc → live → ukur → selesai/buang`.

Ritme: harian panen autocomplete/PAA/terkait + kalender rilis;
mingguan panen SERP 3–5 kluster bergiliran dan produksi antrean skor
≥70 urut tertinggi satu per satu lewat QC; bulanan laporan hasil GSC
28 hari dan pembersihan antrean.

Yang tidak dilakukan sistem ini: News dari kueri karangan/volume
tebakan; kata kunci target dari judul/frasa media atau kompetitor;
riset kata kunci baru dari GSC; menduplikat kluster jadi News;
News ber-H2/judul/meta generik intent kluster; DataReportal/
kompetitor sebagai sumber headline; publish massal serentak.

## 6. Top 10, pilar, dan payung tahunan

- **Top 10:** satu peringkat = satu metrik yang sama; urutan menurut
  nilai; angka menaut ke kluster dan kluster menaut balik. Data hanya
  4–5 nama tidak dipaksa jadi Top 10 — peringkat jujur lebih baik
  daripada daftar karangan. Arsip Top 10 menampilkan 10 baris pertama,
  sisanya di balik "Baca selengkapnya ↓ / Read more ↓" (tautan tetap di
  HTML untuk crawler). Paket baru masuk urutan arsip berikutnya tanpa
  mengubah urutan lama.
- **Pilar:** payung topik; angka utama menaut turun ke kluster, kluster
  menaut naik. Tidak mengkanibal kata kunci kluster.
- **Payung tahunan** (mis. Digital Indonesia 2027): bab-bab angka utama
  saja dari registri metrik (§2.5), nol headline kompetitor, tiap angka
  menaut ke klusternya, kartu angka siap baca, CSV, PDF edisi, embed per
  bab, FAQ polos, tautan layanan hanya bila lulus uji relevansi §3
  (nol sah). YoY hanya dari sumber
  primer yang sama. Ukur kanibalisasi terhadap kluster selama 28 hari.
- Top 10/pilar/payung minimal ±1.500 kata, paragraf ≤35, Referensi
  bertautan hidup, explorer/embed, PDF edisi.

## 7. Edisi tahunan: arsip online + PDF komprehensif

Pemilik, 26 Des 2026: selain edisi PDF, buat halaman arsipnya yang masih
online; tautan arsip di dekat tautan edisi PDF; PDF komprehensif seperti
artikelnya dengan desain keren; buat juga edisi dua tahun sebelumnya agar
situs tidak terlihat baru — Garuda Blog memang sudah rutin menerbitkan
statistik, hanya belum tersistem seperti ini. Arsip tahun berjalan dibuat
di akhir tahun.

- Setiap kluster punya **satu halaman hidup** + **arsip edisi per tahun**:
  halaman online berisi artikel penuh edisi itu + banner arsip, kanonis
  sendiri, hreflang pasangan, tetap online dan terindeks. Arsip bukan
  duplikat: intent-nya pencarian tahun itu ("data pengguna … 2024",
  "usia pengguna … 2025", "dari tahun ke tahun").
- **Arsip tahun berjalan dibuat di akhir tahun (pemilik, 26 Des 2026).**
  Selama tahun berjalan, intent kata kunci tahun itu (mis. "data pengguna
  TikTok di Indonesia 2026") dijawab **satu halaman hidup saja** — jangan
  membuat halaman arsip tahun berjalan di tengah tahun, karena isinya
  akan sama dengan halaman hidup dan mengkanibal kata kuncinya. Di
  **akhir tahun** (Desember), bekukan keadaan halaman hidup menjadi arsip
  edisi tahun itu: halaman arsip online + PDF komprehensif, banner arsip,
  kanonis sendiri, judul/meta/hero memuat kata kunci + tahun arsip, dan
  tautan "Arsip online ↗" tampil di kartu edisi halaman hidup tepat di
  dekat tautan edisi PDF sesudah arsipnya terbit tahun berikutnya
  (aturan rilis di bawah).
  - Sesudah dibekukan, arsip tahun itu **tidak diperbarui lagi**
    mengikuti data baru; data baru masuk halaman hidup, yang lanjut ke
    tahun berikutnya dengan judul/meta/hero tahun baru.
  - **Edisi arsip beku tidak membawa paragraf penjualan layanan
    templat** (pemilik, 26 Desember 2026 malam) — paragraf semacam itu
    dihapus/tidak ikut dibekukan, sekalian mengurangi duplikat dengan
    halaman hidup. Halaman hidup/News/Top 10 pun hanya membawa tautan
    layanan bila lulus uji relevansi §3.
  - Dengan begitu tidak ada duplikat/kanibal kata kunci: halaman hidup
    menarget intent terbaru/tahun berjalan, arsip menarget intent
    tahunnya ("… 2026", "… 2025", "dari tahun ke tahun") dan tertaut
    dari halaman hidup.
### Arsip online terbit setelah berganti tahun (pemilik, 2026-12-31)

Arsip online edisi satu tahun terbit setelah statistik berganti tahun, agar tidak menjadi suplemen duplikat konten halaman hidupnya. Tidak ada suplemen konten: arsip online yang terbit adalah tahun-tahun sebelumnya saja.

Rilisnya bertahap, bukan serentak 1 Januari. Pada Januari halaman hidup diganti data dan judul tahun baru dulu per kluster; arsip tahun sebelumnya kluster itu terbit sesudah halaman hidupnya terbukti tahun baru, dalam batch mingguan Januari–Februari mengikuti kesiapan data tahun baru tiap kluster. Arsip diberi tanggal terbit tahun rilisnya sesuai jadwal batch, isi potret Desember tahun edisi dibekukan apa adanya. Kartu arsip online dan PDF edisi muncul di halaman hidup sesudah arsipnya terbit; sebelum itu halaman hidup tidak menaut arsip yang belum terbit. Kluster yang data tahun barunya belum ada arsipnya tetap terjadwal pada batch berikutnya, tidak dipaksa terbit. Sebelum batch mingguan terbit, halaman hidup kluster batch itu diperiksa sudah tahun baru; bila belum, jadwal arsipnya digeser ke batch berikutnya.

Pola pertama: 125 arsip edisi 2026 dijadwalkan delapan batch Senin 4 Januari–22 Februari 2027 (browser/OS, mesin pencari/pesan, media sosial, AI, e-commerce/musik, keuangan digital Indonesia, internet/masyarakat Indonesia, marketing/SEO/payung). Tema menyembunyikan kartu edisi yang arsipnya belum terbit dan melepas tautan badan ke arsip terjadwal sampai arsipnya terbit.

- **Edisi dua tahun sebelumnya** dibuat dari data tahun itu yang
  terverifikasi sumber primer. Bila data tahun lama tidak ada/tidak bisa
  diverifikasi, jangan mengarang — catat kekosongannya di laporan.
- **PDF edisi komprehensif seperti artikelnya:** cover gelap navy
  full-bleed GARUDA /stat, verdict, angka besar, label edisi, strip angka
  kunci; seluruh isi artikel dirender (heading, paragraf, tabel palet
  Garuda, daftar, quote, kartu, Referensi bertautan hidup); header/footer
  nomor halaman + tautan halaman hidup dan `garuda.website`; outline PDF.
  PDF ringkasan dua halaman tidak memenuhi standar ini.
- Kartu edisi di halaman hidup: **"Arsip online ↗" tepat di dekat "Edisi
  PDF · [Bulan Tahun] ↓"**. Dataset edisi menunjuk arsip online + PDF
  komprehensif.
- **Canonical PDF ke artikelnya (pemilik, 28 Des 2026).** PDF
  komprehensif isinya sama dengan artikel edisinya, jadi tanpa
  canonical Google mengindeks PDF sebagai duplikat (label PDF di
  SERP). Tidak perlu plugin: tema mengintersep permintaan PDF di
  uploads (aturan .htaccess ditulis tema sendiri, karena berkas di
  disk dilayani server langsung dan flush WordPress tidak menulis
  .htaccess di LiteSpeed), mencari artikel pemiliknya dari meta
  edisi (`_gstat_pdf_editions` field `page` = halaman arsip online
  edisi itu, cadangan `_gstat_pdf_url` pemiliknya), lalu menyajikan
  berkas yang sama di URL yang sama dengan header
  `Link: <artikel>; rel="canonical"`. Jangan menambah noindex pada
  PDF yang dicanonicalkan. Umur cache PDF moderat (sehari) agar
  header bisa diperbarui; salinan lama yang sudah ter-cache di edge
  Cloudflare tetap tanpa header sampai purge/TTL — purge adalah
  jalur pemegang zona, bukan alasan mengubah URL PDF.
- Redirect dari artikel statistik Blog lama menuju **satu halaman hidup**
  tujuan; arsip tetap tertaut dari halaman hidup. Artikel Blog lama tidak
  dihapus sebelum redirect terbukti 49/49 di URL polos dan pemilik
  memerintahkan penghapusan secara terpisah.

## 8. CSV, sitasi, dan embed (mesin tautan pulang)

- **Setiap halaman Statistik wajib punya CSV + salin sitasi** di bawah
  tabel angka kunci: blok "Unduh CSV · Salin sitasi" (EN: "Download CSV ·
  Copy citation"). CSV dibangkitkan dari tabel angka kunci live itu
  sendiri — tidak ada angka baru. Kolom:
  `metric,value,unit,date,source,type,source_url,note`. `source_url`
  hanya diisi bila cocok ketat ke Referensi halaman yang sama; kosong
  lebih baik daripada salah. Lisensi kompilasi **CC BY 4.0** dengan
  atribusi ke halaman; angka asli tetap milik sumbernya per baris.
  Schema Dataset + DataDownload `text/csv` + license dari meta yang sama.
  **CSV wajib dibangkitkan ulang setiap tabel berubah.** Halaman
  Statistik baru belum selesai sebelum ber-CSV. Ukur unduhan/klik
  salin/domain perujuk baru selama 28 hari.
- **Embed adalah fitur utama, buat sebaik mungkin agar orang mau
  menyematkan:** kontrol Embed terlihat, pilihan lebar/tinggi/tema,
  pratinjau, tombol salin, iframe lazy berukuran tetap. Embed harus
  terlihat seperti halamannya. Atribusi embed memuat judul menaut ke
  artikel dan GARUDA /stat menaut ke home — dua tautan pulang sebagai
  bagian dari embed.
- Kartu angka siap baca: angka besar, label metrik, sumber/tanggal, salin
  sitasi/embed satu klik.

## 9. Media dan desain

- **Gambar unggulan dan og:image:** close-up ekstrem dengan detail mikro
  atau ultra-realistis, warna hidup cerah, subjek besar memenuhi bingkai
  dan relevan, tanah gelap untuk News, **tanpa teks/angka raksasa**,
  tidak pernah tangkapan layar. WebP **< 102.400 byte**. Caption dan alt
  deskriptif, tanpa label dapur ("mockup ultra realistis", "ilustrasi
  adaptasi", "fiktif" tidak diumumkan ke pembaca).
- **Gambar badan mengajar, bukan sekadar menunjukkan:** elemen yang
  dijelaskan disorot, panah/callout ke target/hasilnya, label besar
  terbaca di HP tanpa zoom. Tangkapan panel nyata diedit seperlunya
  (crop/sorot/identitas contoh) — bukan digambar ulang kasar, bukan
  lapisan HTML di atas tangkapan. News: foto nyata di badan bila
  memungkinkan, caption sumber + lisensi; bila terpaksa ilustrasi hasil
  generate, caption menyebutnya apa adanya.
- **Infografis:** garis halus, teks jelas besar terbaca di HP, ruang
  kosong lega, palet tabel Garuda. Minimalis bukan asal jadi: infografis
  mengajar hal sulit **dan** memperindah halaman — subjek relevan sebagai
  art yang disengaja. Bentuk menyesuaikan konteks (modul adegan, panel
  nyata, foto + panel, tabel visual, peta/alur/perbandingan/corong/
  anatomi/sebab-akibat/kurva), bervariasi antar-media dan antar-artikel,
  bukan satu templat seragam. Nol kartun ikon datar coretan.
- **Desain tema terkunci:** navy gelap minimalis, whitespace lega, elemen
  sedikit, tanpa kapsul/kotak berat, pembatas hairline. Logo GARUDA
  /stat: GARUDA bold berjarak huruf, `/stat` teal `#6FD3CC` bobot 500.
  Garis bawah tautan titik-titik teal adalah ciri khas — wajib tinggal.
  Tabel tanpa outline/border vertikal, baris hairline, aksen kiri
  berputar `#FFD400, #22D3EE, #F472B6, #8B5CF6, #FB923C, #28C840`.
- **Mobile menentukan:** periksa di lebar 390px sebelum share. Tabel 3–4
  kolom pas lebar layar dengan kolom proporsional persen, kolom kanan
  tidak terpotong, kata panjang membungkus — kata tidak boleh pecah per
  huruf, halaman tidak boleh geser horizontal. Kartu angka kunci kecil
  dan kompak. Tombol go-top melayang kanan bawah muncul setelah gulir
  600px, menghormati `prefers-reduced-motion`, aria label dwibahasa.
- **Desktop:** hero gambar unggulan satu layar penuh, gradien gelap kiri,
  judul/deskripsi rata kiri proporsional (judul panjang mengecil
  otomatis), lebar artikel sempit 720px, homepage 980px, mobile tidak
  berubah oleh aturan desktop.
- **Favicon sama persis Garuda Themes** — itu standar: PNG 32 + 192 +
  apple-touch + `favicon.ico` di root, deklarasi stabil tidak diganti
  URL-nya. Favicon tampil di Google/GSC mengikuti crawl ulang homepage;
  deklarasi benar + berkas 200 adalah bagian kita, tampilnya proses
  Google — jangan mengklaim tampil sebelum terlihat.
- Footer terkunci: logo, Jelajahi/Ekosistem (Garuda Website/Blog/Themes/
  /stat)/Garuda/Legal, kredit "© tahun GARUDA /stat by Garuda Website"
  menaut `https://garuda.website/`, tidak bisa dihapus dari Customizer.

## 10. WordPress, tema, dan SEO teknis

- **Standar WordPress bawaan:** posting editor biasa, meta hero
  terstruktur, blok standar, nol `<style>`/`<script>`/inline styling di
  konten, shortcode/meta explorer, meta box dasbor berlabel + bantuan +
  contoh, pola blok (angka kunci/FAQ/metodologi/Referensi), kolom admin/
  filter bahasa/widget/editor gelap/Customizer. Dasbor harus bisa
  dipahami manusia tanpa kode. Checklist News yang mengunci tombol terbit
  sampai lengkap adalah arah yang disepakati.
- **Tanpa plugin SEO dan tanpa plugin multibahasa.** Meta, kanonis,
  hreflang EN/ID + x-default, OG/Twitter, schema, sitemap, News sitemap,
  robots — semua natif tema, otomatis, satu set per halaman, tanpa
  JSON/tag manual. Schema otomatis: News = NewsArticle; Statistik =
  Article+FAQPage (+Dataset bila ber-CSV); Pilar/Top 10 =
  Article+ItemList+FAQPage; Home = WebSite+Organization; About =
  AboutPage; Contact = ContactPage; legal = WebPage.
- News sitemap hanya memuat News 48 jam terakhir; News /stat banyak yang
  bertanggal mundur mengikuti data, jadi sitemap itu bisa kosong — itu
  perilaku sistem, bukan kerusakan. Jangan mengklaim sitemap ter-fetch/
  terindeks hanya dari dialog submit GSC; status "Tidak dapat mengambil
  peta situs" berarti belum terbukti.
- Tema wajib ringan dan lulus Core Web Vitals; ukur, jangan mengklaim
  skor resmi dari API yang sedang rate-limit.
- **Setiap perubahan tema:** naikkan versi, perbarui changelog, sinkronkan
  GitHub `Dediariko/Garuda-stat` (termasuk release + zip tema sebagai
  aset), sinkronkan halaman tema di Themes + zip unduhan, verifikasi
  versi live di URL polos. Perubahan standar apa pun juga disubmit ke
  repo `Dediariko/standar` dan ringkasannya dishare ke ruangan Garuda
  /stat (standar baru dari ruangan mana pun dishare ke ruangan Garuda
  Website juga).
- Halaman About/Contact/legal dwibahasa komprehensif dan profesional;
  fakta kontak diambil dari garuda.website/contact, tidak dikarang.
  Klaim yang belum dikonfirmasi pemilik (alamat kantor, jumlah tim)
  tidak diubah diam-diam — ditandai untuk konfirmasi.

## 11. Akses, alur kerja, dan gerbang QC

### Akses (tanpa mengarang, tanpa meminta ulang)

- Urutan rute: **WordPress REST dulu** bila bisa; browser hanya bila
  dasbor memang dibutuhkan. Login lewat Chromium SI dengan sesi tersimpan
  dan egress Jakarta yang dicek segar; **jangan pernah logout** sesi yang
  sudah masuk.
- Sebelum meminta akses/data ke pemilik, cek dulu yang sudah pernah
  diberikan: memori, email, Secure Vault, sesi SI, berkas kerja. Nilai
  kredensial tidak pernah ditulis di chat, berkas, memori, atau laporan.
- Satu rute gagal → rute sah berikutnya otomatis (§0.6). Unggahan paralel
  ke halaman yang sama dilarang — tab/unggahan terisolasi dan berurutan,
  verifikasi byte berkas live sama dengan lokal (pelajaran gambar rusak:
  berkas korup bisa berstatus HTTP 200; decode setiap gambar).
- Kerja live mengikuti kata pemilik: "eksekusi/gas/lanjut" = jalankan;
  "tahan dulu/biarkan saja" = berhenti dan jangan dihidupkan lagi sendiri.
  Perintah stop berarti verifikasi nol pekerjaan latar/terjadwal masih
  jalan sebelum melaporkan berhenti.

### Gerbang QC (pemeriksa terpisah, bukan penulis)

Tidak ada artikel dilaporkan selesai tanpa bukti HTML live dan vonis
pemeriksa yang bukan penulisnya. Satu artikel gagal menghentikan
gelombang. Daftar periksa minimum:

- [ ] URL polos 200; judul SEO, meta, kanonis, hreflang pasangan, OG,
      schema benar dan tunggal.
- [ ] Angka cocok sumber primer hari bangun; label metrik + penyebut +
      periode + penerbit di setiap angka; nol headline kompetitor.
- [ ] Nol data kompetitor jasa (uji: klik bisa berakhir membeli jasa
      sama, mis. seedbacklink) dalam peran apa pun — headline,
      pendamping, pembanding, pengisi tabel, atribusi nama+tanggal
      tanpa tautan — dan nol tautan kompetitor; pemeriksa terpisah
      memvonisnya eksplisit, satu angka kompetitor = gagal (§3).
- [ ] QC nama sumber lulus: `cek-nama-sumber.py` pada draf/HTML live
      keluar 0; nama media pelapor cocok domain tautannya, sindikasi
      menyebut hub-nya ("via Jawawa"), pemilik data menyebut media
      pelapornya, meta "via X" cocok source_url (§2.8).
- [ ] Kata kita vs referensi: lebih lengkap dalam teks **dan** media;
      refresh tidak mengurangi nilai versi lama (ukur lama vs baru vs
      referensi, aset lama bernilai dipulihkan/dibuat ulang lebih baik).
- [ ] Paragraf ≤35 kata (di luar pengecualian); verdict di pembuka; suara
      jurnalistik/praktisi, bukan datar; tanpa "jujur" tentang kita;
      tanpa perintah "kutip" ke audiens.
- [ ] Hero verdict (Statistik/Top 10/pilar) bombastis dan memancing ingin
      tahu: 16–32 kata, kalimat utuh subjek-predikat tidak patah,
      mengandung kata kunci fokus alami (edisi arsip + tahun), ada
      ketegangan/kontras/pertanyaan pemancing berpola bervariasi (tidak
      semua tanda tanya, tidak templat), hanya fakta halaman itu, label
      metrik tidak tertukar (jangkauan iklan ≠ pengguna), tanpa
      "jujur/honest", tanpa perintah mengutip, tanpa nama sumber (§3).
- [ ] News: ±1.000 kata, ≥2 sumber bernama ditaut di badan, tanpa FAQ/
      Referensi duplikat, foto nyata badan atau caption jujur, dampak
      bisnis hanya ID. Statistik/Top 10/pilar/payung: ≥±1.500 kata, FAQ
      polos, Referensi bernomor tanpa celah dan semua bertautan hidup.
- [ ] Kata kunci nyata terbukti dan tercatat: tiap kueri target punya
      jenis bukti sah (autocomplete Google/Bing, People Also Ask,
      penelusuran terkait, tangkapan SERP pemilik), seed/kueri
      pemicu, frasa persis, tanggal panen, dan locale di registri
      antrean; nol target dari judul/frasa media/kompetitor, karangan
      penulis, skor/volume karangan, atau GSC (GSC hanya ukur 28 hari
      sesudah publish). Long tail natural di badan, tanpa stuffing
      (§3, §5).
- [ ] Gerbang kanibal News↔kluster↔edisi divonis eksplisit per kueri
      target oleh pemeriksa terpisah: rumah pemenang disebut
      (News bertanggal / kluster evergreen tahun berjalan / edisi
      tahunnya) dan sinyal yang bertabrakan disebut bila ada. News
      tanpa judul/meta/H2 generik intent kluster — H2 seperti "Berapa
      jumlah pengguna Instagram di Indonesia?" tanpa penanda
      November/127,4 = gagal; H2 berpenanda tanggal/angka News =
      lulus. Anchor kluster→News berintent bertanggal, News→kluster
      berintent kluster (§5).
- [ ] Fokus News divonis eksplisit pemeriksa terpisah (pilot+sapuan
      27 Desember 2026), lima vonis terpisah: (1) bukti frasa —
      jenis bukti sah + seed + frasa persis + tanggal + locale
      tercatat; (2) relevansi isi — angka/peristiwa utama News
      memang menjawab fokus; (3) bukan kata kunci kluster yang
      didukungnya, termasuk varian modifier/sinonim intent sama
      ("terbaru" vs "2026" = gagal); (4) beda dari fokus News lain
      (sama persis/intent sama = tahan/ganti); (5) mekanik —
      slug mengikuti fokus, URL lama 301 terverifikasi live ke
      slug baru, tautan badan artikel lain diperbarui, anchor =
      fokus baru tanpa kata "news", tanggal terbit/angka/label
      metrik utuh. Nama sumber di judul/slug hanya lulus bila nama
      sumber itu intent pencarian nyata terbukti; TANPA-BUKTI
      tetap slug lama dengan seed tercatat (§3, §5).
- [ ] Tautan: internal kontekstual, angka→kluster, kluster↔News/payung,
      istilah penting tertaut, nol tautan statistik ke Blog lama, nol
      tautan rusak.
- [ ] Anchor keluar bebas fokus keyword halaman sendiri, divonis
      eksplisit pemeriksa terpisah sebelum publish/lapor selesai
      (§3): nol anchor tautan keluar — ke sumber, media,
      kompetitor, Referensi, atau ekosistem Garuda — yang sama
      dengan atau memuat utuh fokus keyword halaman ini;
      anchor internal memakai fokus halaman tujuan tetap lulus.
      Ada satu saja = gagal; perbaiki anchornya menjadi frasa
      deskriptif sumber/peristiwa/tanggal, atribusi sumber
      tidak dicabut.
- [ ] Relevansi tautan layanan divonis eksplisit per artikel oleh
      pemeriksa terpisah (§3), **terpisah dari vonis kesan promosi**
      bingkainya — lulus salah satu tidak menutupi gagal yang lain:
      nol tautan layanan pada topik tidak relevan = lulus, bukan
      gagal, dan pemeriksa tidak boleh memaksa menambah demi kuota
      tepat-satu. Bila ada tautan layanan, ketiganya harus terbukti:
      topik halaman memang wilayah layanan itu; titiknya titik
      ketertarikan pembaca; paragrafnya pengamatan nyata spesifik
      topik/angka artikel, bukan tempelan/templat generik, dan tetap
      bernilai tanpa tautan. Relevansi mendahului bingkai — paragraf
      "biasanya sebagai salah satu ..." yang tidak relevan tetap
      gagal (contoh News survei APJII Shopee, §3). Tautan memaksa =
      gagal QC; perbaikannya hapus tautan/paragrafnya — bukan pindah
      tempat, bukan menghaluskan bingkai. Edisi arsip beku tanpa
      paragraf penjualan layanan templat.
- [ ] Media: gambar unggulan standar (close-up, tanpa teks, bukan
      tangkapan layar) dicek terpisah; gambar badan mengajar dan layak
      art; semua gambar decode live dan <102.400 byte; turunan mobile
      (srcset) benar-benar termuat di lebar HP.
- [ ] Mobile 390px: terbaca tanpa zoom, tabel proporsional tidak
      terpotong, tidak ada geser horizontal; desktop hero/artikel
      proporsional.
- [ ] CSV + salin sitasi ada dan CSV cocok tabel live; embed berfungsi;
      kartu edisi arsip online di dekat PDF; PDF komprehensif termuat.
- [ ] PDF edisi membawa header `Link: <artikel>; rel="canonical"` ke
      artikel edisinya (cek header respons PDF dari origin, bukan
      salinan cache edge lama); URL PDF dan berkasnya tidak berubah,
      unduhan/range tetap jalan (§7).
- [ ] Arsip tahun berjalan hanya dibuat di akhir tahun (§7): sebelum
      akhir tahun tidak ada halaman arsip tahun berjalan yang menarget
      kata kunci sama dengan halaman hidup; arsip yang sudah dibekukan
      tidak diperbarui mengikuti data baru.
- [ ] Tanggal terbit mengikuti data dan tidak berubah oleh sapuan
      perbaikan; pasangan bahasa benar atau memang berdiri sendiri.

### Format laporan selesai (wajib, per artikel/pekerjaan)

```
[URL live]
Judul: … | Meta: …
QC: pemeriksa terpisah lulus (sebutkan bukti: kata, mobile 390px, gambar)
Catatan apa adanya: … (kekurangan yang masih ada, jangan disembunyikan)
```

Share URL di ruangan Garuda /stat begitu selesai, tanpa menunggu diminta
dan tanpa menunggu gelombang. Bila gagal: laporkan apa yang gagal, rute
alternatif apa saja yang sudah dicoba, dan penghalang persisnya — sedikit
humor boleh, menutupi masalah tidak.

## 12. Larangan ringkas (cek sebelum publish)

- Mengarang angka, kueri, baris tabel, foto, atau fakta kontak.
- Menyebut nama media pelapor yang tidak cocok dengan domain tautannya
  (mis. ANTARA menaut Validnews), sindikasi tanpa menyebut hub-nya,
  atau meta sumber "via X" yang source_url-nya media lain (§2.8).
- Headline dari kompetitor; panel tanpa label; metrik tertukar dicampur.
- Stuffing long tail; News duplikat kluster; kanibalisasi kata kunci.
- Menyebut judul/frasa media atau kompetitor, kata kunci karangan
  penulis, atau skor/volume karangan sebagai kata kunci target;
  memproduksi News atas nama long tail tanpa bukti kata kunci nyata
  tercatat (autocomplete/PAA/terkait/tangkapan SERP pemilik) di
  registri antrean (§5).
- Riset kata kunci baru dari GSC — GSC adalah kueri yang sudah
  dimiliki, hanya untuk pengukuran 28 hari sesudah publish (§5).
- News memakai judul/meta/H2 generik intent kluster tanpa penanda
  tanggal/angka News (mis. "Berapa jumlah pengguna Instagram di
  Indonesia?" / "Usia pengguna Instagram di Indonesia" tanpa
  November/127,4), atau anchor internal yang menjanjikan intent
  rumah lain; satu intent satu rumah (§5).
- Fokus News memakai kata kunci kluster yang didukungnya — termasuk
  varian modifier/sinonim intent semantik sama ("data pengguna …
  terbaru" melawan "data pengguna … 2026") — walau frasa itu
  terbukti autocomplete; dua News memegang fokus sama persis/intent
  sama; mengarang frasa untuk vonis TANPA-BUKTI (§5).
- Nama sumber di judul/slug News bila nama sumber itu bukan intent
  pencarian nyata terbukti; mengganti fokus tanpa slug mengikuti
  fokus, 301 URL lama terverifikasi, tautan badan diperbarui, dan
  anchor fokus baru tanpa kata "news"; mengubah tanggal/angka/
  label metrik saat mengganti fokus (§3, §5).
- Fokus keyword halaman sendiri menjadi anchor teks tautan
  keluar — sama persis atau memuat frasa fokus secara utuh —
  ke sumber/media/kompetitor/Referensi/ekosistem Garuda (§3).
- Tautan layanan memaksa di tempat tidak relevan, kuota
  tepat-satu-per-artikel, paragraf layanan templat generik (mis. pola
  "angka besar lalu berhenti di kagum … pintu masuk bersama klien"),
  menggagalkan QC karena nol tautan layanan, atau paragraf penjualan
  layanan templat di edisi arsip beku (§3, §7).
- Tautan layanan terkesan promosi: klaim generik orang ketiga,
  klaim kebutuhan, atau ajakan jualan langsung, tanpa bingkai
  pengalaman "biasanya sebagai salah satu [peran] di Indonesia,
  kami ..." (§3). Sama dilarangnya memakai bingkai pengalaman itu
  untuk menempelkan layanan ke halaman yang topiknya bukan wilayah
  layanan tersebut — relevansi mendahului bingkai, bingkai hanya
  untuk tautan yang lulus uji relevansi tiga bagian, nol tautan
  layanan hasil benar (contoh gagal News survei APJII Shopee, §3).
- Menggunakan data kompetitor (agensi/penyedia jasa SEO/backlink,
  vendor sejenis, mis. seedbacklink) dalam bentuk apa pun —
  headline, pendamping, pembanding, pengisi tabel, atribusi
  nama+tanggal tanpa tautan — atau menaut kompetitor di badan,
  Referensi, atau News; menyitasi/menaut berita umum sebagai
  referensi — referensi hanya situs resmi dan otoritas (§3).
  Metrik yang hanya ada di kompetitor diganti metrik
  resmi/otoritas atau dinyatakan bolong, tidak dipakai.
- Membuat arsip tahun berjalan di tengah tahun yang menduplikasi/
  mengkanibal halaman hidup, atau memperbarui arsip edisi yang sudah
  dibekukan di akhir tahun mengikuti data baru (§7).
- PDF edisi tanpa canonical ke artikelnya, menambah noindex pada PDF
  yang dicanonicalkan, atau memasang plugin SEO hanya untuk header
  canonical PDF (§7).
- Istilah dapur tampil ke pembaca (Catatan News bertanggal, halaman
  hidup, angka kepala, penggaris, penyebut, berlabel, alat iklan,
  kursi berbayar; dated news, living page, ruler, denominator,
  labelled, ad tool, paid seats) atau kalimat janggal ala
  terjemahan mesin yang dibiarkan (§3 bahasa manusia).
- Kotak "Baca juga"; baris "Sumber:" bawah tabel; label "Ringkasan.";
  kata "jujur" tentang kita; perintah mengutip ke audiens.
- Hero verdict datar/templat, kalimat patah karena dipadatkan, tanpa
  kata kunci halaman, atau label metrik ditukar demi bombastis (§3).
- Gambar unggulan tangkapan layar/ber-teks raksasa; gambar badan asal
  jadi/kartun ikon datar; label dapur di caption/alt/meta.
- Plugin SEO/multibahasa; meta/schema manual; mengubah URL deklarasi
  favicon; menghapus kredit footer.
- Menghapus artikel statistik Blog sebelum redirect terbukti penuh +
  perintah terpisah pemilik; menaut dari Garuda Blog untuk mengindeks
  alat (tool) — alat menaut ke Garuda, bukan sebaliknya.
- Mengklaim terindeks/tampil favicon/lulus CWV/selesai tanpa bukti live.
- Menulis nilai kredensial di mana pun; meminta ulang akses yang sudah
  pernah diberikan sebelum mengecek yang ada.

## Riwayat

- 29 Des 2026 02:25–02:27 WIB — Vonis abu-abu pemilik: media niche, agensi, direktori, dan vendor tautan/penempatan tautan dihapus tautan+datanya termasuk arsip; DataReportal dan sejenisnya (vendor data/panel besar) dipertahankan terlabel; Ahrefs, Backlinko, Semrush pengecualian bernama dipertahankan, Backlinko eksplisit dari kategori media niche. Rincian di §3.
- 28 Des 2026 23:10 WIB — Koreksi pemilik atas News survei APJII
  Shopee: paragraf "Biasanya sebagai salah satu konsultan SEO di
  Indonesia, kami melihat toko yang ditemukan lewat pencarian
  tetap butuh katalog rapi ..." tidak relevan — beritanya pilihan
  responden marketplace/konten TikTok Shop, konsultan SEO ditempel
  paksa. Ditajami di §3/§5/gerbang QC/§12: bingkai pengalaman
  hanya untuk tautan yang lulus uji relevansi tiga bagian (topik
  halaman wilayah layanan itu; titiknya titik ketertarikan
  pembaca; paragraf pengamatan nyata bukan tempelan), relevansi
  mendahului bingkai, nol tautan layanan hasil benar, pemeriksa
  terpisah memvonis relevansi terpisah dari kesan promosi.
- 29 Des 2026 00:12–00:13 WIB — Perluasan pemilik "Bersihkan
  seedbacklink dari arsip juga" dan "Bukan hanya seedbacklink.
  Seluruh situs kompetitor juga ya": larangan data/tautan
  kompetitor berlaku seluruh situs kompetitor termasuk arsip
  edisi beku dan PDF/CSV turunannya; definisi kompetitor
  terkunci + uji klik ditulis di §3; arsip yang dibersihkan
  wajib catatan koreksi singkat; vendor data/alat abu-abu
  didaftarkan untuk vonis pemilik, tidak dihapus diam-diam.
- 28 Des 2026 23:07 WIB — Penajaman pemilik "Jangan gunakan data
  seedbacklink": data kompetitor jasa (uji klik bisa berakhir
  membeli jasa sama) tidak digunakan sama sekali di /stat, bukan
  hanya tidak ditaut — celah lama "terpaksa dipakai disebut
  nama+tanggal tanpa tautan" dicabut dari §3 beserta contoh
  lulusnya. Metrik yang hanya tersedia dari kompetitor diganti
  metrik resmi/otoritas atau dinyatakan bolong menunggu vonis,
  tidak dipakai sebagai pendamping. Format mengikat dan gerbang
  QC diperbarui: pemeriksa terpisah wajib memvonis nol data
  kompetitor, satu angka kompetitor = gagal.
- 28 Des 2026 malam — Empat aturan sesi e-commerce/marketplace
  dikunci pemilik dan dimasukkan §3 + larangan §12: tautan
  layanan tanpa kesan promosi (bingkai pengalaman "biasanya
  sebagai salah satu [peran] di Indonesia, kami ...", contoh
  lulus/gagal dari paragraf Top 10 e-commerce, sapuan tier 1+2
  33 paragraf); kompetitor tidak ditaut di mana pun termasuk
  Referensi/News (kasus seedbacklink); referensi hanya situs
  resmi dan otoritas, berita umum hanya petunjuk primer;
  arsitektur paket pilar/Top 10/statistik + News pendukung long
  tail nyata, rantai kluster → News kita → sumber
  resmi/otoritas.
- 28 Des 2026 — Bahasa manusia ke pembaca dikunci pemilik
  ("Catatan news bertanggal, itu janggal.. Gunakan bahasa manusia
  saja", kasus statistik Tokopedia). Sapuan seluruh /stat:
  687 konten diaudit, 679 halaman berubah (arsip ID 224, statistik
  EN 208, News/pages EN 87, ID hidup 160), angka/href/tanggal
  terbit utuh; peta kata tampil ID+EN masuk §3 dan larangan §12.
- 26 Des 2026 — Mesin News long tail otomatis ditetapkan pemilik dan
  dimasukkan ke standar /stat di GitHub.
- 26 Des 2026 — Standar disusun ulang sekali-baca agar agen baru pun bisa
  menggunakannya; format dapat ditindaklanjuti agen lain nanti. Memuat
  keputusan pemilik hari yang sama: arsip edisi online di dekat tautan
  PDF, PDF komprehensif seperti artikelnya, edisi dua tahun sebelumnya,
  CSV + salin sitasi CC BY 4.0 disapu ke halaman Statistik, favicon sama
  Garuda Themes.
- 26 Des 2026 — QC nama sumber (§2.8): pemilik menangkap penyebutan
  ANTARA yang tautannya ke Validnews; sapuan 422 halaman menemukan 11
  kegagalan sejenis, semua dibetulkan live. Pemeriksa mesin
  `cek-nama-sumber.py` masuk repo standar dan gerbang QC §11.
- 26 Des 2026 — Hero verdict bombastis (§3): pemilik memutuskan kalimat
  di bawah judul hero Statistik/Top 10/pilar wajib lebih bombastis,
  mendorong ingin tahu lebih, dan mengandung kata kunci halaman; bahasa
  hero lama janggal karena dipadatkan sampai kalimat patah. Aturan
  16–32 kata kalimat utuh, ketegangan/kontras/pertanyaan pemancing
  bervariasi, label metrik terjaga; contoh disetujui pemilik masuk §3,
  butir QC §11, dan larangan ringkas §12.
- 26 Des 2026 — Arsip tahun berjalan di akhir tahun (§7): pemilik
  menegaskan arsip edisi tahun berjalan dibuat di akhir tahun, bukan di
  tengah tahun. Selama tahun berjalan kata kunci tahun itu dijawab satu
  halaman hidup; di akhir tahun keadaannya dibekukan menjadi arsip
  online + PDF komprehensif, lalu halaman hidup lanjut ke tahun
  berikutnya — begitu duplikat dan kanibal kata kunci dicegah. Masuk
  glosarium, gerbang QC §11, dan larangan ringkas §12.
- 26 Des 2026 malam — Tautan layanan jangan memaksa (§3): pemilik
  menangkap paragraf News pembelajaran online yang ditempeli jasa SEO
  ("Ini terlalu memaksa") dan memerintahkan masuk standar. Bunyi lama
  "satu tautan layanan alami bila relevan" ternyata ditafsir sapuan
  sebagai kuota wajib tepat satu di semua halaman Statistik/Top 10 dan
  News dengan paragraf templat generik. Standar kini menutup celah itu:
  nol tautan layanan adalah hasil benar pada topik tidak relevan dan
  QC tidak boleh menggagalkan/memaksa demi angka; uji relevansi tiga
  syarat (kebutuhan pembaca di titik itu, kaitan spesifik topik/angka,
  paragraf tetap bernilai tanpa tautan) dengan alasan lewati dicatat;
  paragraf templat generik dilarang dengan contoh polanya; contoh topik
  tidak relevan vs relevan; edisi arsip beku tanpa paragraf penjualan
  layanan templat; pemeriksa terpisah memvonis relevansi eksplisit per
  artikel, tautan memaksa gagal QC dan diperbaiki dengan hapus/tulis
  ulang spesifik, bukan pindah tempat. Masuk §3, §4, §5, §6, §7,
  gerbang QC §11, dan larangan ringkas §12.
- 27 Desember 2026 dini hari — Kata kunci nyata + gerbang kanibal
  News↔kluster (§3, §5, §11, §12, glosarium): News Instagram 127,4
  juta November 2026 ternyata kata kuncinya belum terbukti diketik
  orang karena riset sebelumnya memakai frasa judul media/kompetitor.
  Pemilik: "saya ingin kata kunci nyata di ketik orang di mesin
  pencari" — long tail diriset dari autocomplete (Google/Bing
  Suggest, seed + variasi, locale Indonesia), People Also Ask/"Orang
  lain juga bertanya", "Orang lain juga menelusuri"/penelusuran
  terkait SERP, dan tangkapan SERP pemilik (kasus related searches
  TikTok = contoh lulus), dicatat jenis bukti + seed/kueri pemicu +
  frasa persis + tanggal panen + locale di registri antrean. Judul/
  frasa media atau kompetitor hanya petunjuk topik/angka, kata kunci
  karangan dan skor/volume karangan dilarang, dan GSC dilarang untuk
  riset kata kunci baru karena GSC adalah kueri yang sudah dimiliki
  — GSC hanya pengukuran 28 hari sesudah publish. Alur mesin long
  tail diperbarui: panen autocomplete+PAA+terkait → saring duplikat/
  kanibal → petakan rumah intent (News angka bertanggal / seksi-FAQ
  kluster / edisi tahun lama) → produksi → QC → ukur GSC; tanpa
  bukti nyata tidak ada News atas nama long tail, angka baru tetap
  boleh News jurnalistik dengan target frasa nyata terdekat tercatat.
  Gerbang kanibal satu intent satu rumah: kluster hidup memiliki
  intent evergreen tahun berjalan, News memiliki intent angka
  bertanggal spesifik, edisi arsip memiliki intent tahunnya; contoh
  gagal H2 News Instagram generik tanpa penanda November/127,4,
  contoh lulus H2 berpenanda tanggal/angka; anchor mengikuti rumah
  intent; pemeriksa terpisah memvonis kanibal eksplisit per kueri
  target (rumah pemenang + sinyal bertabrakan). Standar lain tetap:
  suara "kami", News ±1.000 kata multi-sumber tanpa FAQ/Referensi
  duplikat, paragraf ≤35 kata, hero verdict bombastis berkata kunci,
  tautan layanan hanya bila relevan, nama sumber terverifikasi,
  arsip akhir tahun, share URL tiap live.
- 27 Desember 2026 — Pilot + sapuan News long tail nyata (§3, §5,
  §11, §12, glosarium): pilot pertama fokus "data pengguna
  Instagram di Indonesia terbaru" ditolak pemilik walau terbukti
  autocomplete karena memakai kata kunci kluster yang didukungnya
  — "Tanpa menggunakan kata kunci yang sudah digunakan artikel
  yang di dukung nya", "Kita bisa menjangkau audiens dari berbagai
  kata kunci", pencari sumber seperti We Are Social/DataReportal
  itu bagus. Nyata saja tidak cukup; uji intent semantik, beda
  modifier ("terbaru" vs "2026") tetap kanibal. Pilot koreksi
  fokus `napoleoncat instagram indonesia 2026` lulus dan disetujui
  ("Sudah oke", "Lanjutkan"): nama sumber di judul/slug dibolehkan
  bila nama sumber itu intent pencarian nyata terbukti +
  relevan isi, pengecualian sadar dari aturan lama nama sumber
  tidak di judul News (aturan lama tetap berlaku bila nama sumber
  bukan intent). Fokus alternatif sah: sumber+topik(+tahun),
  metrik spesifik, peristiwa/kuartal, pertanyaan long tail
  spesifik — frasa persis terbukti + relevan isi. Sapuan 126 News:
  UBAH 25 / TETAP 95 / TANPA-BUKTI 6, 24 UBAH + 2 koreksi slug
  angka Messenger dieksekusi, 1 ditahan anti-kanibal antar-News
  (fokus sama persis News lain); contoh fokus sumber DataReportal
  Facebook/TikTok, QuestMobile DeepSeek, Newzoo, APJII, IMDI
  Komdigi dan fokus metrik/peristiwa biaya per klik Google Ads,
  Perplexity revenue 2026, Pinterest/Reddit earnings Q3 2026.
  Mekanik ganti fokus: slug mengikuti fokus keyword, URL lama 301
  ke slug baru terverifikasi live, tautan badan artikel lain
  diperbarui, anchor = fokus baru tanpa kata "news", tanggal
  terbit/angka/label metrik utuh. TANPA-BUKTI tidak dikarang:
  tetap slug lama, seed dicatat; koreksi slug salah baca angka
  boleh tanpa klaim keyword. QC pemeriksa memvonis eksplisit
  bukti frasa, relevansi isi, bukan kata kunci kluster, beda dari
  News lain, dan slug/301/anchor. Standar lain tetap: suara
  "kami", paragraf ≤35 kata, hero verdict bombastis, tautan
  layanan hanya bila relevan, nama sumber terverifikasi, arsip
  akhir tahun.
- 27 Desember 2026 — Fokus keyword bukan anchor tautan keluar,
  aturan baku seluruh situs (glosarium, §2.6, §3, §5, §11,
  §12): pemilik, "Aturan baku.. fokus keyword tidak boleh
  jadi anchor teks untuk tautan keluar.." (12:58 WIB) lalu
  "Masukkan standar untuk seluruh situs." Kasus pemicu:
  News Digital 2027 Global Overview Report, fokus `digital
  2027 global overview report` dipakai sebagai anchor tautan
  keluar ke DataReportal. Fokus halaman sendiri — termasuk
  anchor yang memuat frasa fokus secara utuh — dilarang
  menjadi anchor ke sumber/media/kompetitor/Referensi/
  ekosistem Garuda; sumber tetap dinamai dan ditaut di badan
  dengan anchor deskriptif sumber/peristiwa/tanggal, judul
  sumber di Referensi teks biasa dengan tautan pada nama
  penerbit/tanggal. Anchor internal memakai fokus halaman
  tujuan tetap benar; pengecualian nama sumber di judul/slug
  bila intent pencarian nyata (NapoleonCat/DataReportal)
  tidak dibatalkan. QC pemeriksa terpisah memvonis eksplisit
  "anchor keluar bebas fokus keyword halaman sendiri".
  Aturan yang sama masuk AGENTS.md repo standar sebagai
  aturan lintas situs + standar Garuda Blog, PBN, Neurolism,
  Garuda Citizen, Bunda Usaha, Wow Japan, dan Seni Internal
  Link Building. Standar lain tidak diubah: suara "kami",
  paragraf ≤35 kata, hero verdict bombastis, tautan layanan
  hanya bila relevan, nama sumber terverifikasi, arsip akhir
  tahun, kata kunci nyata autocomplete/PAA bukan GSC.
- 28 Des 2026 — Canonical PDF ke artikelnya (§7): pemilik menangkap
  PDF edisi terindeks sebagai duplikat artikelnya (label PDF di SERP)
  dan memutuskan canonical dipasang dari tema tanpa plugin. Tema
  1.0.75 mengintersep PDF uploads dan mengirim header Link canonical
  ke halaman arsip online edisi itu.
