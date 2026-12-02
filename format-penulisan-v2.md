# Format Penulisan v2 — Blog Garuda

**Status:** DRAF — menunggu persetujuan pemilik sebelum diterapkan dan sebelum di-push ke GitHub.
**Disusun:** 28 November 2026 (Divisi R&D).
**Pemilik format:** Ayy.
**Berlaku untuk:** Blog Garuda (garuda.website/blog) — rezim SEO/link building DAN rezim data/statistik.
**Dokumen terkait:**
- `standar-penulisan-terbaik.md` (21 Nov 2026, 752 baris — dokumen kanonik di `Dediariko/standar`) — v2 TIDAK mencabut dokumen ini; v2 menyusun ulang formatnya menjadi langsung bisa diterapkan drafter, menambahkan lapisan teknik dari penulis Inggris yang cocok, dan menambahkan inventaris gaya Garuda (§2). Pemilik memutuskan apakah v2 menggantikan dokumen kanonik atau berdiri di sampingnya (lihat §11).
- `standar-konten-data-driven.md` v1.1 (28 Nov 2026) — standar data, keyword, verifikasi, dan gate; v2 tidak mengubah satu pun aturannya, hanya cara kalimatnya ditulis.
- `gaya-penulisan-garuda.md` + `standar-artikel-seo-link-building.md` (garuda-blog) — sumber inventaris gaya §2.
- `link-building-blueprint.pdf` (106 halaman, 23 Nov 2026) — suara acuan rezim SEO.

---

## §0 — Tiga hal yang tidak bisa ditawar

1. **Fokus BUKAN lolos checker** (pemilik 28 Nov 2026 ~17:10). Checker adalah alat ukur dan pengaman untuk menangkap salinan verbatim — bukan tujuan, bukan target yang dikejar. Cara kerja tim tidak boleh berputar di sekitar "bagaimana supaya lolos checker". Perbaikan atas temuan sapuan harus penulisan ulang yang sungguh-sungguh (sudut, struktur, atau informasi baru) — bukan mengacak kata supaya angka difflib/LCR turun di bawah ambang (pemilik ~17:09). Kalimat yang tidak bisa ditulis ulang dengan jujur harus dibuang atau diganti sudutnya.
2. **Nilai lebih wajib** (prinsip 8 standar v1.1). Sebelum draf ditulis, brief WAJIB menjawab satu kalimat: apa yang artikel ini tambahkan yang tidak dimiliki artikel lain di internet? Bila jawabannya tidak ada, artikel tidak ditulis.
3. **Gaya Garuda dipertahankan** (pemilik ~17:12). Format baru TIDAK BOLEH menggantikan gaya Garuda dengan gaya penulis Inggris. Dari penulis Inggris hanya diambil teknik/strukturnya yang cocok dengan Garuda; suara dan rasa Garuda tetap (§2 adalah bagian yang dipertahankan).

---

## §1 — Dua rezim suara: jangan dicampur

Blog Garuda punya DUA suara yang berbeda — masing-masing mengikat untuk jenis artikelnya. Mencampur keduanya adalah kesalahan format.

| Rezim | Untuk artikel | Suara | Ciri yang membedakan |
|---|---|---|---|
| **A. SEO / link building** | Panduan SEO, link building, PBN, backlink, definisi SEO | Persona praktisi blak-blakan, "saya" | Definisi fungsional + "Singkat saja!", tawa khas, gerbang pertimbangan, drama/pertarungan, penutup keputusan |
| **B. Data / statistik** | Artikel statistik, klaster berita | Netral, bersumber per angka, layak dikutip | Jawaban dulu, angka selalu bersumber + bertahun, jujur soal batas, "Apa yang Data Ini Tidak Katakan" |

Aturan pemisah: artikel data TIDAK memakai "saya" si praktisi, tawa khas, atau framing pertarungan. Artikel SEO TIDAK memakai suara netral-institusional yang datar. Bila satu artikel terasa seperti keduanya sekaligus, salah satu rezimnya yang salah tempat — pilih satu sebelum menulis.

---

## §2 — Inventaris Gaya Khas Garuda Blog (BAGIAN YANG DIPERTAHANKAN)

Didata dari artikel blog Garuda sendiri (dokumen gaya, standar artikel SEO + link building, Blueprint 106 halaman, draf cerita linkable, draf statistik QRIS + U9). Setiap penanda di bawah ini adalah identitas — format baru TIDAK BOLEH menghapus atau menggantinya dengan gaya penulis Inggris.

| # | Penanda | Penjelasan | Contoh kalimat nyata + sumber | Status |
|---|---|---|---|---|
| 1 | Pembuka definisi fungsional + "Singkat saja!" | Artikel SEO dibuka langsung dengan definisi (apa + gunanya, maks 2 kalimat), disusul klaim pengalaman "saya", lalu satu paragraf yang memadatkan seluruh metode. Tanpa basa-basi ("Di era digital…") dan tanpa definisi ensiklopedis murni. | "PBN adalah singkatan dari Private Blog Network. Gunanya, sebagai salah satu strategi link building yang praktis, mudah dan dapat diatur untuk kebutuhan streategi SEO Anda." — "Apa Itu PBN". "Singkat saja! Beli domain otoritas dengan profil backlink yang bagus dari situs lelang atau dengan cara apa pun." — sumber sama. | **Tidak boleh diubah** |
| 2 | Suara "saya" si praktisi | Penulis tampil sebagai orang pertama yang sudah melakukannya; klaim otoritas sekali di awal, lalu dibuktikan detail teknis. Kejujuran soal batas pengalaman justru memperkuat kredibilitas. | "Setelah bergelut hampir sepuluh tahun dalam dunia SEO, saya berpendapat:" — "Apa Itu PBN". "Saya pernah membeli 500 backlink seharga US$10 — kedengarannya murah, nyatanya itu kesalahan termahal saya. Panduan ini lahir dari kesalahan itu, bukan dari teori dan bukan dari rangkuman blog orang lain." — Blueprint, Ringkasan Eksekutif. | **Tidak boleh diubah** |
| 3 | Sapaan "Anda" + pertanyaan retoris + perintah langsung | Pembaca diajak bicara seperti teman ngobrol: ditanya, diperintah, diajak tertawa. "Anda" sapaan baku; "kamu" hanya di momen paling akrab; "beib" hanya di artikel "Relevansi Tautan". Pertanyaan retoris dijawab segera di kalimat berikutnya. | "Anda harus – harus – memeriksa backlink suatu domain, sebelum Anda membelinya." — "Apa Itu PBN". "Bagaimana, apakah sudah tercerahkan beib?" — "Relevansi Tautan". | **Tidak boleh diubah** (sapaan "Anda"; varian "kamu"/"beib" boleh disesuaikan per momen) |
| 4 | Tawa khas Indonesia | Humor internet Indonesia ringan sebagai sidik jari gaya — mencairkan topik berat, mengejek diri sendiri dan Google, bukan merendahkan pembaca. Beberapa kali per artikel, tersebar tidak beraturan, tidak menggantikan fakta. | "Hohoo, Google jelas tidak suka itu…" — "Apa Itu PBN". "Oom Google, tahu Anda sedang membaca ini.. Hohoho…" — "Apa Itu PBN". | **Tidak boleh diubah** (keberadaannya; dosis boleh disesuaikan) |
| 5 | Blak-blakan soal risiko, tapi tidak menggurui | Topik grey-hat risikonya dikatakan di depan dengan kalimat pendek menohok, lalu tutorial tetap diberikan lengkap. Sikap: "ini berisiko, kamu sudah dewasa, ini caranya, ini konsekuensinya." Tanpa klaim "100% aman". **Posisi ganda ini DISEngaja dan diputuskan pemilik 28 Nov 2026 ~17:19: PBN/beli backlink dilarang bila orang tidak memahami caranya — KITA melakukannya karena kita memahami caranya. Bukan kontradiksi yang perlu diperbaiki.** | "Bagus… Jika tidak ketahuan! Namun yang jelas, ini melanggar pedoman Google. Jadi berhati-hatilah.." — "Apa Itu PBN". "Tautan berbayar tetap melanggar kebijakan spam Google, sebagus apa pun polanya." — Blueprint (Bab 6). (Label "Catatan jujur:" dipensiunkan 2 Des 2026 — lihat format v2.1 §9.) | **Tidak boleh diubah** |
| 6 | Anti-kemapanan: membela bisnis kecil | Pembaca (bisnis kecil) diposisikan melawan raksasa; Google digambarkan punya kepentingan uang (iklan), bukan wasit netral. Ditulis sebagai PENDAPAT penulis (label "saya berpendapat", pertanyaan retoris), bukan sebagai fakta bersumber — fakta soal Google tetap harus bersumber resmi. | "Benar, banyak blog yang menentang PBN dan menyebar propaganda Google yang menakutkan. Sangat gampang bagi brand populer dan besar untuk tidak menggunakan PBN. Tapi jelas tidak untuk bisnis kecil untuk mendapat tautan dari situs otoritas secara alami." — "Apa Itu PBN". | **Tidak boleh diubah** (sebagai pendirian berlabel opini; fakta Google tetap bersumber) |
| 7 | "Gerbang pertimbangan" sebelum tutorial berisiko/mahal | Satu H2 khusus yang menahan pembaca — jeda + ajakan berpikir ulang — sebelum bagian cara-membuat. Wajib untuk tutorial berisiko/mahal; untuk tutorial aman boleh diganti satu paragraf "sebelum mulai" yang singkat. | "Masih ingin bermain PBN? Tarik nafas panjang, lalu pikirkan ini" — "Apa Itu PBN" (H2). "Pikir-pikir lagilah.." — "Apa Itu PBN". | **Tidak boleh diubah** (untuk topik berisiko/mahal) |
| 8 | Angka konkret + contoh bernama di setiap klaim penting | Harga, rasio, persentase, jumlah, tahun, nama tool, nama kasus nyata — pembaca bisa menghitung sendiri. Minimal 3 angka konkret per artikel. Angka tanpa sumber dilarang; angka harus bertanggal (tahun/sumber di badan, bukan hanya di Referensi). Hitung-hitungan biaya ditulis sebagai baris aritmetika, bukan narasi. | "Biaya satu website = $100 (untuk domain) + $50 (untuk 5 artikel) = $150 (dikeluarkan satu satu kali diawal)" — "Apa Itu PBN". "Survei harga tautan berbayar terhadap 450 situs di sembilan niche menemukan harga rata-rata US$361,44 untuk satu niche edit dan US$77,80 untuk satu guest post berbayar." — draf "Apa itu Backlink". | **Tidak boleh diubah** |
| 9 | Ritme: kalimat pendek menohok + pengulangan dramatis + elipsis | Kalimat sangat pendek ("Singkat saja!", "Yang jelas, tidak ada yang mudah!") diseling kalimat panjang berliku, lalu jeda elipsis ("…", ".."). Pengulangan untuk penekanan. Aturan paragraf Garuda tetap berlaku (maks 2 kalimat/paragraf; burst 1 kalimat diizinkan). | "Yang jelas, tidak ada yang mudah!" — "Apa Itu PBN". "Seluruh nilai …. bukan 80% … bukan 90% … tetapi keseluruhan 100%" — "Apa Itu PBN". | **Tidak boleh diubah** |
| 10 | Tesis "layak dikutip" + uji "di hadapan orang Google" | Framing khas Garuda atas link building: tautan adalah bukti konten layak dirujuk, bukan jalan pintas; patokan mutu tautan adalah apakah ia berani dibuat tepat di hadapan orang Google sendiri. | "Dengarkan baik-baik: link building bukan lomba mengumpulkan tautan. Link building adalah membuat konten yang layak dikutip, lalu meminta tautan dengan cara yang wajar — sampai tautan itu tidak bisa dibedakan dari tautan editorial yang didapat secara alami, bahkan bila Anda membuatnya tepat di hadapan orang Google sendiri." — Blueprint, Ringkasan Eksekutif. "Apakah tautan ini berani dibuat tepat di hadapan orang Google? Bila jawabannya ragu, jangan dibuat." — Blueprint, Satu Halaman. | **Tidak boleh diubah** |
| 11 | Meluruskan kesalahpahaman umum | Satu kesalahpahaman yang benar-benar diyakini pembaca per artikel, dinamai eksplisit ("Konsep X Kuno!"), lalu diganti kerangka berjenjang + contoh bernama. Termasuk perangkat "korelasi bukan sebab-akibat" dan koreksi bobot klaim lama dengan jujur. | "Tapi, sebagian besar panduan link building di luar sana, terlalu menyederhanakan konsep relevansi link itu sendiri." — "Relevansi Tautan". "Konsep Relevan Link Kuno!" — "Relevansi Tautan". "Korelasi bukan sebab-akibat, dan membeli tautan tidak otomatis membuat AI mengutip situs Anda." — draf "Apa itu Backlink". | **Tidak boleh diubah** |
| 12 | Drama/pertarungan + bukti dari situs sendiri + contoh buruk vs natural | SEO dibingkai sebagai pertarungan; pembaca sebagai pejuang. Klaim peringkat dari situs sendiri harus benar dan bisa diperiksa. Contoh promosi buruk ditampilkan utuh berdampingan dengan versi natural. Kasus error diceritakan sebagai pengalaman Garuda Website sendiri, tanpa mengarang insiden. | "Backlink adalah senjata utama dalam pertarungan peringkat mesin pencari." — "Cara Membuat Backlink Berkualitas SEO". "Strategi ini, sudah saya gunakan untuk mengoptimasi situs bisnis saya, Garuda Website. Salah satu yang terbaik dan berada di halaman 1 mesin pencari untuk kata kunci paling kompetitif 'Jasa SEO' dan 'Jasa Backlink'." — sumber sama. | **Tidak boleh diubah** (bingkai drama; bukti situs sendiri wajib benar) |
| 13 | Suara data-driven: jawaban dulu, angka bersumber + bertahun, jujur soal batas | Artikel statistik: Ringkasan menjawab pertanyaan di awal; tiap kalimat berangka disertai nama sumber + tahun edisi sehingga bisa dikutip sendiri; istilah didefinisikan (penetrasi vs kontribusi; volume vs nominal); selisih antar-sumber DIUNGKAP, bukan disembunyikan; ada "Apa yang Data Ini Tidak Katakan" + Metodologi yang jujur soal batas. Judul memakai kontras ("…tetapi…"). | "Paling online di antara pengguna internet Indonesia Gen Z dan Milenial bukan Gen Z, melainkan Milenial — dan paling online berarti penetrasi tertinggi." — draf U9, Ringkasan. "Selisih 1,32 poin itu hanya sedikit di atas margin kesalahan survei sebesar plus-minus 1,1 persen, menurut APJII 2026." — sumber sama. "Ketegangan artikel ini lahir dari selisih itu: volume melonjak 148,54 persen, sedangkan pengguna hanya bertambah 7,41 persen." — draf QRIS, Ringkasan. | **Tidak boleh diubah** |
| 14 | Struktur + penutup khas | Rezim SEO — kerangka 13 bagian: definisi mendalam, pro-kontra berurutan, tutorial berurutan dengan hitung-hitungan, minimal 5 kesalahan umum (apa + kenapa merugikan + apa yang benar), alat bantu siap pakai, penutup berjudul keputusan ("Sebelum Memutuskan") berisi sintesis + disclaimer + penenang ("Jangan panik!"), FAQ 5, Referensi otoritas tinggi, CTA komersial HANYA di akhir. Rezim data — varian: Ringkasan → bagian temuan → tabel → "Apa yang Data Ini Tidak Katakan" → Metodologi → FAQ → Referensi. | "Backlink tetap penting, tetapi perannya berubah. Ia bukan lagi jalan pintas menuju peringkat, melainkan bukti bahwa situs lain menganggap konten Anda layak dirujuk." — draf "Apa itu Backlink", H2 "Sebelum Memutuskan". "Mulailah dari satu tautan yang layak dikutip. Bukan seribu tautan, bukan paket termurah, bukan jaringan yang menjanjikan peringkat semalam." — Blueprint, Penutup. | **Tidak boleh diubah** (urutan + penutup keputusan + CTA hanya di akhir; jumlah H2 boleh disesuaikan) |

**"Rasa" Garuda — uji rasa format baru:** pembaca merasa duduk di sebelah mentor praktisi senior yang sudah 10 tahun berkubang di SEO: ia langsung menjawab ("Singkat saja!"), tertawa sebentar ("Hohoho…"), lalu menohok dengan angka dolar dan rasio yang bisa dihitung sendiri — dan sebelum memberi tutorial berbahaya ia menahan pembaca ("Tarik nafas panjang…"), berkata jujur bahwa ini melanggar pedoman Google, lalu tetap mengajari caranya karena pembaca sudah dewasa. Ia berani berbeda, jujur soal batas, dan menutup dengan langkah konkret yang bisa dikerjakan sore itu juga. Di artikel data, rasa yang sama hadir dalam bentuk lain: jawaban langsung di awal, angka bersumber + bertahun di tiap kalimat, dan kejujuran soal apa yang data tidak katakan.

**Yang membunuh rasa ini** (kebalikan yang harus dihindari): pembuka teori panjang ("Di era digital…"), netral di semua hal, klaim tanpa angka/sumber, humor terjadwal merata, ritme simetris, penutup template ("Sebagai kesimpulan…"), CTA di tengah artikel, dan — yang paling penting — mengganti suara "saya" yang blak-blakan dengan suara penulis Inggris yang formal-netral.

**Perangkat "RANDOM" (§2.13 standar artikel SEO):** gaya, struktur paragraf, dan ritme tidak berpola — perangkat dipakai bergerombol di satu bagian lalu hilang berparagraf-paragraf; dua bagian yang terasa kembar harus diubah salah satunya. Ini bagian dari identitas, bukan kekacauan: **tidak boleh diubah** menjadi penyebaran merata yang rapi.

---

## §3 — Struktur artikel: tujuh perubahan yang diadopsi dari penulis Inggris

Tiap perubahan di bawah ini diambil dari pola penulis Inggris (Think with Google, Ahrefs, Backlinko, SparkToro, Search Engine Land — dibaca penuh 28 Nov 2026) yang DINILAI COCOK untuk Garuda. Tiap perubahan disertai alasan + contoh sebelum/sesudah. Contoh "sebelum" adalah pola lama yang masih terjadi (ilustratif, bukan kutipan artikel tertentu); contoh "sesudah" memakai kalimat nyata dari draf yang sudah lolos atau contoh kerja yang mengikuti aturan v2.

### Perubahan 1 — Ringkasan memuat 3 unsur: jawaban + angka kunci + kenapa penting

**Alasan:** penulis Inggris menaruh angka besar di 2–3 kalimat pertama (TwG: 20% GMV di kalimat kedua; Ahrefs: 96,55% di judul) dan menjawab "kenapa pembaca harus peduli" SEBELUM data disajikan (SEL: kotak "Why we care"). Ringkasan kita sudah menjawab langsung — v2 menuntut ketiganya hadir dalam 2–3 kalimat yang sama: (a) jawaban langsung atas pertanyaan artikel, (b) angka kunci dengan label sumber + tahun di kalimat yang sama, (c) kenapa angka itu penting (ketegangan/perbandingan/kejutan).

**Sebelum (pola lama — jawaban tanpa angka dan tanpa ketegangan):**
> "QRIS berkembang pesat di Indonesia. Artikel ini membahas perkembangan transaksi QRIS dan jumlah penggunanya berdasarkan data terbaru."

**Sesudah (pola v2 — jawaban + angka + ketegangan, kalimat nyata draf QRIS):**
> "Ketegangan artikel ini lahir dari selisih itu: volume melonjak 148,54 persen, sedangkan pengguna hanya bertambah 7,41 persen."
> — draf QRIS, Ringkasan. Satu kalimat sudah memuat jawaban (volume vs pengguna), dua angka kunci, dan ketegangan yang membuat pembaca lanjut membaca.

**Aturan pengikat:** angka pembuka HARUS angka dari Referensi terverifikasi (bukan sekunder tanpa tahun); label sumber + tahun tetap di kalimat yang sama (aturan label v1.1 §5.2); Ringkasan tetap maks 3 kalimat, tiap kalimat maks 25 kata.

### Perubahan 2 — Satu temuan = satu grafik + satu kalimat simpulan

**Alasan:** Backlinko menutup tiap seksi temuan dengan "Key Takeaway" tebal — pembaca yang hanya membaca simpulan tetap mendapat nilai, dan tiap temuan bisa dikutip sendiri. Ini adalah disiplin "nilai lebih" dalam bentuk struktur.

**Aturan v2 (rezim data):** tiap seksi temuan (H2) ditutup dengan SATU kalimat simpulan tebal (1 kalimat, paragraf sendiri). Kalimat simpulan itu DIHITUNG sebagai prosa (masuk hitungan awalan + batas 25 kata) — drafter wajib menghitungnya, bukan menganggapnya label. Bila simpulan itu mengulang angka grafik kata demi kata, ia gagal — simpulan harus menyatakan ARTI temuan (implikasi/perbandingan/kejutan), bukan mengulang angka.

**Sebelum (pola lama — seksi berakhir tanpa simpulan; pembaca harus menyimpulkan sendiri):**
> [Tabel 1: deret volume QRIS 2023–2025] "Volume transaksi QRIS naik dari 2,14 miliar pada 2023 menjadi 15,51 miliar pada 2025."

**Sesudah (pola v2 — grafik + simpulan yang menyatakan arti):**
> [Tabel 1: deret volume QRIS 2023–2025] "**Volume tumbuh 7 kali lipat dalam dua tahun, tetapi pengguna barunya hanya 4,1 juta — QRIS dipakai lebih sering oleh orang yang sama, bukan oleh orang baru.**"

**Batas:** satu simpulan per H2 temuan; bila satu H2 punya dua temuan yang sama kuat, pecah H2-nya (satu temuan = satu H2), jangan menumpuk dua simpulan.

### Perubahan 3 — Teks di sekitar grafik MENAF SIRKAN, bukan mengulang angka

**Alasan:** di Backlinko/SparkToro, grafik adalah bukti utama dan teks menjelaskan ARTINYA — median vs rata-rata, mengapa asumsi umum salah, apa yang tidak terlihat di grafik. Teks yang hanya mengulang angka grafik adalah pengulangan, bukan nilai lebih.

**Aturan v2:** kalimat badan yang menyertai tabel/grafik/motion WAJIB memuat satu dari: (a) relasi antarangka yang tidak terlihat di grafik (rasio, selisih, perbandingan), (b) koreksi asumsi umum, (c) implikasi angka itu. Kalimat yang hanya menyalin angka grafik ke prosa = temuan gaya (bukan temuan gate, tapi draf dikembalikan untuk ditulis ulang).

**Sebelum (pola lama — prosa menyalin grafik):**
> "Tabel 1 menunjukkan volume transaksi QRIS sebesar 2,14 miliar pada 2023, 6,24 miliar pada 2024, dan 15,51 miliar pada 2025."

**Sesudah (pola v2 — prosa menafsirkan grafik):**
> "Volume melonjak 148,54 persen, sedangkan pengguna hanya bertambah 7,41 persen."
> — draf QRIS. Angka yang sama, tetapi kalimatnya menyatakan relasi (volume vs pengguna) yang tidak tertulis di tabel.

### Perubahan 4 — Kejujuran metodologis bergerak maju: "Apa yang Data Ini Tidak Katakan"

**Alasan:** Ahrefs menaruh seksi "dua discrepancies" SEBELUM pembahasan; SparkToro menaruh 5 caveats SEBELUM data — mengakui batas di muka justru membuat klaim terasa lebih kredibel. Praktik ini sudah ada di draf QRIS/U9 ("Apa yang Data Ini Tidak Katakan"); v2 menjadikannya WAJIB dan memajukannya: batas yang paling memengaruhi klaim utama TIDAK BOLEH menunggu Metodologi.

**Aturan v2 (rezim data):**
- Setiap artikel statistik WAJIB punya seksi "Apa yang Data Ini Tidak Katakan" sebelum Metodologi (batas, angka ditolak, sumber nihil, label yang berubah, selisih antar-sumber).
- Batas yang memengaruhi klaim TERKUAT artikel harus disebut di paragraf yang sama dengan klaim itu (bukan hanya di Metodologi). Contoh nyata (draf U9): "Selisih 1,32 poin itu hanya sedikit di atas margin kesalahan survei sebesar plus-minus 1,1 persen, menurut APJII 2026." — kejujuran itu ada di badan, bukan disembunyikan di akhir.
- Yang TIDAK ditiru mentah-mentah: panjangnya. Kita tidak menulis esai caveats 5 poin di tengah artikel berita — kejujuran tetap ringkas (1 paragraf di badan + seksi batas sebelum Metodologi).

### Perubahan 5 — Antisipasi keberatan pembaca, lalu jawab dengan data

**Alasan:** SparkToro membangun seksi tanya-jawab atas keberatan yang diantisipasi ("angka paid search 1% pasti salah", "Google kalah dari ChatGPT?") dan menjawabnya dengan data SEBELUM pembaca sempat meragukan. Ini adalah "nilai lebih" dalam bentuk sikap: artikel menguji dirinya sendiri.

**Aturan v2:** tiap artikel WAJIB mengantisipasi 1–2 keberatan alami pembaca dan menjawabnya dengan data di badan (bukan hanya di FAQ). Keberatan ditulis sebagai kalimat pembaca ("Bukankah…?", "Kalau begitu, berarti…?") lalu dijawab dengan angka + sumber. Jawaban keberatan yang paling kuat BOLEH menjadi salah satu FAQ.

**Sebelum (pola lama — ketegangan dibiarkan tanpa jawaban):**
> "Volume QRIS melonjak 148,54 persen pada 2025."

**Sesudah (pola v2 — keberatan diantisipasi dan dijawab):**
> "Volume melonjak 148,54 persen, sedangkan pengguna hanya bertambah 7,41 persen. Selisih itu bukan kesalahan data — dua lembaga resmi berbeda soal total volume 2025, dan selisihnya diungkap di Metodologi, bukan disembunyikan di badan."
> — draf QRIS, "Apa yang Data Ini Tidak Katakan". Keberatan ("datanya salah?") dijawab sebelum ditanyakan.

### Perubahan 6 — Temuan negatif dilaporkan, bukan disembunyikan

**Alasan:** Backlinko melaporkan temuan NOL korelasi (page speed, schema, HTML size: tidak ada korelasi dengan peringkat) dengan jujur — artikel terasa seperti laporan penelitian yang bisa dipercaya, bukan artikel yang hanya mencari angka sensasional.

**Aturan v2:** bila data menunjukkan TIDAK ADA perbedaan, TIDAK ADA korelasi, atau selisih yang tidak signifikan, laporkan apa adanya — itu temuan, bukan kegagalan. Jangan memolesnya menjadi klaim ("hampir menang", "nyaris unggul") dan jangan membuangnya diam-diam. Contoh nyata (draf U9): "Selisih 1,32 poin itu hanya sedikit di atas margin kesalahan survei sebesar plus-minus 1,1 persen, menurut APJII 2026." — selisih yang nyaris tidak signifikan dilaporkan sebagai selisih yang nyaris tidak signifikan.

### Perubahan 7 — Penutup = implikasi/aksi, bukan ringkasan ulang

**Alasan:** penulis Inggris menutup dengan implikasi/aksi, bukan ringkasan ulang (TwG: satu kalimat ajakan ke depan; SEL: "Bottom line" 2 kalimat — implikasi SEO; Backlinko/SparkToro: tidak ada ringkasan ulang karena ringkasan sudah di depan). Ringkasan ulang di akhir adalah pengulangan — dan pengulangan adalah musuh nilai lebih.

**Aturan v2:**
- Rezim SEO: penutup tetap berjudul keputusan ("Sebelum Memutuskan") berisi sintesis + disclaimer + penenang ("Jangan panik!") + SATU langkah konkret yang bisa dikerjakan pembaca — sesuai penanda §2 no. 14.
- Rezim data: penutup berisi implikasi angka itu (apa artinya bagi pembaca; apa yang harus diperhatikan berikutnya) dalam 1–2 kalimat, BUKAN pengulangan Ringkasan. Bila penutup hanya mengulang Ringkasan dengan kata berbeda, hapus penutupnya — artikel berakhir di FAQ/Referensi.

### Yang TIDAK diadopsi dari penulis Inggris (dengan alasan)

| Pola mereka | Keputusan | Alasan |
|---|---|---|
| Studi kasus merek nyata sebagai bukti ("How Are Brands Engaging…", L'Oréal) | **TIDAK mentah-mentah** | Aturan internal melarang merek disebut/dipromosikan di intro, badan, caption, Metodologi (hanya lewat Referensi). Yang diadopsi hanya polanya: "satu contoh konkret yang terukur per klaim" — contoh itu harus DATA dari Referensi (angka + tahun), bukan kisah sukses merek. |
| Suara orang pertama "I" + opini tajam/kasar (SparkToro) | **TIDAK untuk suara; hanya semangatnya** | Suara Garuda institusional dan menjawab "Anda"; "I" personal merusak konsistensi suara. Yang diadopsi: keberaniannya — membantah narasi populer DENGAN DATA dan melaporkan temuan yang melawan asumsi umum, tetap dengan suara Garuda. |
| Variasi panjang kalimat ekstrem (kalimat 1 kata / 40+ kata) | **TIDAK** | Target panjang kalimat kita (maks 25 kata, target 20–25) tetap berlaku; variasi ritme dicapai lewat penanda §2 no. 9 (kalimat pendek menohok + elipsis), bukan lewat kalimat 40 kata. |
| Ringkasan temuan mentah bernomor di depan (Backlinko: 12 temuan) | **TIDAK mentah-mentah** | Ringkasan kita tetap bentuk Ringkasan artikel (jawaban langsung + angka + ketegangan, Perubahan 1) — bukan daftar temuan mentah ala studi. |
| Esai caveats panjang di tengah artikel | **TIDAK** | Kejujuran metodologis tetap ringkas (Perubahan 4): 1 paragraf di badan + seksi batas sebelum Metodologi. |

---

## §4 — Pembuka

### Rezim SEO — tidak berubah dari penanda §2 no. 1
Definisi fungsional (apa + gunanya, maks 2 kalimat) → klaim pengalaman "saya" → "Singkat saja!" yang memadatkan metode. Tanpa basa-basi, tanpa definisi ensiklopedis murni.

### Rezim data — diperketat (Perubahan 1)
Dua kalimat pertama Ringkasan WAJIB memuat: jawaban langsung + angka kunci dengan label sumber + tahun. Kalimat ketiga (bila ada) menyatakan ketegangan/kenapa penting. Pembuka definisi ("X adalah…") dan pembuka teori ("Di era digital…") DILARANG di rezim data — keduanya sudah dilarang di standar v1.1 §6.4; v2 menambahkan: pembuka yang hanya merangkum tanpa angka juga dilarang (itu ringkasan tanpa nilai).

**Sebelum (pola lama — pembuka tanpa angka):**
> "QRIS adalah sistem pembayaran berbasis kode QR di Indonesia. Artikel ini membahas perkembangan QRIS berdasarkan data Bank Indonesia."

**Sesudah (pola v2 — pembuka dengan jawaban + angka + ketegangan):**
> "Paling online di antara pengguna internet Indonesia Gen Z dan Milenial bukan Gen Z, melainkan Milenial — dan paling online berarti penetrasi tertinggi."
> — draf U9, Ringkasan. Jawaban langsung di kalimat pertama; angka + sumber + tahun menyusul di kalimat berikutnya.

---

## §5 — Penyajian data/bukti

Aturan data v1.1 §5 tetap berlaku penuh (sumber primer diutamakan; label nama + tahun di kalimat yang sama/sebelumnya; aritmetika turunan dihitung ulang; angka dibuang dicatat; Metodologi + Referensi 0 orphan). V2 menambahkan CARA menyajikannya:

1. **Angka selalu dengan sumber + tahun di kalimat yang sama** — tanpa pengecualian. Sumber disebut sebagai label faktual ("menurut APJII 2026"), bukan sebagai promosi.
2. **Satu klaim = satu contoh konkret yang terukur.** Setiap klaim penting disertai angka, harga, rasio, atau contoh bernama yang bisa diperiksa pembaca (penanda §2 no. 8). Klaim tanpa contoh konkret dikembalikan ke drafter.
3. **Selisih antar-sumber diungkap, bukan disembunyikan.** Bila dua penerbit berbeda atas angka yang sama, selisihnya dilaporkan di badan + Metodologi — selisihnya sendiri bisa jadi temuan (Perubahan 4).
4. **Contoh buruk vs natural berdampingan** (rezim SEO, penanda §2 no. 12): contoh promosi yang buruk ditampilkan utuh berdampingan dengan versi naturalnya — pembaca belajar dari kontras, bukan dari larangan abstrak.
5. **Merek luar hanya lewat Referensi.** Merek/kompetitor di badan TIDAK disebut sebagai bukti kisah sukses (lihat "Yang TIDAK diadopsi" §3). Pengecualian: merek itu sendiri adalah subjek berita yang diberitakan (rezim berita), atau nama tool/kasus yang memang bagian dari fakta (mis. "skema tautan J.C. Penney yang dibuka kembali pada tahun 2011 oleh The New York Times" — kasus bernama sebagai fakta sejarah, bukan sebagai promosi).
6. **Posisi ganda PBN/beli backlink — diputuskan pemilik 28 Nov 2026 ~17:19, BUKAN kontradiksi.** PBN dan beli backlink dilarang (oleh aturan Google) bila orang tidak memahami caranya — KITA melakukannya karena kita memahami caranya. Peringatan di depan bahwa itu melanggar panduan Google, lalu tutorial lengkap, lalu keputusan diserahkan ke pembaca. Artikel lama yang mengajarkan PBN/beli backlink TIDAK dihapus dan TIDAK diubah pendiriannya. Drafter yang menemukan "kontradiksi" ini di artikel lama TIDAK BOLEH "memperbaikinya" — itu posisi yang disengaja.

## §6 — Paragraf + kalimat (TIDAK BERUBAH — dan kini terbukti standar industri)

Aturan kanonik v1.1 §6.1–§6.2 berlaku penuh tanpa perubahan: maks 2 kalimat per paragraf, target 20–25 kata, kalimat terpanjang 25 kata, aturan gabung (merge), awalan maks 2× prosa / 3× daftar (metode gabungan, stem = token pertama PENUH).

**Yang baru di v2 hanyalah pembuktiannya:** keenam penulis Inggris yang dibaca penuh semuanya memakai paragraf 1–3 kalimat dan kalimat tanya sebagai transisi — aturan paragraf kita BUKAN kekangan lokal, melainkan cara menulis standar publikasi yang paling dipercaya di industri ini. Drafter yang merasa aturan ini "membatasi" sedang salah alamat: yang membatasi adalah ketiadaan data, bukan pendeknya paragraf.

**Kalimat tanya sebagai transisi — BOLEH, secukupnya.** Satu kalimat tanya per seksi, sebagai judul transisi atau pembuka paragraf, untuk menarik pembaca ke bagian berikut (pola Ahrefs/Backlinko/SparkToro). Bukan template — bila setiap H2 diawali pertanyaan, itu pola baru dan harus dipecah (perangkat RANDOM §2).

## §7 — Penutup

### Rezim SEO — tidak berubah dari penanda §2 no. 14
Penutup berjudul keputusan ("Sebelum Memutuskan"): sintesis + disclaimer + penenang ("Jangan panik!") + satu langkah konkret. FAQ 5 → Referensi otoritas tinggi → CTA komersial HANYA di akhir. Contoh nyata (Blueprint, Penutup): "Mulailah dari satu tautan yang layak dikutip. Bukan seribu tautan, bukan paket termurah, bukan jaringan yang menjanjikan peringkat semalam."

### Rezim data — diperketat (Perubahan 7)
Penutup = implikasi/aksi (1–2 kalimat), bukan ringkasan ulang. Bila penutup hanya mengulang Ringkasan dengan kata berbeda, hapus penutupnya. FAQ 5 → Referensi (0 orphan, entri berita Garuda di paling atas bila sudah live) → tanpa CTA komersial di tengah artikel.

## §8 — Nada + suara (yang TIDAK boleh ditiru dari penulis Inggris)

| Nada mereka | Keputusan v2 | Alasan |
|---|---|---|
| Formal-korporat optimistis (Think with Google) — pembaca = "brands", tanpa "you" akrab | **TIDAK** | Suara Garuda menyapa "Anda" sebagai manusia, bukan sebagai "brand". |
| Personal-kasar + opini tajam (SparkToro: "scare the stock-price-worshiping-crap out of me") | **TIDAK** | Merusak kredibilitas institusional dan konsistensi suara Garuda. |
| Santai-ahli + "you" langsung (Ahrefs/Backlinko) | **SUDAH ADA — dalam bentuk Garuda** | Ini sudah suara Garuda: "Anda" + perintah langsung + tawa khas (§2 no. 3–4). Tidak ada yang perlu ditiru — yang perlu dijaga adalah tidak kehilangan keberanian dan kehangatannya. |
| Jurnalistik-netral tanpa sapaan (Search Engine Land) | **HANYA untuk rezim berita** | Netralitas jurnalistik cocok untuk klaster berita (NewsArticle), bukan untuk artikel blog Garuda yang bersuara. |
| Suara institusional tanpa penulis (TwG PDF) | **HANYA untuk laporan/dek** | Cocok untuk laporan tren berbentuk slide/dek, bukan untuk artikel blog. |

---

## §9 — Larangan (lanjutan standar v1.1 §2)

Yang di bawah ini BERLAKU di v2 sebagai tambahan atas larangan v1.1 §2 (yang semuanya tetap berlaku: larangan survei oleh kita, mengarang angka/nama/kutipan, menyalin verbatim, angka kunci hanya dari sekunder tanpa pengungkapan, mengubah keyword agar cocok judul, nasihat generik sebagai data-driven, menimpa edisi tahunan beku, motion inline, foto AI pengganti foto nyata, minta gate tanpa set sapuan + manifest).

| Larangan baru v2 | Sumber |
|---|---|
| Mengacak kata supaya lolos checker (difflib/LCR turun tanpa mengubah isi) | Pemilik 28 Nov 2026 ~17:09–17:10 |
| Menjadikan lolos checker sebagai fokus/tujuan penulisan | Pemilik ~17:10 |
| Mengganti suara Garuda dengan suara penulis Inggris (formal-netral / "I" personal / korporat) | Pemilik ~17:12 |
| Mencampur dua rezim suara dalam satu artikel (§1) | Inventaris §2 |
| Menyebut kisah sukses merek sebagai bukti di badan artikel | Analisis pola 5 (§3) |
| Menutup artikel dengan ringkasan ulang Ringkasan | Perubahan 7 (§3) |
| "Memperbaiki" posisi ganda PBN/beli backlink di artikel lama (itu posisi disengaja) | Pemilik ~17:19 |
| Menulis kalimat badan yang hanya menyalin angka grafik/tabel ke prosa | Perubahan 3 (§3) |
| Menyembunyikan temuan negatif (tidak ada perbedaan/korelasi) atau memolesnya jadi klaim | Perubahan 6 (§3) |

## §10 — Cara memakai format ini

1. **Sebelum menulis, baca §2 (inventaris gaya) + tentukan rezim (§1).** Bila artikelnya SEO/link building, suaranya "saya" si praktisi; bila data/statistik, suaranya netral-bersumber. Jangan mulai menulis sebelum rezimnya dikunci di brief.
2. **Terapkan 7 perubahan §3 sebagai checklist penulisan** — bukan sebagai hiasan sesudah draf jadi. Ringkasan 3 unsur ditulis PERTAMA (sebelum badan); simpulan per seksi ditulis BERSAMA seksinya; keberatan pembaca ditulis SEBELUM FAQ.
3. **Periksa draf dengan Lampiran A standar v1.1** (checklist drafter) + cek-aturan-paragraf + penghitung awalan + checker DENGAN set pembanding. Checker adalah alat ukur — LOLOS 0 adalah syarat perlu, bukan tujuan.
4. **Alur gate tidak berubah** (verifikasi → gate draf QC → instal → gate live QC) — dengan catatan peran: verifikasi per-draft kini dipegang tim checker, R&D melatih + menyempurnakan sistem (keputusan pemilik 28 Nov 2026 ~16:49).
5. **Bila satu aturan v2 bertentangan dengan naluri menulis Anda, aturan yang menang** — kecuali aturan itu membuat kalimat menjadi tidak jujur atau tidak bisa dibaca. Bila itu terjadi, laporkan ke R&D sebagai calon preseden (bukan diam-diam dilanggar).

---

## §11 — Keputusan pemilik + rencana GitHub (JANGAN DIEKSEKUSI SEBELUM PERSETUJUAN)

### Keputusan yang masih butuh pemilik
1. **Menggantikan atau mendampingi?** Apakah v2 MENGGANTIKAN `standar-penulisan-terbaik.md` (21 Nov 2026, dokumen kanonik di `Dediariko/standar`) atau BERDIRI DI SAMPINGNYA sebagai berkas baru? Rekomendasi R&D: berdiri di sampingnya — menjaga riwayat git + dokumen kanonik tetap utuh; v2 menjadi format operasional yang dirujuk drafter sehari-hari, kanonik tetap menjadi arsip prinsip. Bila pemilik memilih menggantikan, berkas kanonik diperbarui di tempat yang sama (bukan dihapus).
2. **Persetujuan push.** Push ke GitHub MENUNGGU persetujuan pemilik (perintah tugas ini). Bila disetujui, eksekusi mengikuti rencana di bawah.

### Rencana GitHub (tidak dieksekusi)
- **Repo:** `Dediariko/standar` (privat, branch `main`) — rumah format penulisan. BUKAN `R-D-Tools` (isinya alat + dokumen tim; `peta-peran-tim-seo-sistem-rnd.md` §4 di repo itu sendiri merujuk standar penulisan ke luar repo) dan BUKAN `Garuda-Lite` (murni kode tema) atau `link`/`Digital` (peninggalan 2021 yang hampir kosong).
- **Path tujuan:** `format-penulisan-v2.md` (root repo, sejajar dengan `standar-penulisan-terbaik.md`).
- **Yang berubah vs yang ada sekarang:** SATU berkas baru ditambahkan; TIDAK ADA berkas yang diubah/dihapus. `README.md` repo ditambah satu entri indeks untuk berkas baru. `AGENTS.md` repo dicatat dulu (tanggal + sumber perintah pemilik) sesuai aturan pakai repo — baru dokumen diperbarui.
- **Yang TIDAK disentuh:** `blog-sora/` (dokumen klien — perubahan lewat Yudha); semua berkas standar yang sudah FINAL/DIKUNCI.

---

## Lampiran A — Tabel perubahan v2 (ringkas)

| # | Perubahan | Alasan | Sumber pola |
|---|---|---|---|
| 1 | Ringkasan 3 unsur (jawaban + angka kunci + kenapa penting) | Pembaca tahu besarnya temuan + alasannya peduli sebelum menggulir | TwG (angka di kalimat ke-2); SEL ("Why we care") |
| 2 | Satu temuan = satu grafik + satu kalimat simpulan tebal | Tiap temuan bisa dikutip sendiri; pembaca sibuk tetap mendapat nilai | Backlinko ("Key Takeaway" per seksi) |
| 3 | Teks di sekitar grafik menafsirkan, bukan mengulang angka | Pengulangan angka grafik bukan nilai lebih | Backlinko / SparkToro |
| 4 | "Apa yang Data Ini Tidak Katakan" wajib + batas klaim terkuat ikut di badan | Mengakui batas di muka membuat klaim lebih kredibel | Ahrefs (discrepancies di depan); SparkToro (caveats di depan) |
| 5 | Antisipasi 1–2 keberatan pembaca, jawab dengan data di badan | Artikel menguji dirinya sendiri sebelum pembaca meragukan | SparkToro (seksi tanya-jawab keberatan) |
| 6 | Temuan negatif dilaporkan apa adanya | Laporan yang hanya mencari angka sensasional tidak bisa dipercaya | Backlinko (temuan nol korelasi) |
| 7 | Penutup = implikasi/aksi, bukan ringkasan ulang | Ringkasan ulang adalah pengulangan — musuh nilai lebih | TwG; SEL ("Bottom line") |
| — | Studi kasus merek di badan | TIDAK diadopsi mentah-mentah | Aturan internal: merek hanya lewat Referensi |
| — | Suara "I" personal + opini kasar | TIDAK untuk suara; hanya semangat keberaniannya | Suara Garuda institusional + "Anda" |
| — | Variasi panjang kalimat ekstrem | TIDAK | Batas 25 kata tetap; ritme lewat penanda §2 no. 9 |

## Lampiran B — Riwayat

- **v2 DRAF, 28 Nov 2026 (R&D):** penyusunan ulang format berdasarkan cara penulis Inggris menulis (6 artikel dibaca penuh: Think with Google ×2, Ahrefs, Backlinko, SparkToro, Search Engine Land) + inventaris gaya khas Garuda Blog (14 penanda, dari dokumen gaya + standar SEO/link building + Blueprint 106 hlm + draf QRIS/U9). Keputusan pemilik yang mengikat di dalamnya: fokus bukan lolos checker (~17:10); perbaikan sapuan harus penulisan ulang sungguh-sungguh (~17:09); gaya Garuda diinventarisir + dipertahankan (~17:12); posisi ganda PBN/beli backlink disengaja (~17:19). Menunggu persetujuan pemilik sebelum diterapkan + di-push ke `Dediariko/standar`.
- **v1 (kanonik):** `standar-penulisan-terbaik.md`, 21 Nov 2026, 752 baris — tetap berlaku sampai pemilik memutuskan lain (§11).
