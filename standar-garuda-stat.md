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
- **Sumber primer** — penerbit asli angka: perusahaan pemilik platform,
  BPS, APJII, Bank Indonesia, OJK, Kemendag, Kementerian UMKM, PANDI,
  BSSN, BAKTI/Komdigi, laporan investor. Panel (StatCounter, Ookla,
  Similarweb, GWI) boleh dipakai sebagai pelengkap **berlabel panel**.
  Kompetitor statistik (DataReportal/We Are Social/Meltwater, GoodStats,
  Databoks, dsb.) tidak pernah jadi sumber headline; disebut hanya untuk
  menjelaskan perbedaan definisi.

---

## 1. Struktur situs dan bahasa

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
- **Paragraf maksimal 35 kata** di /stat. Variasi organik, tidak berpola
  satu-kalimat-per-paragraf. Pengecualian: jawaban FAQ, butir Referensi,
  tabel, caption.
- **Long tail diriset dulu, lalu dioptimasi natural di badan artikel** —
  termasuk halaman yang sudah live bila disapu. Tidak ada stuffing, tidak
  ada kueri karangan. Setiap kueri target punya bukti panen (GSC, "Orang
  lain juga menelusuri", People also ask, kalender rilis sumber primer).
  Tiap maksud pencarian diberi rumah yang tepat: judul/meta, judul
  bagian, tabel, FAQ, atau anchor internal — bukan frasa ditumpuk.
- **Judul Statistik pola SERP:** `[Statistik/Data Pengguna + topik +
  tahun]: [angka utama + metrik]`. Kata kunci fokus di depan, ada power
  word/angka yang dipenuhi isi, tanpa clickbait murahan ("Mengejutkan",
  "Wajib Tahu"), tanpa pembuka "Berapa". Meta description SEO + layak
  klik, sedikit bombastis, ada power word.
- **Judul News jurnalistik berisi angka, tanpa nama sumber di judul.**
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
  - **Uji relevansi sebelum menaut, ketiganya wajib lulus:**
    (a) pembaca artikel ini wajar butuh layanan itu pada titik ini;
    (b) kalimatnya menyebut kaitan spesifik dengan topik/angka artikel
    ini, bukan kalimat generik yang bisa ditempel ke artikel mana pun;
    (c) tanpa tautan pun paragrafnya tetap memberi nilai ke pembaca.
    Gagal satu saja = jangan taut; catat alasan lewatinya di laporan/
    registri, itu hasil sah, bukan kekurangan.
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

- Long tail diriset dulu, natural di badan; tidak ada stuffing, tidak ada
  kueri karangan. Setiap kueri target punya bukti sumber panen.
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
- Tautan layanan di News tunduk uji relevansi §3 penuh: News topik
  tidak relevan (mis. pembelajaran online, televisi, pinjaman online,
  QRIS/dompet digital, game, streaming, smartphone, demografi) terbit
  **tanpa** tautan layanan — jangan ditempeli jasa SEO atau layanan
  lain demi kuota, dan jangan memakai paragraf templat generik.

### Mesin otomatis 6 tahap (tidak ada News di luar antrean)

1. **Panen kueri (harian).** Urut prioritas: (1) GSC properti
   stat.garuda.website — impresi tinggi klik rendah, posisi 4–20, kueri
   mendarat di halaman salah intent; (2) "Orang lain juga menelusuri" +
   penelusuran terkait SERP topik kluster; (3) People also ask; (4) kueri
   tahun lama ("…2024", "…2025", "dari tahun ke tahun") → arsip edisi,
   bukan News baru, kecuali ada angka baru; (5) kalender rilis sumber
   primer (laporan kuartalan, BPS, APJII, BI, OJK, PANDI, BSSN, Kemendag)
   — angka baru = calon News hari itu juga. Keluaran: satu baris antrean
   per kueri.
2. **Skor dan saring (ambang tetap).** Skor 0–100: bukti permintaan 40,
   kedekatan intent dengan kluster live 25, ketersediaan angka primer
   bertanggal 25, nilai tautan 10. ≥70 masuk produksi; 50–69 simpan,
   panen ulang minggu depan; <50 buang, catat alasan. Saringan keras
   sebelum skor: duplikat intent dengan News/kluster live = tolak; tidak
   ada angka primer = tolak; hanya panel tanpa label = tolak.
3. **Keputusan bentuk (aturan tetap).** Angka/peristiwa baru bertanggal →
   News baru. Kueri sama, angka lama, belum terjawab → seksi/FAQ kluster,
   bukan News. Kueri tahun lama → arsip edisi tahunan + tautan kluster.
   Perbandingan dua metrik tertukar → News tabel metrik-tertukar.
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

`kueri | bahasa | kluster_tujuan | bukti_panen | angka_utama |
sumber_primer | tanggal_data | skor | bentuk | status | url_live |
hasil_28_hari`

Status: `panen → skor → produksi → qc → live → ukur → selesai/buang`.

Ritme: harian panen GSC + kalender rilis; mingguan panen SERP 3–5
kluster bergiliran dan produksi antrean skor ≥70 urut tertinggi satu per
satu lewat QC; bulanan laporan 28 hari dan pembersihan antrean.

Yang tidak dilakukan sistem ini: News dari kueri karangan/volume tebakan;
menduplikat kluster jadi News; DataReportal/kompetitor sebagai sumber
headline; publish massal serentak.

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
  dekat tautan edisi PDF. Contoh yang sudah live: arsip Desember 2026.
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
- [ ] Long tail terbukti panen dan natural di badan; intent tiap kueri
      punya rumah; tidak ada kanibalisasi kluster/arsip.
- [ ] Tautan: internal kontekstual, angka→kluster, kluster↔News/payung,
      istilah penting tertaut, nol tautan statistik ke Blog lama, nol
      tautan rusak.
- [ ] Relevansi tautan layanan divonis eksplisit per artikel oleh
      pemeriksa terpisah (§3): nol tautan layanan pada topik tidak
      relevan = lulus, bukan gagal, dan pemeriksa tidak boleh memaksa
      menambah demi kuota tepat-satu. Bila ada tautan layanan, ketiganya
      harus terbukti: pembaca wajar butuh di titik itu; kalimat menyebut
      kaitan spesifik topik/angka artikel (bukan templat generik yang
      bisa ditempel ke mana pun); paragraf tetap bernilai tanpa tautan.
      Tautan memaksa = gagal QC; perbaikannya hapus atau tulis ulang
      spesifik topik — bukan pindah tempat. Edisi arsip beku tanpa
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
- Tautan layanan memaksa di tempat tidak relevan, kuota
  tepat-satu-per-artikel, paragraf layanan templat generik (mis. pola
  "angka besar lalu berhenti di kagum … pintu masuk bersama klien"),
  menggagalkan QC karena nol tautan layanan, atau paragraf penjualan
  layanan templat di edisi arsip beku (§3, §7).
- Membuat arsip tahun berjalan di tengah tahun yang menduplikasi/
  mengkanibal halaman hidup, atau memperbarui arsip edisi yang sudah
  dibekukan di akhir tahun mengikuti data baru (§7).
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
