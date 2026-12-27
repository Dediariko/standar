# Seni Internal Link Building

**Status: FINAL — disetujui pemilik 7 Desember 2026 sesudah pilot selesai.** Pilot: artikel teknik pyramid (post 26218), 7 Desember 2026 — lihat "Hasil pilot" di bawah.
**Tanggal:** 7 Desember 2026 (final sesudah pilot)
**Revisi:** 8 Desember 2026 — Pasal 4.7 + Pasal 8.9 ditambahkan atas putusan pemilik (contoh 37971); Pasal 4.8 + Pasal 8.10 ditambahkan atas putusan pemilik (standar baku definisi, 8 Desember 2026); Pasal 4.9 + Pasal 8.11 ditambahkan atas putusan pemilik (uji klik "bagaimana", 8 Desember 2026); pengecualian layanan di Pasal 4.8 + 8.10 atas putusan pemilik (guest post sebagai layanan yang dibeli, 8 Desember 2026).
**Revisi:** 9 Desember 2026 — Pasal 5.1a + Pasal 8.12 diperbaiki atas putusan pemilik (target "SEO" polos: /blog/belajar-seo/ → /blog/apa-itu-seo/ — halaman definisi SEO sudah ada live, terverifikasi 9 Desember 2026).
**Sumber studi:** artikel "Link Building: Panduan Komprehensif Untuk SEO Terbaru" (blog Garuda Website, terbit 15 November 2026, diubah 6 Desember 2026) + artikel pemilik lainnya + artikel "10 Cara Mendapatkan Backlink dari Google Gratis" sebagai pembanding bermasalah + pilot artikel teknik pyramid (7 Desember 2026) + bank data 220 tautan verbatim dari 7 artikel model (`~/workspace/tmp-verif/bank-data-tautan-natural.md`).
**Ruang lingkup:** aturan inti di dokumen ini ditulis UMUM — berlaku di situs mana pun. Contoh boleh dari Garuda Website, tetapi pasalnya harus bisa dibaca dan dipakai tim situs lain tanpa mengubah intinya. Penyesuaian per situs ada di Lampiran A.

**Rujukan (tidak diduplikasi di sini):** Standar Penulisan Terbaik §9.3 (kombinasi per seksi) dan skill Seni Link Building §9 (tautan internal sebagai fondasi). Bila dokumen ini dan rujukan itu berbunyi berbeda, yang dicatat di Pasal 11 yang berlaku sebagai catatan pertentangan — jangan diam-diam memilih salah satu.

---

## Pasal 1 — Prinsip dasar

1.1. **Tautan dibuat untuk pembaca, bukan untuk mesin.** Uji pertama setiap tautan: apakah pembaca halaman sumber bisa MEMAKAI halaman tujuan di titik itu? Bukan "apakah topiknya sama", melainkan "apakah halaman tujuan menjawab rasa penasaran pembaca di titik itu?"

1.2. **Uji kedua: berani dibuat di depan tim Google.** Tautan yang lolos adalah tautan yang tidak bisa dibedakan dari tautan editorial yang diperoleh secara alami — kontekstual, relevan, di dalam isi, dengan alasan yang bisa dijelaskan tiga bulan kemudian.

1.3. **Tautan di dalam isi lebih berharga daripada tautan template.** Tautan kontekstual di badan artikel berbobot lebih besar daripada tautan di footer, sidebar, navigasi, atau widget. Tautan template (menu, sidebar, related posts, footer) bukan tautan editorial — jangan menghitungnya sebagai tautan artikel.

1.4. **Otoritas internal mengalir lewat tautan.** Halaman tanpa satu pun tautan masuk dari halaman lain di situs yang sama adalah halaman yatim — Google sulit menemukannya dan pembaca tidak akan sampai ke sana. Setiap artikel baru wajib punya minimal satu tautan masuk dari artikel lain yang relevan, dan setiap artikel wajib menaut keluar ke artikel lain yang relevan.

1.5. **Yang disimpan adalah yang tampil.** Tidak ada tautan otomatis yang muncul saat render. Tautan yang tidak ada di konten tersimpan tidak ada di halaman. Jangan pernah mengandalkan tautan otomatis sebagai tautan artikel.

1.6. **Tidak ada jumlah tautan internal yang ideal.** Google tidak menetapkan angka. Yang dinilai adalah apakah tiap tautan lolos uji pembaca (Pasal 1.1) — bukan berapa banyaknya.

## Pasal 2 — Kombinasi per seksi (§9.3)

2.1. **Satu seksi, dua tautan.** Setiap seksi (di bawah satu H2) memuat: (a) satu tautan kontekstual di badan — di titik keingintahuan tertinggi pembaca, dengan jangkar yang menamai topik halaman tujuan; dan (b) satu baris "Baca juga:" di akhir seksi.

2.2. **Format persis baris "Baca juga:".** `Baca juga: [judul halaman tujuan verbatim](tautan)` — jangkarnya adalah judul halaman tujuan kata demi kata. Baris ini berdiri sebagai paragraf sendiri di akhir seksi.

2.3. **Kontekstual dan "Baca juga:" harus ke halaman BERBEDA.** Tidak pernah dua tautan dalam satu seksi menuju halaman yang sama. Bila hanya ada satu halaman relevan, pakai satu tautan saja.

2.4. **Keduanya harus lolos uji pembaca.** Bila tidak ada halaman yang benar-benar relevan untuk seksi itu, seksi itu tidak menaut — jangan memaksakan. Seksi tanpa tautan dicatat alasannya, bukan diisi tautan asal-asalan.

2.5. **Tidak pernah menaut di dalam H2/H3.** Judul seksi harus bersih. Bila judul seksi diadaptasi dari suatu sumber, tautan sumbernya diletakkan di kalimat badan di bawah judul itu — bukan di dalam judul.

2.6. **Pengecualian 7 Desember 2026 (putusan pemilik).** Draf boleh dipasang TANPA baris "Baca juga:" bila baris itu menggagalkan LOLOS 0 checker (checker menghitung baris itu sebagai prosa dan jangkar verbatim-nya sebagai pasangan sapuan) — dengan syarat tautan kontekstual inline tetap ada di tiap seksi. Pengecualian ini per artikel, dicatat di laporan, dan bukan norma baru. Norma tetap Pasal 2.1.

2.7. **Pilar lama (grandfathering).** Artikel yang terbit sebelum §9.3 (5 Desember 2026) dan belum pernah di-refresh tidak wajib dirombak hanya demi baris "Baca juga:". Saat artikel itu di-refresh, §9.3 berlaku penuh. Contoh: panduan link building yang dipelajari (terbit 15 November 2026) punya 0 baris "Baca juga:" — itu keadaan lama yang ditoleransi, bukan model yang ditiru.

2.8. **Penunjuk lama "Baca:".** Bentuk "Baca: [judul tertaut]" adalah pendahulu "Baca juga:" (dipakai artikel lama). Jangan mencampur keduanya dalam satu artikel baru. Saat refresh, penunjuk "Baca:" diganti bentuk §9.3 bila seksi itu dirombak; bila tidak dirombak, dibiarkan apa adanya.

2.9. **Bila tidak ada jangkar, tambah kalimat — jangan paksa tautan (cara pilot).** Bila suatu topik penting belum punya kalimat yang bisa ditautkan, tambahkan SATU kalimat baru yang jujur tentang topik itu di seksi yang tepat, lalu tautkan frasa topikal di kalimat baru itu. Kalimat baru memakai awalan yang belum pernah dipakai sebagai awalan di artikel itu (hitung dulu — batas 2× per awalan tetap berlaku). Contoh pilot: seksi otoritas halaman belum punya kalimat tentang otoritas domain dan tautan beracun, maka ditambah dua kalimat ("Berbeda dengan otoritas halaman, otoritas domain mengukur kekuatan seluruh domain..." dan "Bukan semua tautan membantu: tautan beracun dari situs spam...") — awalan "Berbeda"/"Bukan" dipilih karena 0×, dan keduanya lolos. Kalimat tambahan harus benar isinya dan nyambung dengan seksi itu — bukan kalimat tempelan demi tautan.

## Pasal 3 — Aturan jangkar

3.1. **Jangkar "Baca juga:" = judul target verbatim.** Kata demi kata, termasuk angka dan tanda baca judul target.

3.2. **Jangkar kontekstual = frasa topikal yang alami.** Jangkar menyebut nama topik halaman tujuan di dalam kalimat yang mengalir ("strategi backlink piramid", "backlink dari media nasional", "layanan jasa backlink"). Bukan "klik di sini", bukan "baca selengkapnya", bukan URL polos.

3.3. **Variasikan jangkar untuk target yang sama.** Satu halaman tujuan boleh ditaut berkali-kali dalam satu artikel dengan jangkar berbeda-beda — asalkan tiap kemunculannya lolos uji pembaca. Jangan mengulang satu jangkar exact-match yang sama berkali-kali. Contoh dari panduan yang dipelajari: halaman /backlink/ ditaut 4× dengan 4 jangkar berbeda ("layanan pembuatan backlink", "Garuda Backlink", "penyedia jasa backlink", "jasa backlink").

3.4. **Jangkar harus dirawat.** Bila judul halaman tujuan berubah, jangkar verbatim yang menunjuknya ikut kedaluwarsa. Saat refresh, periksa jangkar "Baca juga:" terhadap judul target saat ini. Contoh temuan studi: jangkar "Apa Itu Backlink: Defenisi, Fungsi + 10 Fakta Terbaru" di panduan sudah tidak sama dengan judul target saat ini ("Apa itu Backlink: Panduan Komprehensif Untuk SEO Terbaru") — ejaan "Defenisi" pun sudah tidak dipakai targetnya.

3.5. **Jangkar tidak boleh salah eja.** Periksa ejaan jangkar sebelum pasang. Contoh temuan studi: jangkar "Cara agar backlink cepat terindkes" (huruf "e" hilang dari "terindeks") di panduan.

3.6. **Jangan menaut ke diri sendiri.** Artikel tidak menaut ke dirinya sendiri — kecuali jangkar dalam halaman yang sama (daftar isi). Bila suatu kalimat merujuk ke bagian lain artikel yang sama, pakai jangkar `#bagian` tanpa tautan keluar.

3.7. **Label tebal di daftar boleh ditautkan (cara pilot).** Label yang dicetak tebal di awal butir daftar (mis. "Relevansi topik." di daftar lima faktor) boleh dibungkus tautan — jangkarnya label itu sendiri, titik di luar anchor tetapi di dalam tebal. Syaratnya sama: label itu harus menamai topik halaman tujuan, dan halaman tujuan harus relevan dengan seksi itu. Contoh pilot: `<strong><a href=".../relevansi-tautan/">Relevansi topik</a>.</strong>` → artikel Relevansi Tautan.

3.8. **Periksa dulu apa yang sudah tertaut (cara pilot).** Sebelum menambah tautan, periksa apakah frasa itu sudah tertaut di seksi yang sama — tautan yang sudah ada tidak ditambah lagi. Contoh pilot: pemilik bertanya mengapa "otoritas halaman" di kalimat baru tidak ditautkan — ternyata frasa itu SUDAH tertaut di kalimat pembuka seksi yang sama (→ /blog/page-authority/). Keputusan: dibiarkan apa adanya; tidak ada tautan ganda untuk satu frasa dalam satu seksi.

3.9. **Jangkar menyesatkan adalah temuan (cara pilot).** Jangkar harus menggambarkan halaman tujuan — jangkar yang mengarahkan pembaca ke halaman yang bukan itu adalah cacat, berapa pun relevansi katanya. Contoh pilot: jangkar "dasar piramida" menunjuk ke /backlink/pyramid/ — pemilik menilai menyesatkan (halaman tujuan bukan tentang "dasar piramida"), tautan dicabut dari frasa itu dan diganti kalimat baru dengan jangkar "penyedia jasa backlink piramid" yang menggambarkan isi halaman tujuan. Bila ragu apakah jangkar menggambarkan tujuan, tanyakan: "bila pembaca mengklik ini, apakah ia mendapat halaman yang ia kira?"

3.10. **Jangkar teks definisi diutamakan (pemilik 12 Desember 2026).** Jangkar tautan istilah definisi mengutamakan frasa definisi lengkap — istilah + kepanjangannya dalam kurung, mis. "SEO (Search Engine Optimization)". Bila frasa lengkap itu tidak ada di teks, baru jangkar pendek: "SEO", "search engine optimisation", atau "optimasi mesin pencari". Daftar justifikasi jangkar builder wajib menyatakan pilihan ini.

3.11. **Satu anchor teks = satu tautan per halaman (pemilik 12 Desember 2026).** Setiap satu anchor teks hanya boleh satu tautan dalam satu halaman. Pengecualian: anchor teks dalam bentuk lain — "SEO (Search Engine Optimization)" dan "optimasi mesin pencari" adalah dua bentuk berbeda, masing-masing boleh satu tautan. Duplikat bentuk yang sama adalah temuan. Ini memperketat Pasal 3.8 (satu frasa satu seksi) menjadi satu halaman.

3.12. **Anchor boleh berbentuk kalimat/klausa panjang (pemilik 12 Desember 2026).** Anchor teks tidak harus frasa pendek — boleh berbentuk kalimat/klausa panjang deskriptif yang menjelaskan topik tujuan, bentuknya diatur mengikuti kalimatnya: klausa utuh tidak dipotong di tengah, terbaca alami sebagai bagian kalimat. Tetap berlaku Pasal 3.11 (satu anchor satu tautan) dan Pasal 3.10 (frasa definisi lengkap diutamakan bila ada).

3.13. **Potensi anchor terputus kata penghubung diatur (pemilik 12 Desember 2026).** Frasa berpotensi anchor yang terputus kata penghubung ("yang", "dan", "untuk", "dalam") atau potensi kalimat untuk maksud yang relevan diatur, bukan dibiarkan: anchor mengambil klausa utuh sekalian sesudah kata penghubungnya, atau kalimat disusun ulang supaya frasa anchor utuh tanpa terputus — selama terbaca alami.

3.14. **Anchor kalimat panjang = pekerjaan manual saja (pemilik 12 Desember 2026).** Anchor bentuk kalimat panjang (Pasal 3.12) dan pengaturan potensi terputus kata penghubung (Pasal 3.13) dikerjakan manual, tidak dimasukkan ke aturan plugin. Plugin hanya istilah definisi bentuk baku — boleh beberapa bentuk anchor per target.

3.15. **Penegakan mekanis Pasal 3.10–3.11 — Penjaga Anchor wajib semua paket (pemilik 13 Desember 2026, "Bangun, wajib semua paket").** Setiap paket draf/refresh semua situs wajib lolos `~/workspace/rnd/cek-anchor/penjaga-anchor.py` sesudah verifikasi paket dan sebelum dinyatakan siap / meminta gate. Alat itu memeriksa anchor teks dobel di satu halaman (3.11), anchor nyasar ke figcaption/caption atau markup tautan di atribut alt/title, dan frasa definisi lengkap yang ada di teks tetapi anchornya hanya bentuk pendek (3.10). Exit 0 LOLOS, 1 TIDAK LOLOS, 2 GALAT; temuan berarti paket dikembalikan untuk diperbaiki, bukan diadjudikasi sendiri. Relevansi, mutu jangkar, dan kata penghubung (3.12–3.14) tetap dinilai manual dan di gate.

3.16. **Fokus keyword bukan anchor tautan keluar (aturan baku seluruh situs, pemilik 27 Desember 2026).** Pemilik: "Aturan baku.. fokus keyword tidak boleh jadi anchor teks untuk tautan keluar.." lalu "Masukkan standar untuk seluruh situs." Fokus keyword halaman itu sendiri — frasa target judul/slug/meta halaman tersebut — tidak boleh menjadi anchor teks tautan keluar dari halaman itu, ke halaman/domain mana pun di luar halaman itu: sumber data, media, jurnal/otoritas, kompetitor, Referensi, maupun ekosistem Garuda lain (root/blog/themes/layanan//stat/Citizen). Anchor yang memuat frasa fokus secara utuh juga dilarang, bukan hanya yang persis sama; beda huruf besar-kecil tetap dihitung sama. Alasannya: anchor fokus keyword sinyal relevansi terkuat; memberikannya ke halaman orang lain menguatkan pesaing/sumber untuk kata kunci kita sendiri. Fokus keyword dipakai untuk judul, slug, meta, H2/FAQ halaman itu, dan anchor internal yang menunjuk ke halaman itu. Cara benar: sumber tetap dinamai dan ditaut di badan, anchor diganti frasa deskriptif spesifik sumber/peristiwa/tanggal; judul sumber yang sama dengan atau memuat utuh fokus keyword tidak dijadikan anchor Referensi — judul teks biasa, tautan pada nama penerbit/tanggal. Batas: anchor internal/"Baca juga:" memakai fokus/judul halaman tujuan (Pasal 3.1) tetap benar dan dipertahankan; bila judul tujuan memuat utuh fokus halaman ini, itu tanda kanibal/anchor bermasalah — jangan pakai baris itu, pilih tujuan lain atau catat alasannya. Nama sumber boleh di judul/slug bila intent pencarian nyata terbukti (pengecualian /stat) — aturan anchor ini tidak membatalkannya. Kasus pemicu: News /stat Digital 2027, fokus `digital 2027 global overview report` jadi anchor keluar ke DataReportal — gagal; lulus "laporan DataReportal tentang pengguna internet Tiongkok, India, dan Indonesia".

## Pasal 4 — Relevansi dan sasaran landing page

4.1. **Aturan relevansi (putusan pemilik 4 Desember 2026).** Tautan harus relevan dengan topik artikel. Artikel bertopik X menaut ke halaman X, bukan ke layanan lain. Bila ragu, tautkan ke beranda. Pelanggaran adalah temuan.

4.2. **Tabel sasaran: topik artikel → halaman layanan yang benar (contoh Garuda Website).** Tabel ini contoh — tiap situs mengisi tabelnya sendiri di Lampiran A.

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

4.3. **Tautan layanan TIDAK PERNAH ke /services/.** Di Garuda Website, /services/ bukan halaman layanan — tautan layanan selalu ke halaman layanan yang relevan (tabel di atas) atau ke beranda. (Di situs lain aturan ini bisa berbeda — lihat Lampiran A.)

4.4. **Kecocokan kata bukan kecocokan topik.** Kata yang sama belum tentu topik yang sama — periksa MAKNA kata itu di kalimatnya, bukan sekadar kehadirannya. Contoh temuan studi: artikel "Haruskah Membeli Backlink" memuat kata "premium" 2× — tetapi keduanya tentang biaya membangun PBN ("beli template premium", "proses indeks premium"), bukan tentang layanan Backlink Premium. Menautkan kata itu ke /backlink/premium/ adalah tautan yang salah sasaran meski katanya cocok.

4.5. **Identitas penulis bukan CTA topikal (pembeda yang mengikat).** Ada dua jenis tautan ke halaman layanan, dan aturannya berbeda:
- **(a) Tautan identitas:** kalimat yang memperkenalkan SIAPA penulisnya atau apa mereknya — peran/jabatan penulis, nama merek di tanda tangan atau baris atribusi. Targetnya mengikuti identitas itu (halaman layanan yang sesuai peran, atau beranda untuk atribusi merek). Tautan ini TIDAK tunduk pada Pasal 4.1 — penulis backlink yang juga konsultan SEO boleh menautkan perannya ke halaman konsultan.
- **(b) Tautan topikal (CTA):** kalimat yang merekomendasikan layanan untuk KEBUTUHAN pembaca ("Mau pola tautan yang bersih? ... lewat layanan ..."). Targetnya HARUS halaman layanan yang sesuai topik artikel (Pasal 4.1). Inilah yang dilanggar artikel "10 Cara Mendapatkan Backlink dari Google Gratis": CTA penutupnya menawarkan "layanan SEO" di artikel backlink — diperbaiki menjadi "layanan backlink Garuda" ke /backlink/.
- **Uji pembeda:** "Apakah kalimat ini merekomendasikan layanan untuk kebutuhan pembaca (topikal), atau memperkenalkan siapa penulisnya (identitas)?" Bila jawabannya topikal, Pasal 4.1 berlaku penuh.

4.6. **Jangkar merek mengikuti apa yang dibicarakan kalimat.** Jangkar yang sama boleh menunjuk target berbeda bila konteks kalimatnya berbeda — tetapi targetnya harus cocok dengan apa yang dibicarakan kalimat itu. Contoh: jangkar "Garuda SEO" menunjuk /jasa-seo/ di dalam paragraf kredensial penulis panduan ("penyedia layanan pembuatan backlink di Garuda SEO"), tetapi menunjuk beranda di baris atribusi artikel "Relevansi Tautan" ("oleh Garuda SEO — data ini bebas dikutip"). Yang menentukan bukan jangkarnya, melainkan isi kalimatnya.

4.7. **Target "Baca juga:" mengikuti topik seksi yang PALING relevan — bukan artikel yang kebetulan terkait (putusan pemilik 8 Desember 2026).** Bila seksi membahas suatu topik umum, baris "Baca juga:"-nya menunjuk ke PANDUAN topik itu — bukan ke artikel khusus yang hanya bersinggungan dengan topik itu. Uji: "bila pembaca selesai membaca seksi ini, halaman apa yang PALING ia butuhkan selanjutnya?" — bukan "halaman apa yang masih ada kaitannya?" Contoh: strategi ke-2 di "10 Strategi Pemasaran Produk Jitu: Modal Kecil, Untung Besar" (post 37971) membahas dasar SEO — riset kata kunci, judul halaman, kecepatan gambar. Baris "Baca juga:"-nya yang lama menunjuk "10 Cara Mendapatkan Backlink dari Google Gratis"; yang benar menunjuk "Panduan Belajar SEO Untuk Pemula Step By Step Terbaru" (post 28058, /blog/belajar-seo/). **Jangan memakai "Baca juga:" sebuah seksi untuk mendorong artikel yang sudah ditindaklanjuti program lain.** Artikel backlink itu sudah ditindaklanjuti SEO — paragraf pembeda + tautan masuk baru (perlakuan eksperimen indeks, 7 Desember 2026). Mendorongnya lagi dari seksi yang topiknya bukan backlink adalah tautan paksa yang berkedok relevan.

4.7a. **Dasar penilaian "Baca juga:" adalah relevansi (putusan pemilik 11 Desember 2026).** "Baca juga, itu harus relevan dengan niat pencarian, relevan dengan topik yang diminati, atau bukti, penguat data dan sejenisnya." Penilaian baris "Baca juga:" berangkat dari tiga dasar itu: (1) relevan dengan niat pencarian pembaca seksi tersebut; (2) relevan dengan topik yang diminati pembaca; (3) berfungsi sebagai bukti/penguat data bagi isi seksi. **Sub-klaster tidak masalah** bila artikelnya relevan dengan topik dan menjadi penguat data ("Saya kira, jika artikel nya relevan dengan topik dan menjadi penguat data tidak masalah ke sub cluster", pemilik 11 Desember 2026) — Pasal 4.7 adalah penerapan dasar ini, bukan larangan mutlak menunjuk sub-klaster. Yang tetap temuan: baris "Baca juga:" yang tidak relevan, tidak menguatkan, atau sekadar mengisi baris. Alasan relevansi/penguat data tiap baris wajib tertulis di daftar justifikasi builder supaya bisa dinilai di gate.

4.8. **Istilah definisi menaut ke halaman definisi (putusan pemilik 8 Desember 2026 — standar baku).** Setiap kata/istilah yang menyangkut definisi di dalam tautan WAJIB menaut ke halaman definisi — artikel definisi ("Apa Itu …" / hub definisi klaster) — BUKAN ke sub-klaster, merek, atau panduan terkait. Uji: "bila pembaca mengklik istilah ini, apakah ia mendapat definisi istilahnya?" Contoh: "franchise" → "Apa Itu Franchise", bukan "Franchise Chatime"; "dropshipping" → halaman definisi dropshipping, bukan artikel peluang usaha bermodel dropshipping. Bila istilah itu belum punya halaman definisi, jangan mengarang target — catat sebagai kesenjangan konten (seperti IDE 7 Guest Post) dan biarkan tautan itu tidak dipasang sampai artikel definisinya ada. Aturan ini berlaku untuk tautan kontekstual maupun baris "Baca juga:" — dan melengkapi korolari klaster (Pasal 4.7): bila halaman definisi sekaligus hub klaster, ia adalah target yang benar di kedua sisi.

**Pengecualian — istilah yang dibahas sebagai LAYANAN yang dibeli (putusan pemilik 8 Desember 2026).** Bila kalimatnya membahas istilah itu sebagai layanan yang dibeli/digunakan — harga, vendor, penawaran — bukan sebagai konsep yang dijelaskan, targetnya adalah halaman layanan yang relevan (Pasal 4.1/4.5b), karena pertanyaan klik pembaca di titik itu adalah soal layanannya. Contoh: "Guest post lewat vendor di DR 80+ rata-rata US$2.983" → /guest-post/ (halaman "Jasa Guest Post"), bukan halaman definisi — kalimatnya soal membeli guest post, jadi layananlah yang menjawab klik itu. Pengecualian ini hanya berlaku untuk kalimat yang membahas istilah sebagai layanan; kalimat yang menjelaskan/mendefinisikan istilah itu tetap mengikuti Pasal 4.8.

4.8a. **Artikel manual juga wajib menautkan istilah definisi (putusan pemilik 13 Desember 2026).** Artikel yang internal link-nya dikerjakan manual — termasuk yang dikecualikan dari plugin — tetap wajib menautkan istilah definisi yang disebut di dalamnya ke halaman definisi komprehensifnya, pada penyebutan pertama yang layak, termasuk di pembuka sebelum Daftar Isi. Pengecualian plugin bukan pengecualian dari kewajiban ini: plugin adalah corong otoritas untuk artikel non-manual, pekerjaan manual adalah corong yang sama untuk artikel manual. Contoh: "website" dan "hosting" yang disebut di pembuka artikel manual wajib tertaut ke halaman definisinya masing-masing, walaupun target yang sama juga tertaut lagi di seksi lain dengan bentuk anchor berbeda (Pasal 3.11). Istilah definisi yang disebut tanpa tautan pada penyebutan pertamanya adalah temuan gate.

4.8b. **Varian dwibahasa satu target (putusan pemilik 13 Desember 2026).** Istilah definisi berbahasa Inggris dan padanan Indonesianya adalah satu kelompok varian menuju halaman definisi yang sama — berlaku untuk aturan plugin tautan otomatis maupun tautan manual. Urutan prioritas: frasa definisi lengkap, istilah Inggris baku, padanan Indonesia baku, singkatan. Maksimal satu tautan per target, sehingga bentuk yang muncul pertama di artikel yang tertaut, mengikuti bahasa artikel itu. Padanan Indonesia hanya dimasukkan bila tidak ambigu (mis. "tautan internal", "otoritas domain", "kesadaran merek"); kata generik yang bisa berarti lain (mis. "prospek" untuk leads) tidak dijadikan frasa. Penyebutan pertama istilah ditulis dua bahasa, sesudahnya konsisten satu bahasa.

4.9. **Target tautan menjawab pertanyaan pembaca saat mengklik — uji "bagaimana" (putusan pemilik 8 Desember 2026 — standar baku).** Saat pembaca mengklik sebuah tautan, mereka sedang bertanya sesuatu — dan bila kalimatnya menyajikan sebuah CONTOH atau HASIL ("X tampil di AI Overviews", "X menaikkan penjualan 3×"), pertanyaan itu hampir selalu "BAGAIMANA caranya?" — bukan "ceritakan soal X itu sendiri". Maka target tautan adalah halaman yang menjelaskan CARA/metode di balik contoh itu (halaman panduan) — BUKAN halaman tentang contoh itu sendiri. Uji: "saat orang klik tautan ini, apa yang ingin mereka tahu — bagaimana contoh ini terjadi, atau soal contoh itu sendiri?" Bila jawabannya "bagaimana", tautkan ke panduan. Contoh: kalimat "Ulasan franchise Shizuka Takoyaki tampil sebagai kartu sumber di AI Overviews" — pembaca yang mengklik "franchise Shizuka Takoyaki" ingin tahu bagaimana Shizuka bisa muncul di AI Overviews, bukan profil waralaba Shizuka — maka tautan mengarah ke panduan "AI SEO: 5 Cara Google Agar Muncul di AI Overviews" (/blog/ai-seo/), bukan ke artikel Franchise Shizuka Takoyaki. Aturan ini melengkapi Pasal 3.9, bukan melanggarnya: jangkar tidak menyesatkan bila targetnya menjawab pertanyaan klik pembaca — jangkar menyebut contohnya, target menjawab caranya. Bila halaman panduan itu sudah tertaut sekali di artikel yang sama, tautan kedua ke panduan yang sama DIIZINKAN bila uji klik di kalimat itu yang memintanya ("buatkan lagi", putusan pemilik 8 Desember 2026) — catat sebagai pengecualian atas izin pemilik, bukan pelanggaran Pasal 7.5. Aturan ini berlaku untuk tautan kontekstual; baris "Baca juga:" tetap mengikuti Pasal 4.7; dan bila jangkarnya adalah ISTILAH definisi, Pasal 4.8 yang berlaku (istilah → halaman definisi).

4.10. **Angka menaut artikel statistik kita (standar baku pemilik 17 Desember 2026 ~19:10 WIB).** Artikel yang menyebut angka pasar/statistik wajib memakai angka nyata bersumber + tahun, dan angka/topik angka itu ditaut kontekstual ke artikel statistik relevan kita bila sudah live. Itulah guna artikel statistik kita: rujukan data internal yang menguatkan artikel lain. Jangkar menamai topik statistiknya secara alami pada kalimat angka atau kalimat data terdekat; kalimat tidak dipaksakan, tautan tidak dipasang ke artikel belum live, dan celah artikel statistik dicatat di paket sebagai kandidat. Paket berjalan diaudit terhadap pasal ini sebelum disebut selesai.

## Pasal 5 — Cara pemilik menaut ke landing page (referensi)

Bagian ini mendokumentasikan cara pemilik sendiri menaut ke landing page di artikel-artikelnya — dipelajari dari panduan link building (8 tautan landing), artikel "Relevansi Tautan", dan "Panduan Belajar SEO Untuk Pemula". Pola-pola ini adalah REFERENSI yang sudah terbukti — tiru polanya, jangan tiru kalimatnya kata demi kata.

**Prinsip yang mengikat semua pola ini (arahan pemilik 7 Desember 2026): promosi landing page SANGAT HALUS — tautan layanan dibungkus sebagai rujukan alami di dalam kalimat yang memang membahas topik itu, sampai tidak terlihat seperti promosi.** Bila pembaca merasa sedang ditawari sesuatu, tautannya sudah terlalu kasar.

5.1. **Pola kredensial (paragraf perkenalan penulis).** Di awal artikel, penulis memperkenalkan dirinya — dan tiap peran/layanan yang disebut ditautkan ke halaman landing-nya. Contoh dari panduan: "Tentu ditambah dengan pengalaman saya berkecimpung lebih dari 7 tahun sebagai **Konsultan SEO** [→ /jasa-seo/konsultan/], penyedia **layanan pembuatan backlink** [→ /backlink/] di **Garuda SEO** [→ /jasa-seo/]." Tiga tautan landing dalam satu paragraf — semuanya lolos uji pembaca, karena kalimat itu MEMANG tentang siapa penulisnya dan apa layanannya.

5.1a. **Istilah peran SEO → halaman Jasa SEO (arahan pemilik 8 Des 2026 ~18:15 WIB).** Istilah yang menamai profesi/orang SEO — "pakar SEO", "ahli SEO", "praktisi SEO", dan sejenisnya (konsultan SEO, spesialis SEO) — ditautkan ke halaman Jasa SEO (/jasa-seo/), bukan ke artikel definisi atau panduan. Alasan: pembaca yang mengklik nama peran itu ingin tahu soal jasa/pakar SEO Garuda — ini pola kredensial/peran, kelanjutan 5.1, bukan pengecualian Pasal 4.8. Satu target satu tautan per artikel tetap berlaku: bila artikel sudah menaut ke /jasa-seo/ lewat jangkar lain, peran kedua tidak ditautkan. CATATAN (putusan pemilik 8 Des 2026 ~18:23 WIB, "Seharusnya ke definisi SEO"): kata "SEO" polos (disiplin/ilmu, bukan orang) BUKAN istilah peran — targetnya halaman definisi SEO, yaitu /blog/apa-itu-seo/ (halaman "Apa itu SEO? Definisi + Dasar-Dasar SEO Untuk Pemula" — sudah ada live, terverifikasi 9 Des 2026; koreksi atas catatan lama yang menyebut belum ada artikel "Apa Itu SEO" tersendiri dan menunjuk /blog/belajar-seo/). Jangan pernah menautkan "SEO" polos ke /jasa-seo/.

5.2. **Pola tanda tangan (sitiran merek di penutup kutipan).** Nama merek ditulis di dalam `<cite>` penutup sebuah blockquote — seperti tanda tangan di akhir kutipan. Contoh dari panduan: kutipan "Kita sudah tahu bahwa, backlink berkualitas tinggi mampu memberi dampak pada SEO. Namun, jika salah strategi, backlink justru memberi racun yang dapat menenggelamkan situs Anda ke halaman paling belakang. Jadi berhati-hatilah…" ditutup sitiran "**Garuda SEO**" [→ /jasa-seo/]; kutipan tentang Google PageRank ditutup sitiran "**Garuda Backlink**" [→ /backlink/]. Pola ini hanya dipakai sekali per merek per artikel, hanya di penutup kutipan yang memang dikutip dari merek itu — jangan dipakai di tiap seksi, dan jangan dipakai tanpa kutipan di atasnya. (Dikoreksi 7 Des 2026 dari bank data: bentuk aslinya sitiran blockquote, bukan paragraf yang hanya berisi nama merek.)

5.3. **Pola inline saat layanan menjadi topik.** Tautan layanan diletakkan di kalimat yang MEMANG membahas layanan itu. Contoh dari panduan: "Untuk **backlink dari media nasional** [→ /backlink/media-nasional/] di Indonesia, itu berkisar antara 1 hingga 5 juta rupiah." — kalimat tentang harga backlink media → tautan ke halaman backlink media. Contoh dari "Panduan Belajar SEO": "Pelaku bisnis yang menyediakan layanan **Jasa SEO di Jakarta** [→ /jasa-seo/] tentu ingin tetangga memakai keahliannya..." — kalimat tentang jasa SEO Jakarta → tautan ke halaman jasa SEO.

5.4. **Pola jawaban FAQ.** Jawaban atas pertanyaan "bagaimana memulai" boleh ditutup dengan penawaran layanan — bila layanan itu memang jawaban atas pertanyaan tersebut. Contoh dari panduan (FAQ "Bagaimana Cara Memulai Link Building?"): "Atau gunakan layanan **jasa backlink** [→ /backlink/] dari kami!"

5.5. **Pola atribusi (nama merek → beranda).** Di baris atribusi/kredit ("oleh Garuda SEO — data ini bebas dikutip..."), nama merek ditautkan ke BERANDA, bukan ke halaman layanan. Contoh dari "Relevansi Tautan" dan "Panduan Belajar SEO": "Garuda SEO" / "Garuda Website" → https://www.garuda.website/. Atribusi bukan penawaran — targetnya beranda.

5.6. **Jangkar selalu bervariasi.** Untuk satu halaman landing yang sama, pemilik tidak pernah mengulang satu jangkar yang sama dalam satu artikel. Empat tautan ke /backlink/ di panduan memakai empat jangkar berbeda ("layanan pembuatan backlink", "Garuda Backlink", "penyedia jasa backlink", "jasa backlink") — semuanya frasa nama layanan yang alami.

5.7. **Yang TIDAK dilakukan pemilik.** Di ketiga artikel yang dipelajari, pemilik TIDAK PERNAH: memakai jangkar "klik di sini"; menautkan layanan di tengah kalimat yang tidak membahas layanan itu; mengulang satu jangkar exact-match untuk satu target; menautkan layanan ke /services/; menaruh tautan layanan di dalam judul seksi.

## Pasal 6 — Semua tautan internal manual

6.1. **Semua tautan internal adalah MANUAL — tersimpan di konten.** Tidak ada tautan otomatis saat render. Tautan yang dihitung sebagai tautan artikel adalah tautan yang TERSIMPAN di konten — hanya itu.

6.2. **Tautan otomatis lama yang masih tampil di render (bila ada) adalah sisa — bukan tautan artikel.** Laporkan ke room Garuda Website; jangan menyisipkan tautan manual untuk menutupinya, dan jangan menghitungnya sebagai tautan artikel.

6.3. **Bila brief lama masih menyebut daftar kata kunci tautan otomatis, abaikan.** Pekerja tidak menambah, meninjau, atau mencabut daftar itu. Laporkan ke induk supaya brief diperbaiki.

## Pasal 7 — Larangan

7.1. Tautan di dalam H2/H3 — judul seksi harus bersih dari tautan apa pun (internal, eksternal, maupun jangkar kosong).

7.2. Tautan paksa — tautan yang dipasang hanya karena targetnya "harus" ditaut, padahal kalimatnya tidak membahas topik itu.

7.3. Tautan ke /services/ (khusus Garuda Website — lihat Lampiran A) — halaman layanan selalu ditaut langsung ke halaman layanannya.

7.4. Jangkar umum — "klik di sini", "baca selengkapnya", "di sini", URL polos sebagai jangkar.

7.5. Duplikasi tanpa alasan — dua tautan ke halaman yang sama dalam satu seksi, atau tautan yang sama diulang di tiap seksi tanpa alasan pembaca.

7.6. Tautan ke diri sendiri — kecuali jangkar dalam halaman yang sama (daftar isi).

7.7. Tautan internal berantai redirect — tautan internal harus menunjuk langsung ke URL akhir, bukan ke URL yang me-redirect. Contoh: tautan ke /metode-link-building/ (yang me-redirect 301 ke /blog/metode-link-building/) harus ditulis langsung ke /blog/metode-link-building/.

7.8. Nofollow untuk tautan internal — `rel="nofollow"` bukan untuk tautan di situs sendiri. Bila halaman tujuan tidak boleh diikuti, jangan menaut; bila tidak boleh terindeks, izinkan crawl + pakai `noindex`.

7.9. Tautan template massal sebagai pengganti tautan editorial — tautan di menu, sidebar, related posts, dan footer tidak menggantikan tautan kontekstual di badan artikel.

7.10. Exact-match berulang — satu jangkar kata kunci yang sama diulang berkali-kali untuk satu target dalam satu artikel.

7.11. Menautkan kata yang maknanya tidak cocok (Pasal 4.4) — kata yang sama dengan makna berbeda bukan alasan menaut.

7.12. Fokus keyword halaman sendiri sebagai anchor teks tautan keluar — sama persis atau memuat frasa fokus secara utuh — ke sumber/media/kompetitor/Referensi/ekosistem Garuda lain (Pasal 3.16, pemilik 27 Desember 2026, berlaku seluruh situs).

## Pasal 8 — Cara memeriksa (daftar periksa QC)

8.1. **Hitungan per seksi.** Untuk tiap H2: hitung tautan kontekstual + baris "Baca juga:". Seksi dengan 0 tautan dicatat alasannya (atau diperbaiki bila ada target relevan yang terlewat).

8.2. **Uji pembaca per tautan.** Baca kalimat yang memuat tautan dan tanyakan: apakah pembaca di titik ini memang membutuhkan halaman tujuan? Tautan yang gagal uji ini dicabut — berapa pun jumlahnya.

8.3. **Verifikasi target live.** Setiap tautan internal diperiksa: targetnya publish, judulnya cocok dengan jangkar verbatim, dan tidak me-redirect. Target yang 404 atau berubah judul dicatat sebagai temuan.

8.4. **Periksa judul seksi.** Tidak ada tautan di dalam H2/H3 — termasuk tautan eksternal dan jangkar kosong. Judul yang hanya berisi tautan tanpa teks (H3 kosong) adalah temuan tersendiri.

8.5. **Periksa jangkar.** Ejaan jangkar benar; jangkar "Baca juga:" sama kata demi kata dengan judul target saat ini; jangkar untuk satu target bervariasi.

8.6. **Periksa landing page.** Setiap tautan layanan diperiksa terhadap tabel Pasal 4.2: topik artikelnya cocok dengan halaman layanannya? Tautan layanan yang salah sasaran (CTA topikal ke layanan yang tidak sesuai topik) adalah temuan.

8.7. **Periksa penghitung awalan.** Baris "Baca juga:" yang lolos Pasal 2.6 boleh tidak ada; tetapi kalimat penunjuk navigasi ("Baca juga:", "Lihat juga:", "Pelajari juga:", "Baca:") TIDAK dihitung sebagai prosa — bila penghitung memasukkannya, adjudikasi dengan metode QC yang mengikat.

8.8. **Periksa halaman yatim.** Setelah artikel terbit, periksa apakah artikel itu punya minimal satu tautan masuk dari artikel lain yang relevan. Artikel tanpa tautan masuk dicatat untuk disambungkan.

8.9. **Periksa target "Baca juga:" paling relevan dengan isi seksi (Pasal 4.7).** Untuk tiap baris "Baca juga:", baca isi seksi di atasnya dan tanyakan: apakah halaman tujuan adalah yang PALING dibutuhkan pembaca sesudah seksi itu — atau hanya masih ada kaitannya? Bila ada panduan topik seksi itu yang lebih relevan, targetnya diganti ke panduan itu.

8.10. **Periksa target istilah definisi (Pasal 4.8).** Untuk tiap tautan yang jangkarnya menyebut istilah yang punya halaman definisi, periksa: apakah targetnya halaman definisi itu? Jangkar istilah definisi yang menunjuk ke sub-klaster, merek, atau panduan terkait adalah temuan — targetnya diganti ke halaman definisi, atau tautan dicabut bila halaman definisinya belum ada. Kecuali: bila kalimat membahas istilah sebagai layanan yang dibeli (harga/vendor/penawaran), targetnya halaman layanan — lihat pengecualian Pasal 4.8.

8.11. **Periksa target tautan kontekstual dengan uji klik "bagaimana" (Pasal 4.9).** Untuk tiap tautan kontekstual yang jangkarnya berupa contoh atau hasil, tanyakan: saat pembaca mengklik ini, apakah mereka ingin tahu bagaimana contoh itu terjadi — atau soal contoh itu sendiri? Bila jawabannya "bagaimana" tetapi targetnya halaman contoh itu sendiri, targetnya diganti ke halaman panduan/metode.

8.12. **Periksa target istilah peran SEO (Pasal 5.1a).** Untuk tiap tautan yang jangkarnya menyebut peran SEO ("pakar SEO", "ahli SEO", "praktisi SEO", konsultan/spesialis SEO), periksa: apakah targetnya halaman Jasa SEO (/jasa-seo/)? Peran yang menunjuk ke artikel definisi/panduan adalah temuan — targetnya diganti ke /jasa-seo/. Kata "SEO" polos bukan istilah peran — targetnya halaman definisi SEO (/blog/apa-itu-seo/), bukan /jasa-seo/ (putusan pemilik 8 Des 2026; koreksi target 9 Des 2026 — halaman definisi SEO sudah ada live).

8.13. **Periksa anchor keluar (Pasal 3.16).** Pemeriksa terpisah memvonis eksplisit "anchor keluar bebas fokus keyword halaman sendiri" sebelum publish/lapor selesai: pindai semua anchor tautan keluar (termasuk Referensi) dan bandingkan dengan fokus keyword halaman ini; yang sama dengan atau memuat utuh frasa fokus = gagal, perbaiki anchornya menjadi frasa deskriptif sumber/peristiwa/tanggal tanpa mencabut atribusi sumber. Anchor internal memakai fokus halaman tujuan tetap lulus.

## Pasal 9 — Contoh baik dan contoh buruk

### Contoh baik — dari "Link Building: Panduan Komprehensif Untuk SEO Terbaru"

- **Kepadatan tautan yang hidup:** 65 tautan blog (51 unik) + 8 tautan landing di satu panduan — tiap seksi besar punya tautan kontekstual, dan Referensi menambah 23 tautan blog. Artikel ini membuktikan panduan panjang bisa menaut banyak tanpa terasa dipaksakan, karena tiap tautan duduk di kalimat yang memang membahas topiknya.
- **Jangkar bervariasi:** 4 jangkar berbeda untuk /backlink/ (Pasal 5.6); jangkar kontekstual memakai frasa topikal ("strategi backlink piramid", "anchor teks", "tautan berbayar").
- **Pola pemilik lengkap:** kredensial (Pasal 5.1), tanda tangan (5.2), inline saat layanan menjadi topik (5.3), jawaban FAQ (5.4) — semuanya ada dalam satu artikel.
- **Tautan tersimpan = tampil:** 0 tautan render-time — semua tautan ada di konten tersimpan, jadi artikel ini tidak kehilangan satu tautan pun saat tautan otomatis dimatikan.
- **Tautan layanan tepat sasaran:** 4 dari 5 tautan landing menuju /backlink/ dan /backlink/media-nasional/ — sesuai topik panduan (link building).

### Contoh buruk — dari "10 Cara Mendapatkan Backlink dari Google Gratis"

- **Terlalu sedikit tautan:** isi artikel hanya punya 4 tautan internal (3 blog + 1 root) untuk 10 langkah — 7 dari 10 langkah tidak menaut ke mana-mana. Pembanding: panduan di atas menaut 65× di 11 seksi.
- **Nol baris "Baca juga:".** Tidak satu pun seksi ditutup baris "Baca juga:" — pembaca yang selesai membaca satu langkah tidak diberi jalan ke artikel berikutnya.
- **CTA salah sasaran:** kalimat penutup "Mau pola tautan yang bersih dan tahan lama? Garuda bisa membantu menyusunnya lewat layanan SEO" menaut ke /jasa-seo/ — di artikel backlink. Diperbaiki 7 Desember 2026 menjadi "layanan backlink Garuda" ke /backlink/.
- **Tautan otomatis yang hilang:** saat diperiksa 3 Desember, halaman ini menampilkan 9 tautan otomatis tambahan di render; sesudah tautan otomatis dimatikan 4 Desember, kesembilannya hilang — karena tidak ada di konten tersimpan. Pelajaran: jangan pernah mengandalkan tautan otomatis sebagai tautan artikel (Pasal 1.5).

## Pasal 10 — Ide baru yang lahir dari pola itu

Ide-ide di bawah ini lahir dari pola pemilik di Pasal 5, diterapkan ke kekosongan yang ditemukan saat studi. Status tiap ide ditulis apa adanya — ide yang butuh kalimat baru dikatakan butuh kalimat baru, bukan disulap menjadi "tinggal pasang tautan".

**IDE 1 — SELESAI (pilot, 7 Desember 2026): artikel teknik pyramid menaut ke landing pyramid dan 30 halaman lain.** Artikel "Backlink Pyramid: Strategi Link Building Legendaris" (post 26218) memuat kata "piramid" 39× tetapi TIDAK PERNAH menaut ke /backlink/pyramid/ sebelum pilot. Sesudah pilot: 25 penambahan (16 "Baca juga:" + 9 kontekstual) dalam 17 seksi, 1 tautan landing ("penyedia jasa backlink piramid" → /backlink/pyramid/), 2 kalimat baru (otoritas domain + tautan beracun), 2 penambahan dari pemeriksaan ulang (Landing Page + outreach-email), 1 tautan label ("Relevansi topik" → Relevansi Tautan). Hasil akhir: 59 tautan internal unik, 76 jangkar total, 19 baris "Baca juga:" — dan 1 koreksi pemilik di tengah jalan (jangkar "dasar piramida" dicabut karena menyesatkan; 1 usulan tidak dipasang — "operator site" — atas koreksi pemilik "A B saja"). Rincian lengkap + cara kerja pilot ada di "Hasil pilot" di bawah. Gate live diminta ke QC sesudah semua perubahan (termasuk perubahan sesudah gate diminta, yang dilaporkan terpisah ke QC).

**IDE 2 — TURUN STATUS: panduan menaut ke landing pyramid.** Panduan link building hanya menyebut "piramid" 1× sambil lalu ("Terkadang Anda juga mungkin mendengar tentang strategi backlink piramid...") — dan kalimat itu sudah menaut ke artikel tekniknya. Menambah tautan landing di kalimat yang sama adalah memaksakan. Ide ini DIALIHKAN ke Ide 1 (artikel tekniknya adalah tuan rumah yang benar).

**IDE 3 — BUTUH KALIMAT: artikel "Haruskah Membeli Backlink" menaut ke Backlink Premium.** Kata "premium" muncul 2× di artikel itu — tetapi keduanya tentang biaya membangun PBN ("beli template premium", "proses indeks premium"), bukan tentang layanan Backlink Premium (Pasal 4.4). Ide ini hanya bisa jalan bila ditambah SATU kalimat jujur tentang layanan premium di bagian yang membahas membeli backlink — baru kalimat itu ditautkan ke /backlink/premium/ (terverifikasi live 200). Bukan sekadar sisipan tautan.

**IDE 4 — BUTUH KALIMAT: artikel harga jasa SEO menaut ke Backlink Bergaransi.** Artikel "Estimasi Harga Jasa SEO" tidak memuat kata "bergaransi" satu kali pun — tidak ada jangkar yang bisa ditautkan. Ide ini hanya bisa jalan bila ditambah satu kalimat tentang garansi di bagian harga — baru ditautkan ke /backlink/seo-bergaransi/ (terverifikasi live 200; catatan: halaman ini tinggal di bawah /backlink/, bukan /jasa-seo/).

**IDE 5 — SIAP: seksi AI di panduan menaut ke artikel AI.** Seksi "Link Building di Era AI" di panduan punya 0 tautan internal, padahal ia mengutip angka (AI Overviews 2,5 miliar pengguna/bulan, AI Mode 1 miliar, I/O 19 Mei 2026) tanpa sumber internal. Ikuti pola sitasi data: tautkan angka-angka itu ke "Statistik AI 2026" dan kalimat tentang cara AI memilih tautan ke "Google Ungkap Cara AI Overviews dan AI Mode Memilih Tautan" (keduanya live, 6 Desember 2026).

**IDE 6 — POLA YANG DIREPLIKASI: penutup FAQ sebagai pintu layanan.** Pola 5.4 (jawaban FAQ ditutup tawaran layanan) bisa direplikasi di artikel lain yang FAQ-nya bertanya "bagaimana memulai" — SATU tautan layanan di jawaban itu, hanya bila layanan tersebut memang jawaban atas pertanyaan FAQ-nya. Bukan pola untuk semua FAQ — hanya FAQ "bagaimana memulai".

**IDE 7 — KESENJANGAN KONTEN, BUKAN IDE TAUTAN: Guest Post.** Halaman /guest-post/ (terverifikasi live 200) tidak punya satu pun tautan masuk dari isi blog — tetapi penyebabnya adalah tidak adanya artikel "Apa Itu Guest Post" sama sekali. Solusinya adalah ARTIKEL BARU (definisi guest post), bukan sisipan tautan. Dicatat di sini supaya tidak ada yang "memperbaiki" kekosongan ini dengan tautan paksa.

**IDE 8 — PERAWATAN: jangkar usang di panduan.** Dua jangkar di panduan sudah tidak sesuai targetnya saat ini ("Defenisi" di jangkar Apa Itu Backlink; "terindkes" salah eja). Perbaiki keduanya saat refresh panduan berikutnya — dan jadikan pemeriksaan jangkar (Pasal 8.5) bagian dari setiap refresh.

## Pasal 11 — Pertentangan yang dicatat (jangan diam-diam memilih salah satu)

11.1. **Aturan relevansi vs tautan /jasa-seo/ di panduan backlink.** Aturan relevansi (Pasal 4.1, putusan 4 Desember 2026) melarang artikel backlink menaut ke halaman SEO. Namun panduan link building milik pemilik sendiri menaut "Garuda SEO" → /jasa-seo/ 2× dan "Konsultan SEO" → /jasa-seo/konsultan/. **Keputusan yang dicatat di standar ini:** tautan-tautan itu adalah tautan IDENTITAS (Pasal 4.5a — siapa penulisnya), bukan CTA topikal — sehingga tidak melanggar Pasal 4.1. Pembeda yang mengikat adalah uji di Pasal 4.5: bila kalimatnya merekomendasikan layanan untuk kebutuhan pembaca, Pasal 4.1 berlaku penuh. Bila pemilik di kemudian hari memutuskan pembeda ini salah, Pasal 4.5 yang diubah — bukan diam-diam mengabaikan salah satunya.

11.2. **§9.3 vs panduan yang dipelajari (0 "Baca juga:").** §9.3 mewajibkan baris "Baca juga:" per seksi; panduan model ini punya 0. **Keputusan yang dicatat:** panduan itu terbit sebelum §9.3 (15 November vs 5 Desember 2026) dan berlaku grandfathering (Pasal 2.7). Panduan ini TETAP menjadi model untuk pola landing page (Pasal 5) dan kepadatan tautan — tetapi BUKAN model untuk §9.3. Saat panduan di-refresh, §9.3 berlaku penuh.

11.3. **§9.3 vs pengecualian 7 Desember 2026.** Pengecualian (Pasal 2.6) mengizinkan draf dipasang tanpa "Baca juga:" bila checker gagal — yang secara harfiah bertentangan dengan kewajiban §9.3. **Keputusan yang dicatat:** pengecualian adalah jalan keluar per artikel (checker sebagai pengaman, bukan tujuan), bukan perubahan norma. Bila suatu hari checker diperbaiki sehingga baris "Baca juga:" tidak lagi dihitung sebagai prosa, pengecualian ini dicabut.

11.4. **Larangan tautan di H2/H3 vs 5 judul H3 di panduan.** Panduan yang dipelajari punya 5 judul H3 yang dibungkus tautan eksternal (ke LinkResearchTools) — termasuk 1 H3 kosong yang hanya berisi tautan tanpa teks. **Keputusan yang dicatat:** larangan (Pasal 7.1) tetap berlaku; panduan ini melanggarnya sebagai warisan lama. Perbaikan: saat refresh, pindahkan tautan sumber ke kalimat badan ("Aturan ini diadaptasi dari...") dan bersihkan judulnya; H3 kosong dihapus atau diisi judulnya.

11.5. **Jangkar merek yang sama, target berbeda.** Jangkar "Garuda SEO" menunjuk /jasa-seo/ di panduan tetapi beranda di artikel "Relevansi Tautan" (Pasal 4.6). Ini BUKAN pertentangan bila konteks kalimatnya yang menentukan — tetapi dicatat di sini supaya pemeriksa tidak "membetulkan" salah satunya tanpa membaca kalimatnya.

---

## Hasil pilot — artikel teknik pyramid (7 Desember 2026)

Pilot ini adalah cara standar ini diuji dan dibuktikan — bukan sekadar contoh. Semua angka di bawah terverifikasi dari REST segar + front anonim, bukan dari laporan pekerja.

**Yang dikerjakan.** Artikel "Backlink Pyramid: Strategi Link Building Legendaris Update Terbaru" (post 26218, https://www.garuda.website/blog/teknik-backlink-pyramid/) — sebelum pilot: 0 tautan ke /backlink/pyramid/ (kata "piramid" 39×), 0 baris "Baca juga:". Urutan kerja pilot:
1. **Verifikasi baseline** dari REST segar (modified, md5 rendered, hitungan tautan) — sebelum satu pun perubahan.
2. **Rencana tertulis** — 25 penambahan dalam 17 seksi, 9 seksi dilewati dengan alasan tertulis, 1 seksi sudah lengkap. Rencana dibaca dari berkas, bukan dari ingatan.
3. **Satu PUT, lalu verifikasi independen** — REST 2× byte-identik + front anonim; hitungan diulang dari sumber segar.
4. **Pemeriksaan ulang** — cari frasa yang masih bisa ditautkan (dofollow, toxic, otoritas domain, trust, off-page — semua 0× sebelum ditambah); pemilik memerintahkan 2 kalimat baru; pemeriksaan ulang kedua menghasilkan 3 usulan (A, B, C) — pemilik mengoreksi "A B saja", C tidak dipasang.
5. **Label daftar** — "Relevansi topik" ditautkan atas perintah pemilik sesudah pemilik menunjukkannya di tangkapan layar.
6. **Gate live diminta ke QC sesudah live** (LANGSUNG POSTING); perubahan sesudah gate diminta dilaporkan terpisah ke QC; kata sandi satu-kali dicabut sesudah PUT (DELETE lewat uuid, diverifikasi 401).

**Hasil akhir (terverifikasi 7 Des ~05:42).** Modified 2026-12-07T05:41:34; rendered 49.533 karakter; 59 tautan internal unik; 76 jangkar total; 19 baris "Baca juga:"; tautan landing 1× ("penyedia jasa backlink piramid" → /backlink/pyramid/); "Baca juga:" dan kontekstual di tiap seksi menuju halaman BERBEDA (Pasal 2.3); judul/tanggal/author/kategori/excerpt tidak berubah selama pilot.

**Yang dipelajari pilot (sudah menjadi pasal).** Jangkar menyesatkan dicabut (Pasal 3.9); label daftar boleh ditautkan (Pasal 3.7); periksa tautan yang sudah ada sebelum menambah (Pasal 3.8); tambah kalimat bila tidak ada jangkar (Pasal 2.9); jangan memaksakan usulan ketiga bila pemilik bilang dua saja (Pasal 2.4).

---

## Lampiran A — Penyesuaian per situs

Aturan inti di atas berlaku di situs mana pun. Yang di bawah ini adalah penyesuaian yang BERBEDA per situs — tim tiap situs memakai lampiran ini, tanpa mengubah pasal inti.

**A.1. Garuda Website (blog berbahasa Indonesia).**
- Pasal 4.3 berlaku penuh: tautan layanan TIDAK PERNAH ke /services/.
- Tabel Pasal 4.2 adalah tabel Garuda — tiap situs membuat tabelnya sendiri dari struktur layanannya.
- Semua tautan internal manual (Pasal 6).
- Bahasa: tautan editorial harus se-bahasa dengan pembaca (Indonesia → Indonesia). Pengecualian hanya sitasi data/angka.

**A.2. Situs Trio (Pusat Bordir, Digital Bordir, Digital Sablon).**
- Pasal 4.3 TIDAK berlaku: di situs Trio, /services/ adalah katalog layanan mereka sendiri — tautan layanan BOLEH (dan harus) ke /services/ atau halaman layanannya.
- Struktur landing mengikuti katalog tiap situs; tabel Pasal 4.2 diganti tabel katalog masing-masing.
- Semua tautan internal manual (Pasal 6).

**A.3. Situs PBN / Blogspot.**
- Aturan Ringkasan di atas (Pasal 2) mengikuti standar situs itu (di PBN, Ringkasan di atas — bukan di akhir).
- Tautan keluar ke situs uang (money site) mengikuti standar PBN masing-masing; Pasal 4.1 (relevansi) tetap berlaku.
- Semua tautan internal manual (Pasal 6).

**A.4. Situs tanpa tautan otomatis.**
- Semua tautan internal manual; daftar periksa Pasal 8.1–8.8 tetap berlaku penuh.

**A.5. Situs berbahasa lain.**
- Pasal 1.1 (uji pembaca) berlaku dengan satu tambahan keras: tautan editorial harus se-bahasa dengan pembaca halaman sumber. Tautan ke halaman berbahasa lain hanya diizinkan sebagai sitasi data/angka (angkanya tertulis di teks pensitasi, bukan hanya di balik tautan).

---

## Lampiran B — Data studi (7 Desember 2026, REST segar + front anonim)

**Artikel yang dipelajari:** "Link Building: Panduan Komprehensif Untuk SEO Terbaru" (post 28901, terbit 15 November 2026, diubah 6 Desember 2026 05:51 — perubahan terakhir adalah 3 sisipan tautan kontekstual Tier 1, bukan edit pemilik).
- Isi 131.040 karakter; H2 11, H3 15, paragraf 445, butir daftar 92.
- Tautan: 65 tautan blog (51 unik) + 8 tautan root (4 unik) + 40 eksternal (36 unik); jangkar dalam halaman 10.
- "Baca juga:" 0; "Lihat juga:" 0; "Pelajari juga:" 0; penunjuk "Baca:" 7 (semua tertaut).
- Tautan render-time: 0 — tersimpan = tampil.
- Per seksi (blog/root/eksternal): Ringkasan 0/0/0; "Panduan link building" 0/0/0; "Apa Itu Link Building?" 5/0/0; "Update 2026" 1/0/0; "Cara Kerja Link Building Untuk SEO" 8/4/0; "Menjadi Insinyur Backlink" 6/2/2; "Panduan Link Building Komprehensif" 23/1/35; "Link Building di Era AI" 0/0/0; "Kesimpulan" 1/0/0; Referensi 23/0/8; FAQs 0/1/0.
- Tautan landing: /backlink/ 4× (4 jangkar berbeda), /backlink/media-nasional/ 1×, /jasa-seo/ 2×, /jasa-seo/konsultan/ 1×; /services/ 0×; nofollow internal 0×.
- Cacat yang ditemukan: 5 judul H3 dibungkus tautan eksternal (1 H3 kosong tanpa teks); 25 tautan ke satu sumber luar (LinkResearchTools) dalam satu seksi; 2 jangkar usang/salah eja ("Defenisi", "terindkes"); 1 tautan ke diri sendiri; 3 seksi H2 tanpa tautan internal (Ringkasan, "Panduan link building", "Link Building di Era AI").

**Pembanding bermasalah:** "10 Cara Mendapatkan Backlink dari Google Gratis" — isi 4 tautan internal (3 blog + 1 root), "Baca juga:" 0, CTA salah sasaran ke /jasa-seo/ (diperbaiki 7 Desember 2026).

**Artikel pemilik lain yang diperiksa:** "Relevansi Tautan" (33110) — "Baca juga:" 0, 1 tautan merek → beranda. "Panduan Belajar SEO Untuk Pemula" (28058) — "Baca juga:" 15, tautan merek → beranda, tautan "Jasa SEO di Jakarta" → /jasa-seo/.

**Halaman landing terverifikasi live 200 (7 Desember 2026):** /backlink/, /backlink/pyramid/, /backlink/premium/, /backlink/media-nasional/, /backlink/seo-bergaransi/, /guest-post/, /jasa-seo/, /jasa-seo/konsultan/.

**Pilot artikel teknik pyramid (7 Desember 2026):** post 26218, modified akhir 2026-12-07T05:41:34, rendered md5 8643307faa4fe6687c62f6212bc593b2 (49.533 kar). Sebelum pilot: 0 tautan ke /backlink/pyramid/, 0 "Baca juga:". Sesudah pilot: 59 tautan internal unik, 76 jangkar total, 19 "Baca juga:", tautan landing 1×. Bank data pendukung: `~/workspace/tmp-verif/bank-data-tautan-natural.md` — 220 tautan verbatim dari 7 artikel model (Panduan Link Building 76, Panduan Belajar SEO 67, 28 Ide Usaha Rumahan 38, 10 Cara Mendapatkan Backlink dari Google Gratis 20, Statistik SEO 2026 8, 10 Contoh Iklan di TV 6, Relevansi Tautan 5).
