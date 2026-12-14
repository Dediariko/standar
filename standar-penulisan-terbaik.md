# STANDAR PENULISAN TERBAIK
## Standar Penulisan Artikel — Komprehensif, Lengkap, Tuntas

**Status:** STANDAR BERLAKU — disusun 21 November 2026.
**Sumber:** sintesis dari (a) panduan resmi Google (Helpful Content, E-E-A-T, konten AI, kebijakan spam), (b) standar tulisan manusiawi / anti-AI terbaik dari internet (riset primer, detektor AI, kode editorial NYT / Guardian / BBC / SPJ, kerangka information gain), dan (c) standar kita sendiri yang sudah teruji di lapangan (Standar Penulisan Manusiawi FINAL 16 Nov 2026, Standar Artikel SEO & Link Building, Standar Media Pendukung, dan seluruh pelajaran AGENTS.md).
**Cara memakai dokumen ini:** **Keputusan:** dokumen ini adalah sumber kebenaran tunggal untuk penulisan artikel di semua situs kita. Dokumen lama (Standar Manusiawi, Standar Artikel SEO, Standar Media) tetap berlaku untuk detail genre masing-masing **sepanjang tidak bertentangan dengan dokumen ini** — bila bertentangan, dokumen inilah yang berlaku.
**Keputusan:** setiap keputusan yang diambil penyusun atas kontradiksi dan celah lama ditulis eksplisit dengan label **"Keputusan:"** di bawah aturan yang bersangkutan, supaya pemilik situs bisa membatalkannya sepulang nanti. Tidak satu pun keputusan di bawah ini mengubah keputusan langsung pemilik situs yang tercatat — keputusan pemilik situs selalu menang.

---

# §0 — Tesis dan Prinsip Dasar

## §0.1 Tesis

Tulisan yang baik berasal dari **pengalaman + penilaian penulis**, bukan dari alat yang dipakai menulis. Uji inti yang tidak berubah sejak Standar Manusiawi 16 Nov 2026:

> **Bila nama penulis dan nama situs ditukar dan artikel tetap terasa sama, artikel itu belum manusiawi dan belum bernilai.**

Artikel yang lolos standar ini adalah artikel yang **hanya bisa ditulis oleh penulis ini, untuk pembaca ini, tentang pengalaman/pengetahuan ini** — dan yang memberi pembaca sesuatu yang tidak ia dapatkan dari artikel lain tentang topik yang sama.

## §0.2 Lima prinsip dasar

**1. People-first (pembaca dulu, mesin pencari kemudian).**
Artikel dibuat terutama untuk membantu orang yang datang langsung ke situs, bukan untuk memanipulasi peringkat. SEO adalah cara agar mesin pencari menemukan dan memahami konten — SEO yang diterapkan pada konten people-first adalah kegiatan yang membantu, bukan sebaliknya (Google, "Creating Helpful, Reliable, People-First Content", https://developers.google.com/search/docs/fundamentals/creating-helpful-content).
**Cara menguji (§12):** uji #12 "mengapa" — bila artikel ini tetap layak terbit seandainya mesin pencari tidak ada, ia people-first. Bila alasan satu-satunya ia ditulis adalah "mengejar kata kunci / kuota / trafik", ia tidak lolos.

**2. E-E-A-T — Experience, Expertise, Authoritativeness, Trustworthiness.**
Keempatnya dinilai dari bukti yang terlihat (§3). **Trust adalah yang paling penting**: halaman yang tidak tepercaya punya E-E-A-T rendah betapa pun berpengalaman, ahli, atau otoritatif pembuatnya (Search Quality Evaluator Guidelines §3.4, edisi 11 September 2025, https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf). E-E-A-T sendiri bukan faktor ranking spesifik — tetapi sistem Google memakai campuran faktor yang mengidentifikasi konten dengan E-E-A-T baik, dan memberi bobot lebih besar lagi untuk topik YMYL.

**3. Kejujuran — tentang fakta, tentang batas, tentang proses.**
Angka selalu dengan sumber + tahun. Korelasi bukan kausalitas. Yang tidak diketahui ditulis tidak diketahui. Yang gagal ditulis gagal. Biaya, waktu, dan risiko ditulis jujur termasuk yang tidak enak. Tidak ada klaim yang dikarang: tidak ada angka karangan, kutipan karangan, testimoni karangan, insiden karangan, atau profil penulis karangan.

**4. Nilai tambah yang terukur (information gain).**
Setiap artikel **wajib** memuat sesuatu yang artikel lain tentang topik yang sama tidak punya (§4). Artikel yang hanya merangkum ulang apa yang sudah ada — betapa pun rapinya — adalah konten komoditas. Google: "Don't just recycle what others on the internet have already said, or could easily be produced by a generative AI model" (Google, "Guide to Optimizing for Generative AI Features", diperbarui 10 Juli 2026, https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

**5. Kualitas dinilai, cara produksi tidak.**
AI boleh membantu riset, draf, dan hitungan — sama seperti strategi QC. Yang dinilai adalah teks yang terbit. Sebaliknya, AI **bukan** keunggulan dan **bukan** pelanggaran: "Using AI doesn't give content any special gains. It's just content" (Google, "Google Search's guidance about AI-generated content", 8 Februari 2023, https://developers.google.com/search/blog/2023/02/google-search-and-ai-content). Tetapi: memakai AI untuk menghasilkan banyak halaman tanpa menambah nilai bagi pengguna adalah pelanggaran kebijakan spam (scaled content abuse), dengan cara apa pun konten diproduksi — otomasi, manusia, atau kombinasi keduanya.

## §0.3 Apa yang BUKAN standar ini

- **Skor detektor AI BUKAN syarat lolos/gagal.** Detektor (GPTZero, Turnitin, Originality.ai, dan sejenisnya) hanya mengestimasi dua sifat statistik — perplexity dan burstiness — bukan menentukan siapa penulisnya. Bukti: detektor salah melabeli 61,22% esai TOEFL tulisan manusia penutur non-native (Liang dkk., Stanford, *Patterns* 4(7), 14 Juli 2023, https://arxiv.org/html/2304.02819v3); OpenAI menonaktifkan classifier-nya sendiri pada 20 Juli 2023 karena akurasinya rendah (hanya 26% teks AI teridentifikasi benar, 9% teks manusia salah dilabeli). **Keputusan:** skor detektor hanya sinyal pendukung untuk penyelidikan lanjutan, tidak pernah menjadi vonis. Gate memakai aturan yang dapat dihitung (§1) dan uji manusia (§2), ditambah alat ukur yang bisa dijelaskan (variasi ritme kalimat, daftar frasa template — lihat §9.5).
- **Jangan memalsukan ketidaksempurnaan.** Menabur typo buatan, slang yang dipaksakan, atau keanehan kosmetik untuk "mengelabui detektor" dilarang — itu tidak menyentuh kedataran tulisan dan justru merusak makna. Ketidaksempurnaan yang sah adalah kejujuran substantif: mengakui apa yang belum diketahui, apa yang gagal, dan batas data.
- **Standar ini tidak mengukur alat.** Tidak ada aturan "dilarang memakai AI" dan tidak ada aturan "wajib memakai AI". Yang diukur: teks, bukti, dan kejujuran proses (§8).

---

# §1 — Larangan yang Dapat Dihitung

Setiap larangan di bawah ini bernilai **0** kecuali disebutkan ambangnya. "Dapat dihitung" artinya pemeriksa gate bisa menghitungnya dari teks akhir artikel dan menyatakan lolos/gagal tanpa menebak-nebak.

## §1.1 Larangan bentuk (tidak terpola)

**#1 — Pembuka definisi ("X adalah…") — 0.**
Pembuka harus memuat focus keyword + fakta, adegan, atau pertanyaan spesifik — bukan definisi ensiklopedis.
**Keputusan:** pengecualian SATU genre tetap berlaku — artikel SEO/link building Garuda boleh memakai pembuka definisi **fungsional** (definisi maks 2 kalimat, tidak boleh berdiri sendiri, wajib diikuti klaim pengalaman dan blok ringkasan), sesuai keputusan yang dikunci 14 Nov 2026. Di luar genre itu, larangan 0 tanpa pengecualian. Standar Manusiawi wajib dibaca bersama catatan pengecualian ini.

**#2 — Pembuka berpola sama dengan artikel lain — 0.**
Tiap pembuka unik; tidak ada dua pembuka yang berpola sama. **Metode baku: adaptasi pembuka dari artikel luar.** Setiap artikel mengadaptasi pembukanya dari SATU artikel luar (website lain, topik sejenis) yang BERBEDA untuk tiap artikel — ambil sudut/struktur pembukanya, tulis ulang dengan kata-kata sendiri dan fakta + angka terverifikasi kita (bukan menyalin kalimatnya). **Berlaku untuk SEMUA artikel di SEMUA situs, termasuk PBN** — bukan hanya artikel "contoh".
**Larangan tambahan — satu gaya pembuka sebagai template baku:** gaya pembuka apa pun — storytelling/skenario, definisi, pertanyaan, data/angka, kontras, pernyataan masalah — dilarang dijadikan template baku lintas artikel. Bila semua artikel membuka dengan gaya yang sama, itu pola baru, betapa pun bagus gaya itu.
**Keputusan (5 Des 2026, putusan pemilik "Jadikan ini standar di seluruh situs. Termasuk PBN.."):** preseden pemicu — ke-6 artikel kluster Peluang Usaha Garuda semuanya membuka dengan skenario storytelling ("Seorang tetangga menitipkan anaknya…", "Pemilik warung makan…", "Misalnya, seorang penjual kue…", "Celana favorit Anda robek…", "Anak tetangga Anda kesulitan matematika…", "Tetangga Anda mengadakan syukuran…"); storytelling sebagai template baku dinyatakan pola baru dan dilarang, dan keenam pembukanya diganti dengan adaptasi dari 6 artikel luar yang berbeda. Aturan lama #2 sudah memuat inti adaptasi ini tetapi scope-nya terbatas pada artikel "contoh" — scope itu dicabut; mulai 5 Des 2026 aturan ini berlaku untuk semua artikel di semua situs termasuk PBN.
**Cara menguji:** bandingkan pembuka artikel ini dengan pembuka 3 artikel terakhir sejenis; bila kerangkanya sama dengan ganti kata kunci saja, gagal. Bila dua artikel dalam satu batch/kluster membuka dengan gaya yang sama, gagal — sekalipun masing-masing pembuka "unik" kata-katanya.

**#3 — Penutup template — 0.**
Bukan blok yang sama di semua artikel. Tiap penutup beda bentuknya (tips, pertanyaan, pendirian, adegan, gambaran hasil), dengan CTA yang dijalin natural dan berbeda-beda.
**Cara menguji:** bandingkan penutup dengan penutup 3 artikel terakhir; bila bentuknya sama, gagal.

**#4 — Frasa klise — 0 di prosa.**
Daftar 20 frasa larangan dari Audit #1 QC (lihat Standar Manusiawi §2.2 butir 4) — 0 kemunculan di prosa. Daftar kata penanda AI yang bersifat historis (mis. "delves", "showcase", "realm" dan sejenisnya) **bukan** aturan permanen — pola struktural dan retoris lebih tahan lama daripada daftar kata.
**Cara menguji:** cari tiap frasa dalam daftar di teks prosa (hitung dengan skrip).

**#5 — Awalan kalimat berulang — maks 2× di prosa, maks 3× di butir daftar.**
Keputusan pemilik situs 14 Nov 2026 16:35 — tidak berubah.
**Cara menguji:** hitung kata pertama tiap kalimat prosa dari **teks akhir** (bukan dari klaim siapa pun, bukan dari instruksi Edit, bukan dari blok "Teks lama"/"Teks baru" yang tinggal sebagai catatan). Checker paragraf **tidak** memeriksa awalan — draf yang LOLOS checker tetap bisa gagal di sini (preseden Glosarium 35523: "Istilah" 4×; preseden Batch A re-check #1: 14–22 awalan di 4 dari 6 draf). Hitung ulang SEMUA awalan sesudah tiap perbaikan — perbaikan bisa menciptakan tabrakan baru (preseden 43507 re-gate #2).

**#6 — Kalimat generik — 0.**
Kalimat yang lolos uji pindah artikel (§2 uji #1) — kalimat yang tetap masuk akal bila dipindahkan ke artikel lain — adalah kalimat generik dan harus dihapus atau diberi isi spesifik.
**Cara menguji:** uji pindah artikel pada tiap kalimat pembuka tiap bagian.

**#7 — Pengulangan frasa/jangkar yang sama — 0 di paragraf berdekatan.**
Frasa atau jangkar yang sama tidak boleh berulang di paragraf-paragraf yang berdekatan tanpa alasan.
**Cara menguji:** baca dua paragraf berurutan; bila satu frasa kunci berulang tanpa fungsi baru, gagal.

**#8 — Label meta yang mengumumkan isi — 0.**
"Pendirian artikel ini:", "Kesimpulan artikel ini:", "Artikel ini akan membahas…" dan sejenisnya — 0. Tulis saja isinya.

## §1.2 Larangan isi dan nilai

**#9 — Artikel tanpa keputusan — 0.**
Satu pendirian tegas per artikel. Artikel yang hanya menyeimbangkan semua sudut tanpa memilih adalah keseimbangan palsu — dan terbaca sebagai penghindaran.
**Cara menguji:** uji #10 (§2) — bila tidak ada kalimat pendirian yang bisa dikutip, gagal.

**#10 — Daftar tanpa pilihan — 0.**
Daftar harus diakhiri pilihan penulis: mana yang dipilih, untuk siapa, dan mengapa.
**Cara menguji:** baca akhir tiap daftar bernomor/berbutir; bila tidak ada pilihan, gagal.

**#11 — Saran yang berlaku untuk semua orang — 0.**
Tiap saran harus menyebut SIAPA yang cocok dan SIAPA yang tidak cocok.
**Cara menguji:** tiap saran "lakukan X" harus disertai "cocok untuk …; tidak cocok untuk …" atau padanannya.

**#12 — Angka tanpa sumber dan tanpa tanggal — 0 di badan artikel.**
Setiap angka di badan artikel wajib disertai sumber + tahun di tempat yang sama (nama sumber + tahun, singkat — mis. "(Backlinko, 2025)"); sumber lengkapnya di Referensi.
**Keputusan:** ini menyelesaikan kontradiksi lama antara "sumber disebut namanya di badan" dan "sumber HANYA via Referensi". Aturannya: **angka/fakta di badan wajib membawa atribusi singkat (nama + tahun)** — karena tanpa itu "angka dengan sumber+tahun" tidak bisa diuji. Yang dilarang adalah **mempromosikan** sumber: sumber tidak boleh disebut/dipuji di intro, caption, atau Metodologi, dan tidak boleh ditulis dengan nada iklan ("menurut situs terkenal X…"). Referensi tetap satu-satunya tempat detail lengkap sumber (judul sebagai anchor text, tanpa URL mentah panjang).
**Keputusan (5 Des 2026, putusan pemilik "Kita punya statistik sendiri.. jadi bangun internal link ke sana."): angka STATISTIK (pengguna, jangkauan iklan, pangsa, dsb.) WAJIB diambil dari artikel statistik KITA bila ada yang relevan, dengan INTERNAL LINK ke artikel statistik itu** — bukan menukil sumber luar langsung. Atribusinya adalah tautan internal ke artikel statistik itu (+ tahun edisinya). Berlaku saat memungkinkan (bila ada artikel statistik relevan di situs itu); bila tidak ada artikel statistik relevan, sumber luar terverifikasi tetap dipakai (nama + tahun). Itulah alasan setiap situs punya artikel statistik. Aturan ini sudah berlaku untuk Garuda sejak format v2.1 (28 Nov 2026 ~20:03); mulai 5 Des 2026 berlaku untuk SEMUA situs termasuk PBN. **Preseden:** pembuka Editing Video "Iklan YouTube 155 juta, TikTok 240 juta (DataReportal Digital 2027)" diperbaiki menjadi menukil Statistik Media Sosial 2026 kita (post 50240, /daftar-media-sosial-paling-banyak-digunakan-2026/) dengan tautan internal.
**Cara menguji:** hitung semua angka di badan; tiap angka harus punya (sumber, tahun) di kalimat yang sama atau kalimat sebelumnya.

**#13 — "Biaya" yang disembunyikan — 0.**
Harga, waktu, dan risiko ditulis jujur, termasuk yang tidak enak. Tidak ada biaya yang disembunyikan sampai akhir artikel.
**Cara menguji:** bila artikel membahas sesuatu yang berbayar/memakan waktu/berisiko, harga/waktu/risiko itu harus tertulis sebelum penutup.

## §1.3 Larangan baru dari riset (2026)

**#14 — Tulis-ulang satu sumber — 0.**
Artikel tidak boleh seluruh isinya berasal dari satu sumber yang ditulis ulang (parafrase). Minimal dua sumber independen, atau satu sumber + materi orisinal penulis (data sendiri, pengujian sendiri, kutipan ahli yang diwawancarai sendiri).
**Cara menguji (§4):** bandingkan struktur dan isi artikel dengan sumber utamanya; bila urutan bagian dan isi mengikuti satu sumber dari awal sampai akhir tanpa tambahan orisinal, gagal. Gate memeriksa kesamaan teks: cari 3–5 kalimat khas artikel di mesin pencari dengan tanda kutip — tidak boleh ada kalimat ≥10 kata yang identik dengan sumber lain, kecuali kutipan verbatim yang diberi atribusi (§5.3).

**#15 — Mengarang kutipan, testimoni, angka, atau insiden — 0.**
Setiap kutipan harus benar-benar diucapkan oleh orang nyata yang bernama, dan dapat diverifikasi (sumber tercantum di Referensi). Setiap testimoni harus dari orang nyata. Setiap angka harus punya sumber + tahun (#12). Setiap insiden/kasus error yang diceritakan sebagai pengalaman penulis harus benar-benar terjadi; bila detail tidak diingat persis, ceritakan polanya tanpa mengarang detail.
**Cara menguji:** tiap kutipan/testimoni dicek ke sumbernya; tiap angka dicek ke #12.

**#16 — Judul tidak sesuai isi — 0.**
Janji judul harus terpenuhi di isi. Angka di judul harus cocok dengan isi (judul "5 Strategi" → tepat 5 strategi di badan; judul "Terlengkap" → buktikan per §4). Tahun di judul harus cocok dengan tahun data di isi.
**Cara menguji:** baca judul, lalu hitung/cek janji itu di badan. Temuan preseden: judul Forum Posting "5 Strategi Penting" yang tidak ada di isi (tertangkap di pre-check Batch A — ad hoc; kini menjadi butir gate baku).

**#17 — Profil penulis palsu / kredensial karangan — 0.**
Dilarang memakai nama rekaan, foto headshot hasil AI, atau kredensial palsu agar konten tampak ditulis pakar manusia. Google: "Any form of deception makes a page untrustworthy to both users and our automated quality systems, and is a signal of a low-quality page."
**Cara menguji:** byline harus mengarah ke halaman penulis yang benar (§3.2); tiap kredensial yang dicantumkan harus dapat diverifikasi.

**#18 — Tanggal palsu / ganti tanggal tanpa pembaruan substansial — 0.**
Tanggal terbit atau "diperbarui" hanya berubah bila isi berubah secara substansial (§7). Mengganti tanggal agar tampak segar padahal isi tidak berubah adalah tanda search-engine-first menurut Google — dan dilarang.
**Cara menguji:** bandingkan tanggal dengan riwayat perubahan isi (§7.2); bila tanggal baru tanpa perubahan substansial, gagal.

**#19 — Bagian "Yang salah dari artikel lama ini" — 0, selamanya.**
Bagian koreksi artikel lama (H2 "Yang salah dari artikel lama ini" / "Apa yang salah dari artikel lama ini?" + daftar "— diperbaiki/dihapus") dilarang ditulis di artikel baru dan dilarang dipertahankan di artikel yang di-refresh.
**Keputusan:** keputusan pemilik situs 17 Nov 2026 18:19 — berlaku untuk SEMUA artikel dan SEMUA dokumen turunan/template. Bila bagian dihapus, kalimat Metodologi yang merujuknya juga dipangkas. (H2 "Koreksi: Indonesia tidak dijajah 350 tahun" di artikel Bapak Republik adalah isi artikel, bukan bagian meta — dipertahankan.)

**#20 — Kalimat pengungkapan bantuan AI ("Draf awal dibantu AI; ...") — 0, selamanya.**
Kalimat pengungkapan bantuan AI dalam penulisan draf dilarang ditulis di artikel — di Metodologi maupun bagian lain. Audiens tidak perlu tahu isi dapur.
**Keputusan:** keputusan pemilik situs 22 Nov 2026 21:44 — berlaku untuk SEMUA artikel dan SEMUA situs. Kalimat "Draf awal dibantu AI; seluruh fakta diverifikasi manual ke sumber yang tercantum di Referensi." (dan varian apa pun yang mengungkapkan bantuan AI) dihapus dari semua artikel live dan semua draf (selesai 22 Nov 2026 malam: 5 artikel live + 15 draf). Verifikasi fakta manual tetap wajib (§8.4) — yang dilarang hanya pengungkapannya di artikel.
**Cara menguji:** cari "dibantu AI" / "dibantu oleh AI" / "dengan bantuan AI" di seluruh teks artikel — 0 kemunculan.

## §1.4 Yang tidak dilarang

- **Memakai AI** untuk riset, draf, dan hitungan — yang dinilai teks yang terbit (§0.3).
- **Menulis panjang** — tidak ada batas atas kata untuk artikel yang memang butuh panjang (§9.4).
- **Mengulang kata kunci** bila natural — yang dilarang adalah pengulangan yang tidak natural (keyword stuffing, §1.1 #7).


---

# §2 — Uji Manusiawi (14 Uji, Dinilai Manusia)

Sebelas uji pertama dipertahankan dari Standar Manusiawi FINAL 16 Nov 2026 (terbukti lewat 2 pilot yang dinilai pemilik situs di HP: Malin Kundang "Terasa manusia, lanjutkan"; Cara Mengurus Paspor "Terasa manusia dan bisa diandalkan"). Tiga uji baru ditambahkan dari riset 2026 (uji #12, #13, #14). Setiap uji dijawab **YA / TIDAK** dengan **satu kalimat bukti** — jawaban tanpa bukti tidak dihitung. Penilaian pemilik situs di HP tetap uji terakhir untuk tiap artikel.

## §2.1 Lima uji bentuk (§2.3 standar lama)

**#1 — Uji pindah artikel: TIDAK.**
Kalimat-kalimat artikel ini hanya masuk akal di artikel ini. Bila satu kalimat bisa dipindahkan ke artikel lain tanpa terasa salah, kalimat itu generik (§1.1 #6).
**Cara menguji:** ambil 3 kalimat dari tiap bagian; bayangkan ditempel di artikel lain sejenis — bila cocok, gagal.

**#2 — Uji tukar nama: TIDAK.**
Artikel ini hanya bisa ditulis oleh situs ini (dan penulis ini). Bila nama penulis dan nama situs ditukar dan artikel tetap terasa sama, artikel belum manusiawi (§0.1).

**#3 — Uji satu kalimat: YA.**
Minimal 1 kalimat yang hanya penulis ini bisa menulis — pengalaman, pengamatan, atau penilaian yang spesifik dan tidak bisa dihasilkan dari merangkum internet.
**Cara menguji:** kutip kalimatnya di laporan gate.

**#4 — Uji kerangka: TIDAK.**
Urutan bagian lahir dari isi, bukan dari template. Bila dua artikel memakai kerangka bagian yang sama, salah satunya harus diubah.
**Cara menguji:** bandingkan daftar H2 dengan 3 artikel terakhir sejenis.

**#5 — Uji pembuka: TIDAK.**
Pembuka tidak bisa dipakai artikel lain dengan hanya mengganti kata kunci (§1.1 #2).

## §2.2 Empat uji nilai (§3.3 standar lama)

**#6 — Uji pulang: YA.**
Pembaca pulang membawa satu hal yang bisa dipakai — tertulis eksplisit, bukan tersirat.
**Cara menguji:** kutip kalimat "yang dibawa pulang" itu di laporan gate.

**#7 — Uji "kenapa tidak Google saja": YA.**
Minimal 1 hal yang hanya ada di artikel ini — yang tidak didapat pembaca dari pencarian biasa (lihat §4).

**#8 — Uji kejujuran: YA.**
Artikel menulis yang gagal, yang tidak diketahui, atau yang mahal — bukan hanya yang berhasil dan murah.
**Cara menguji:** kutip kalimat kejujurannya di laporan gate.

**#9 — Uji keputusan: YA.**
Penulis berani memilih — ada pendirian tegas (§1.2 #9) dan ada pilihan di akhir daftar (§1.2 #10).
**Cara menguji:** kutip kalimat pendiriannya di laporan gate.

## §2.3 Dua uji bukti dan tuntas (§3.4 standar lama)

**#10 — Uji bukti: YA.**
Setiap klaim penting punya bukti yang terlihat: data pendukung, foto nyata, screenshot bukti, infografis dari data terverifikasi, tabel, atau video yang benar-benar ditonton (§10). Klaim tanpa bukti ditandai jujur sebagai pendapat atau pengalaman.
**Cara menguji:** untuk tiap klaim penting, tunjuk buktinya (nama berkas/nomor gambar/tabel).

**#11 — Uji tuntas: TIDAK.**
Pembaca tidak perlu mencari sumber lain untuk pertanyaan yang sama. Semua pertanyaan wajar tentang topik ini terjawab di artikel (penulis menulis daftar pertanyaan pembaca sebelum terbit — lihat §4.2).
**Cara menguji:** bandingkan daftar pertanyaan pembaca dengan isi; bila ada pertanyaan wajar yang tidak terjawab, gagal.

## §2.4 Tiga uji baru (riset 2026)

**#12 — Uji "mengapa" (people-first): YA.**
Artikel ini tetap layak terbit seandainya mesin pencari tidak ada. Pertanyaan Google yang paling penting — "Why is perhaps the most important question to answer about your content" — dijawab: artikel dibuat terutama untuk membantu orang yang datang langsung ke situs.
**Cara menguji:** jawab satu kalimat: "Artikel ini ditulis karena pembaca kami membutuhkan …" — bila jawabannya hanya "mengejar kata kunci X / memenuhi kuota / menargetkan trafik", gagal. **Keputusan:** uji ini juga menjadi penyeimbang target kuantitas — target 219 Pedia, cron artikel harian situs bisnis, dan target kata tidak pernah menjadi alasan menerbitkan artikel yang gagal uji ini. Kuota tidak mengalahkan kualitas.

**#13 — Uji "bukan kompetitor" (information gain): YA.**
Pembaca punya alasan membaca artikel ini, bukan 10 hasil teratas lainnya. Minimal 1 hal di artikel ini yang kompetitor tidak punya (§4).
**Cara menguji:** tunjuk butirnya — data orisinal, pengukuran sendiri, kutipan ahli bernama, contoh nyata, atau pertanyaan yang belum dijawab kompetitor — dan sebut kompetitor mana yang tidak memilikinya (dari catatan banding §4.2).

**#14 — Uji pengalaman terbukti: YA.**
Klaim pengalaman penulis **ditunjukkan**, bukan hanya diucapkan (§3.3). Bukti yang terlihat: foto proses, tangkapan layar hasil kerja sendiri, pengukuran dengan metode + tanggal, atau kasus bernama yang dapat diperiksa.
**Cara menguji:** tunjuk bukti pengalaman itu di laporan gate. Bila artikel mengklaim pengalaman tetapi tidak menunjukkan satu pun bukti, gagal — klaim tanpa bukti adalah klaim yang bisa ditulis siapa saja.

---

# §3 — E-E-A-T dan Pembuktian Pengalaman / Keahlian

## §3.1 Trust — pusat dari semuanya

Trust = sejauh mana halaman **akurat, jujur, aman, dan dapat diandalkan**. Tanpa trust, E-E-A-T rendah betapa pun berpengalaman/ahli/otoritatif pembuatnya. Bukti trust di artikel:
- Fakta akurat dan konsisten dengan konsensus pakar yang mapan (terutama topik YMYL, §6).
- Tidak ada klaim karangan (§1.3 #15), tidak ada profil palsu (§1.3 #17), tidak ada tanggal palsu (§1.3 #18).
- Transparan soal cara dibuat (§8) dan soal koreksi (§7).
- **Cara menguji:** uji #8 (kejujuran) + uji #10 (bukti) + §5 (akurasi) — ketiganya harus YA.

## §3.2 Who — siapa yang menulis (identitas penulis)

Google: "Is it self-evident to your visitors who authored your content? Do pages carry a byline, where one might be expected? Do bylines lead to further information about the author or authors involved, giving background about them and the areas they write about?"

**Aturan:**
1. Setiap artikel membawa byline nama orang nyata (atau tim editorial bernama) — bukan nama yang tidak mengarah ke siapa pun.
2. Byline mengarah ke **halaman penulis**: bio singkat, latar belakang, bidang yang ditulis, dan cara menghubungi. Halaman penulis dibangun per situs (pemilik: room masing-masing situs).
3. Dilarang mengarang bio, kredensial, atau foto penulis (§1.3 #17). Bila penulis belum punya kredensial di topik itu, tulis batasnya dengan jujur — jangan mengarang.
4. Artikel boleh ditulis oleh satu orang dan **ditinjau oleh** pakar bernama ("Ditinjau oleh …") — tinjauan pakar adalah bukti E-E-A-T yang sah menurut Google ("written or reviewed by an expert").
5. Konflik kepentingan penulis diungkapkan (§9.6 / §3.6 butir 5 di bawah).

**Keputusan (penulis):** keputusan pemilik situs 21 Nov 2026 14:05 berlaku penuh — **artikel Garuda blog yang di-update penulisnya TETAP penulis sebelumnya, tidak diubah ke Admin** (Batch A: 5× Dinda Riko ID 10; Permalink author ID 7; refresh algoritma: Medic + Possum tetap Dinda; 36584 + 26873 tetap Admin). Aturan lama "Admin untuk semua" **tidak berlaku lagi untuk update**. Untuk artikel **baru** yang belum pernah terbit: artikel abadi Garuda memakai byline "Admin" (aturan 14 Nov 2026) — tetapi byline "Admin" wajib mengarah ke halaman penulis yang dengan jujur menjelaskan siapa di baliknya (tim editorial Garuda), tanpa mengarang satu sosok fiktif. Berita harian tetap memakai byline penulis beritanya (mis. zetgifari di Citizen). **Keputusan:** aturan "Admin untuk semua" di dokumen lama yang belum membedakan baru vs update dinyatakan usang; pembedaan di atas yang berlaku.

## §3.3 Experience — pengalaman langsung yang DITUNJUKKAN

Google (15 Desember 2022, saat "Experience" ditambahkan): "Does content also demonstrate that it was produced with some degree of experience, such as with actual use of a product, having actually visited a place or communicating what a person experienced?" — kata kuncinya **demonstrate** (ditunjukkan), bukan sekadar diucapkan.

**Aturan:**
1. Klaim pengalaman harus disertai **bukti yang terlihat** — salah satu atau lebih: (a) foto penulis/situs saat mengerjakan (bukan foto stok); (b) tangkapan layar hasil kerja sendiri (dashboard, pengukuran, struk, riwayat) dengan tanggal; (c) pengukuran sendiri dengan metode + tanggal + sampel ("kami menguji X pada tanggal Y dengan metode Z"); (d) kasus bernama yang dapat diperiksa.
2. Batas klaim ditulis: apa yang **tidak** pernah dicoba/dimiliki/dikunjungi, ditulis terbuka ("Saya tidak punya pengalaman pribadi dengan …").
3. Untuk situs bisnis (Bordir/Sablon/Pusat), bukti pengalaman = fakta bisnis nyata: mesin yang dipakai, bahan, harga dari tabel live, proses pengerjaan, foto asli hasil kerja — ini bukti E-E-A-T terkuat mereka (§11.4).

**Keputusan (slot "saya" — interim):** keputusan pemilik situs 21 Nov 2026 ~14:00 menghapus slot pengalaman "saya" dari keenam draf Batch A **untuk sementara** tetap berlaku. Selama slot "saya" belum dipasok kembali oleh pemilik situs/Dinda, artikel terbit **tanpa** klaim "saya" — dan pembuktian pengalaman **wajib** datang dari bentuk-bentuk di butir 1 di atas. Larangan mengarang pengalaman tetap penuh. Begitu kalimat pengalaman dipasok oleh pemilik situs/Dinda, slot "saya" kembali dipakai (satu klaim di awal, sesuai standar lama) dan keputusan interim ini dicabut.

## §3.4 Expertise dan Authoritativeness

- **Expertise:** tingkat keahlian yang dituntut tergantung topik. Saran yang memengaruhi uang/kesehatan/keselamatan menuntut keahlian tinggi (§6). Untuk topik non-YMYL, pengalaman hidup yang relevan bisa cukup — tetapi harus terlihat dari isi (§3.3).
- **Authoritativeness:** situs menjadi rujukan karena tubuh karyanya, bukan karena mengatakannya. Bukti: artikel-artikel terkait yang saling menguatkan (pilar + klaster), sumber primer yang dikutip, dan — untuk jangka panjang — pihak lain yang merujuk situs ini.
- **Cara menguji:** tiga sumber bukti Google — (1) apa yang dikatakan situs tentang dirinya (About, halaman penulis); (2) apa yang dikatakan pihak lain tentang situs; (3) apa yang terlihat di halaman itu sendiri. Gate memeriksa (1) dan (3) langsung; (2) dicatat bila ada.

## §3.5 Apa yang tidak membuktikan apa-apa

- Menyebut nama sumber tanpa membaca sumbernya.
- Menempel atribusi/kredit ke sumber lain sebagai pengganti usaha orisinal (Google: atribusi tidak menggantikan kebutuhan akan usaha orisinal).
- Jumlah kata, jumlah gambar, atau jumlah tautan — tidak satu pun membuktikan pengalaman atau keahlian.

---

# §4 — Orisinalitas dan Information Gain

## §4.1 Kewajiban (bukan opsi)

Orisinalitas adalah pertanyaan **pertama** dalam self-assessment Google — bukan opsi kelima. Setiap artikel **wajib** memuat minimal **1 (satu) butir information gain** yang nyata, yaitu informasi tambahan di luar apa yang sudah ada di halaman lain tentang topik yang sama. Butir gain yang diakui:
1. **Data orisinal** — survei, pengukuran, benchmark, atau analisis angka sendiri (dengan metode yang terlihat: berapa sampel, kapan, bagaimana dipilih).
2. **Pengalaman langsung** — pengujian, studi kasus, atau foto dari pekerjaan nyata (§3.3).
3. **Kutipan ahli bernama** — wawancara/kutipan dari orang yang benar-benar dihubungi penulis (bukan mengutip kutipan orang lain).
4. **Analisis ahli** — menjelaskan *mengapa*, bukan hanya *apa*; kerangka berjenjang yang menggantikan kesalahpahaman umum.
5. **Detail yang dilewatkan pesaing** — biaya nyata, kasus gagal, kondisi tepi, batas yang persis, atau pertanyaan yang belum dijawab siapa pun.
6. **Sudut yang belum ditulis pesaing** — sudut pandang yang lahir dari konteks pembaca kita.

**Keputusan:** butir gain **wajib dicatat** di catatan keputusan draf (bagian "Nilai tambah artikel ini") sebelum artikel masuk antrean pemasangan — penulis menulisnya, QC memverifikasinya. Artikel tanpa butir gain yang terverifikasi **tidak masuk antrean**.

## §4.2 Metode banding kompetitor (langkah baku sebelum menulis)

Sebelum menulis, penulis **wajib** membaca 10 hasil teratas untuk kata kunci target sebagai pencari, lalu mencatat (di catatan draf, bukan di artikel):
1. Subtopik apa yang dicakup pesaing — dan apa yang mereka lewatkan.
2. Pertanyaan apa yang tidak dijawab pesaing (People Also Ask, forum, komentar pembaca).
3. Data apa yang tidak dimiliki pesaing.
4. Apa butir gain artikel ini (§4.1) — dan kompetitor mana yang tidak memilikinya.

**Keputusan:** langkah ini menjadi **bagian baku penulisan**, bukan pekerjaan ad hoc. Gap analysis Batch A (21 Nov 2026: 6 subagent, 98 butir ekspansi) adalah contoh pelaksanaannya — mulai sekarang tiap artikel definisi/panduan membawa catatan bandingnya sendiri. Untuk artikel budaya/adat, pembandingnya adalah artikel Wikipedia berbahasa Indonesia tentang topik yang sama (keputusan pemilik situs 21 Nov 2026 04:31) — artikel wajib lebih lengkap dan komprehensif dari Wikipedia, lebih banyak sudut dan lebih dalam, bukan sekadar lebih panjang. Untuk Pedia, pembandingnya adalah artikel terbaik mana pun di internet tentang topik itu (keputusan pemilik situs 21 Nov 2026 14:07: "lebih dari yang pernah ada di internet").

## §4.3 Cara mengukur di gate

- **Hitung butir gain:** tiap butir gain diberi nomor di catatan draf; QC memeriksa tiap butir itu benar-benar ada di teks akhir dan benar-benar tidak dimiliki pesaing (cek cepat 2–3 pesaing teratas).
- **Ambang "lebih lengkap":** jumlah subtopik + jumlah sudut + jumlah data orisinal artikel ini harus **lebih banyak** dari pembanding terbaik — bukan sekadar sama. Bila sama, artikel belum memenuhi §4.1.
- **Batas sebaliknya:** ekspansi tanpa henti dilarang — bila semua pertanyaan wajar sudah terjawab dan butir gain sudah ada, artikel dinyatakan cukup (§2 uji #11). Panjang mengikuti kelengkapan, bukan target kata (§9.4).
- **Catatan jujur soal information gain:** paten Google US 11,354,342 B2 (diajukan Oktober 2018, dikabulkan 7 Juni 2022) menjelaskan konsep information gain — tetapi Google **belum mengonfirmasi** pemakaian skor itu di ranking live. Yang resmi adalah panduan helpful content (orisinalitas + "substantial value when compared to other pages in search results"). Standar ini memakai information gain sebagai **logika mutu**, bukan sebagai klaim faktor ranking.

## §4.4 Konten komoditas — yang dilarang

- Artikel yang seluruh isinya bisa dihasilkan AI dari meringkas 10 hasil teratas.
- Artikel yang hanya menyusun ulang satu sumber (§1.3 #14).
- Artikel yang dibuat terutama karena tren, tanpa audiens yang sudah ada yang membutuhkannya.
- Halaman terpisah untuk setiap variasi kueri yang sama (doorway) — pelanggaran kebijakan spam.

---

# §5 — Akurasi, Atribusi, dan Fakta

## §5.1 Hierarki sumber

1. **Primer (diutamakan untuk klaim penting):** dokumen resmi (developers.google.com, pajak.go.id, Kemenkes, dan sejenisnya), data mentah, wawancara langsung, pengukuran sendiri, video yang benar-benar ditonton.
2. **Sekunder (boleh bila primer tidak dapat diakses):** liputan media tepercaya, studi yang dikutip dari sumber aslinya — dengan catatan: bila mengutip studi, rujuk ke studi aslinya, bukan ke ringkasan pihak ketiga.
3. **Tidak boleh sebagai sumber fakta:** blog pihak ketiga tanpa otoritas, konten yang tidak bisa diverifikasi, dan — selalu — output model AI. Output AI adalah draf yang tidak tepercaya, bukan sumber.

## §5.2 Angka, tanggal, dan klaim

- Setiap angka di badan: sumber + tahun (§1.2 #12). Sumber lengkap di Referensi — judul sumber menjadi teks tautan (anchor text); URL mentah yang panjang dilarang ditampilkan sebagai teks (meluber di HP 360px — preseden artikel Penduduk dan Gibran).
- **Korelasi ≠ kausalitas** — ditulis terbuka setiap kali ada risiko pembaca membacanya sebagai sebab-akibat.
- **Klaim kebijakan/update Google:** tanggal + nama kebijakan, Referensi ke developers.google.com.
- **Klarifikasi metrik:** metrik pihak ketiga vs metrik Google dibedakan di tempat pertama disebut.
- **Biaya sebagai aritmetika:** biaya tutorial ditulis sebagai baris hitungan yang bisa diperiksa, bukan angka tunggal tanpa rincian.
- **Judul target Referensi harus cocok dengan anchor** — cek Referensi memverifikasi judul halaman target, bukan hanya HTTP 200 (preseden 35137 re-gate ke-4: anchor Backlinko mengarah ke halaman yang kini berjudul lain).

## §5.3 Kutipan verbatim

- Kutipan langsung memakai tanda kutip dan **harus persis** seperti yang diucapkan/ditulis sumbernya — setiap kata di dalam tanda kutip adalah persis ucapan pembicara. Bila tata bahasa sumber tidak cocok, hapus tanda kutip dan parafrasekan (dengan atribusi).
- Setiap kutipan menyebut **siapa** yang berkata, **kapan**, dan **di mana** (atau di dokumen apa).
- Panjang kutipan wajar: kutip seperlunya untuk membuktikan poin — bukan menempel paragraf panjang dari sumber lain.
- **Video sebagai sumber primer:** yang diucapkan DAN yang terlihat/terdengar di rekaman adalah sumber. Video yang dikutip harus benar-benar ditonton/didengar; masuk Referensi (dengan menit bila relevan). Bila video disematkan, sertakan ringkasan singkat isinya yang ditulis dari video yang benar-benar ditonton — bukan dari judul/deskripsi.

## §5.4 Sumber yang bertentangan

Bila dua sumber tepercaya memberi angka yang berbeda: tampilkan **keduanya** dengan sumber + tahun masing-masing, dan sebut perbedaannya di badan — atau pilih satu dengan alasan yang ditulis. Yang dilarang: memilih angka yang paling menguntungkan diam-diam, atau mencampur dua angka menjadi satu angka baru.

## §5.5 Cara menguji di gate

- **Verifikasi angka:** tiap angka di badan dicek ke sumbernya (sumber + tahun harus cocok; bila sumbernya halaman yang berubah, catat tanggal akses).
- **Verifikasi kutipan:** tiap kutipan dicek ke sumbernya (persis + siapa + kapan + di mana).
- **Verifikasi Referensi:** semua tautan Referensi HTTP 200 (GET, bukan HEAD) + judul target cocok dengan anchor + satu tautan hidup per domain + hanya sumber yang benar-benar dipakai + hanya otoritas tinggi (blog pihak ketiga tidak masuk Referensi).
- **Verifikasi tautan:** ekstrak href **verbatim** dari konten (jangan menulis ulang URL dari tampilan yang terpotong — preseden 36384); cek gambar dengan URL **persis** termasuk sufiks ukuran (preseden 26086).


---

# §6 — YMYL: Kesehatan, Keuangan, Pajak, Hukum, Keselamatan

Topik YMYL (Your Money or Your Life) adalah topik yang bisa berdampak signifikan pada kesehatan, stabilitas finansial, keselamatan, atau kesejahteraan masyarakat. Google memberi "greater weight to strong E-E-A-T" untuk topik ini dan menuntut standar kualitas halaman yang sangat tinggi — karena halaman berkualitas rendah tentang topik ini bisa membahayakan pembaca. **Bagian ini KRITIS bagi kita**: situs PBN kita menerbitkan artikel kesehatan ("Gizi Seimbang dengan Bahan Lokal", "Pemeriksaan Kesehatan Dasar Tahunan") dan pajak ("Lapor SPT Tahunan Coretax").

## §6.1 Tingkat artikel YMYL

| Tingkat | Ciri | Syarat |
|---|---|---|
| **A — Menjelaskan prosedur/fakta** | Menjelaskan cara kerja, langkah, definisi, atau isi panduan resmi (mis. cara lapor SPT, apa saja isi pemeriksaan dasar) | Sumber primer resmi untuk tiap klaim penting (§6.2) + disclaimer (§6.3) |
| **B — Merekomendasikan** | Menyarankan apa yang sebaiknya dilakukan pembaca (pengobatan, investasi, strategi pajak, pilihan hukum) | Semua syarat tingkat A + **tinjauan pakar bernama** (§6.4) |

Artikel yang tidak jelas tingkatnya diperlakukan sebagai tingkat B.

## §6.2 Sumber primer resmi — wajib untuk tiap klaim penting

- Kesehatan: Kemenkes, WHO, jurnal/lembaga medis resmi — bukan blog kesehatan umum.
- Pajak/keuangan: pajak.go.id, OJK, Bank Indonesia, peraturan resmi — bukan blog pajak umum.
- Hukum: peraturan perundang-undangan, situs resmi pemerintah/lembaga.
- Klaim angka YMYL wajib sumber + tahun (§1.2 #12) **dan** tanggal akses dicatat di Referensi.
- **Cara menguji:** tiap klaim penting tingkat A/B harus bisa dilacak ke satu sumber primer; bila sumbernya sekunder, artikel tidak lolos.

## §6.3 Disclaimer — wajib, singkat, jujur

Setiap artikel YMYL membawa disclaimer singkat di tempat yang mudah dilihat (sesudah pembuka atau sebelum bagian rekomendasi):

> "Artikel ini informasi umum, bukan nasihat medis / keuangan / pajak / hukum. Untuk keputusan Anda, konsultasikan ke [dokter / konsultan pajak / penasihat keuangan / pengacara]."

Isi kurung disesuaikan dengan topik. Disclaimer bukan pengganti sumber primer — artikel tanpa sumber primer tetap tidak lolos walau ada disclaimer.

## §6.4 Tinjauan pakar bernama (tingkat B)

- Artikel tingkat B wajib ditinjau oleh pakar bernama dengan keahlian relevan — nama + bidang + (bila ada) kredensial yang dapat diverifikasi tercantum di artikel ("Ditinjau oleh …").
- **Keputusan:** bila belum ada pakar yang bersedia meninjau, artikel tingkat B **tidak terbit sebagai rekomendasi** — diturunkan ke tingkat A (hanya menjelaskan prosedur/fakta resmi + disclaimer), atau ditahan sampai ada peninjau. Tidak ada pengecualian diam-diam.
- Pengalaman langsung **tidak boleh diklaim** bila penulis tidak benar-benar mengunjungi / menggunakan / membeli subjeknya.

## §6.5 Larangan khusus YMYL

- **0 diagnosis** untuk pembaca (tidak ada "gejala Anda berarti …").
- **0 rekomendasi pengobatan / dosis / terapi spesifik** tanpa tinjauan pakar.
- **0 saran investasi / strategi pajak untuk situasi individu** tanpa tinjauan pakar.
- **0 klaim "aman" / "terjamin" / "pasti"** untuk hal yang bergantung pada kondisi individu.
- **0 angka kedaluwarsa**: angka YMYL (tarif, batas, dosis anjuran, jadwal) wajib tahun berjalan atau tahun terakhir yang tersedia — bila sumbernya lebih tua, tulis tahunnya dengan jujur dan sebut bahwa angka itu mungkin sudah berubah.

---

# §7 — Koreksi, Pembaruan, dan Kesegaran

## §7.1 Prinsip: koreksi faktual adalah pelayanan pembaca, bukan pengumuman masalah internal

Aturan pemilik situs 20 Nov 2026 10:51 — "Jangan beritakan masalah kita ke audiens" — **tetap berlaku penuh**. Koreksi ditulis **ringkas dan faktual** (apa yang berubah, dari apa ke apa, berdasarkan sumber apa), tanpa narasi tentang kesalahan internal, tanpa menyalahkan penulis sebelumnya, dan tanpa pelajaran umum yang masih menggugah masalah spesifiknya.

**Keputusan:** benturan antara "koreksi harus terlihat" (praktik editorial) dan "jangan beritakan masalah kita" diselesaikan sebagai berikut — yang terlihat oleh pembaca hanyalah **fakta perubahannya**, bukan cerita di baliknya. Contoh yang benar: "Diperbarui 21 Nov 2026: angka Reddit diperbaiki dari 116,0 juta menjadi 130,3 juta (laporan kuartal Q3 2026)." Contoh yang salah: "Artikel lama ini salah menulis angka karena penulis sebelumnya tidak memeriksa sumbernya."

## §7.2 Catatan koreksi dan pembaruan (format baku)

- **Koreksi faktual yang mengubah kesimpulan atau angka penting:** catatan bertanggal di akhir artikel (sebelum Referensi): "Diperbarui [tanggal]: [apa yang berubah] ([sumber])." Satu baris per perubahan.
- **Perbaikan kecil** (typo, format, tautan rusak yang diganti dengan tautan yang sama isinya): diperbaiki diam-diam, tanpa catatan.
- **Refresh substansial** (isi diperbarui secara bermakna): tanggal terbit disetel ke tanggal pemasangan + catatan "Diperbarui [tanggal]" yang merangkum apa yang berubah.
- **Tanggal tidak berubah** bila isi tidak berubah secara substansial (§1.3 #18).
- **Bagian "Yang salah dari artikel lama ini" tetap dilarang** (§1.3 #19) — catatan koreksi di atas adalah penggantinya yang sah.

## §7.3 Kanal laporan kesalahan

Pembaca dapat melaporkan kesalahan lewat halaman kontak situs. Laporan kesalahan yang masuk diteruskan ke QC dan ditindaklanjuti — bukan dibiarkan menggantung. (Tidak ada formulir koreksi baru yang wajib dibuat; halaman kontak yang sudah ada adalah kanalnya.)

## §7.4 Kesegaran — klasifikasi fakta dan jadwal re-verifikasi

Fakta diklasifikasikan menurut daya tahannya:
- **Abadi:** definisi, konsep, sejarah yang sudah tetap — tidak perlu re-verifikasi berkala.
- **Berumur:** harga, versi tool, kebijakan Google, tarif pajak, statistik tahunan, jadwal — wajib re-verifikasi berkala.

**Keputusan (jadwal re-verifikasi — interim, dapat diubah pemilik situs):**
- Fakta YMYL, harga, dan kebijakan: re-verifikasi tiap **6 bulan**.
- Panduan evergreen: re-verifikasi tiap **12 bulan**.
- Edisi statistik tahunan: **dibekukan** — tahun baru = artikel baru, edisi lama tidak diubah.
- Artikel yang faktanya sudah tidak berlaku: **dipensiunkan atau ditandai** (catatan di atas artikel + tidak lagi dipromosikan), bukan dibiarkan berperingkat dengan fakta usang.
- "Terakhir diperiksa [tanggal]" dicatat di catatan draf/QC dan ditampilkan di artikel saat artikel di-refresh.
- Pertanyaan pemilik situs yang masih terbuka (Keputusan 13: "audit mingguan" vs "hanya artikel baru saja") **tetap menunggu jawaban pemilik situs** — jadwal di atas adalah aturan interim yang diputuskan sendiri, bukan jawaban atas Keputusan 13.

---

# §8 — Transparansi Proses dan AI

## §8.1 Metodologi (How) — bagian baku artikel

Setiap artikel definisi, panduan, dan statistik membawa bagian **Metodologi** (atau "Cara artikel ini dibuat" untuk artikel pendek) yang menjawab, singkat dan jujur:
1. Dari mana datanya / bagaimana fakta dikumpulkan (sumber primer, pengukuran sendiri, wawancara).
2. Kapan data itu dikumpulkan / diukur (tanggal atau rentang tanggal).
3. Bagaimana perbandingan atau perhitungan dilakukan (metode, sampel, alat ukur).
4. Apa batasnya (apa yang tidak dicakup, apa yang belum diverifikasi).

Untuk artikel statistik, Metodologi sudah baku. Untuk panduan/definisi/review, Metodologi ditulis ringkas (3–6 kalimat) — bukan esai.

## §8.2 Pengungkapan penggunaan AI

- Pengungkapan bantuan AI dalam penulisan draf **DILARANG** di artikel (aturan pemilik situs 22 Nov 2026 21:44, larangan §1 #20) — kalimat "Draf awal dibantu AI; ..." tidak boleh muncul di Metodologi maupun bagian lain; audiens tidak perlu tahu isi dapur. Aturan lama yang mewajibkan satu kalimat pengungkapan faktual **dicabut** pada tanggal yang sama (5 artikel live + 15 draf dibersihkan 22 Nov 2026 malam).
- Fakta tetap harus diverifikasi manual (§8.4) — yang dilarang hanya pengungkapannya di artikel, bukan verifikasinya.
- **AI tidak pernah dicantumkan sebagai penulis** (byline). Google: memberi AI byline penulis "is probably not the best way" menjelaskan keterlibatan AI.
- **Output model AI bukan sumber** — tidak pernah masuk Referensi, tidak pernah dijadikan dasar klaim.
- Gambar hasil AI diberi label jujur (§10.4).

## §8.3 Apa yang tidak diungkapkan ke pembaca

- Masalah internal, konflik tim, atau riwayat kesalahan proses — **tidak pernah** ditulis di artikel (aturan 20 Nov 2026 10:51).
- Nama tool internal, nama room, atau alur kerja internal — bukan urusan pembaca.
- Penggunaan AI dalam pembuatan draf **tidak diungkapkan** di artikel (§8.2, larangan §1 #20) — sama seperti masalah internal, bukan urusan pembaca.

## §8.4 Fact-check manual sebelum terbit — wajib bila memakai AI

Model generatif memprediksi urutan kata, bukan mengambil fakta — outputnya bisa mengandung halusinasi. Google: "It is critical to manually factcheck and review all AI-generated content for accuracy and trustworthiness before publishing." Tinjauan ini mencakup judul, meta description, structured data, dan alt text gambar.
**Cara menguji:** gate memeriksa tiap angka dan klaim ke sumbernya (§5.5) — tidak ada klaim yang lolos hanya karena "keluar dari AI".

---

# §9 — Struktur Artikel, Paragraf, dan SEO On-Page

## §9.1 Aturan paragraf (kanonik, tidak berubah)

- **Maks 2 kalimat per paragraf**, target 20–25 kata. Kalimat >25 kata dibelah tanpa mengubah kata/fakta.
- **Satu kalimat tidak boleh terbelah menjadi dua blok `<p>`** — periksa di HTML live, karena checker tidak mendeteksinya.
- **Tidak ada `<br>` antar kalimat di dalam satu paragraf.**
- **Singkatan bertitik di tengah kalimat ditulis tanpa titik** ("Sardono W Kusumo", bukan "Sardono W. Kusumo") — checker membelah kalimat pada ". " dan memicu pelanggaran palsu. Berlaku juga "No.", "Dr.", "dll.".
- **Cara menguji:** jalankan `cek-aturan-paragraf.py` pada draf dan pada URL live — harus LOLOS 0 pelanggaran. Ingat: checker **tidak** memeriksa awalan kalimat (§1.1 #5) dan **tidak** memeriksa kalimat terbelah — keduanya dicek manual.

## §9.2 Struktur dan AI Overview (berlaku semua artikel di semua situs)

- Jawaban langsung di awal (definisi 1–2 kalimat).
- Ringkasan 3–4 butir sesudah pembuka.
- Heading berupa pertanyaan bila wajar; jawaban langsung di bawah tiap heading.
- Data terstruktur: tabel, daftar, FAQ.
- Klaim faktual bersumber; E-E-A-T terlihat; kalimat pendek dan jelas.
- **Subjudul pertanyaan: hanya ~20% dari H2** — sisanya pernyataan. Yang dipertahankan sebagai pertanyaan adalah yang paling relevan (definisi "Apa itu…?" + cara "Bagaimana…?"). H3 FAQ tetap pertanyaan.
- **FAQ:** 5 pertanyaan (Rank Math), jawaban langsung 1–3 kalimat.
- **Referensi:** hanya sumber yang benar-benar dipakai; judul sebagai anchor text; tanpa URL mentah panjang.
- **Judul/tanggal/penulis:** judul mengandung kata kunci; slug tidak diubah saat refresh; tanggal terbit refresh = tanggal pemasangan (kecuali edisi statistik beku); excerpt = meta description; penulis mengikuti §3.2.
- **Draf jangan diawali baris "# Judul"** — konverter mengubahnya menjadi teks literal di atas artikel live. Draf langsung diawali paragraf pembuka.

## §9.3 Tautan internal

- Tautan kontekstual dengan anchor alami adalah bentuk utama.
- **Angka statistik menaut ke artikel statistik kita** bila ada yang relevan — angka statistik (pengguna, jangkauan iklan, pangsa, dsb.) diambil dari artikel statistik kita dengan tautan internal ke artikel itu, bukan dari sumber luar langsung (lihat §1.2 #12).
- **Internal Link Juicer:** penulis sengaja memunculkan frasa kata kunci ILJ secara natural dalam kalimat relevan supaya memicu tautan internal otomatis — **tetapi tidak dipaksakan**: bila frasa tidak masuk natural, jangan dimunculkan. Penulis draf wajib mengecek peta kata kunci → target di konfigurasi ILJ sebelum menulis; gate memeriksa apakah frasa pemicu yang relevan sudah muncul.
- Jangan menaut manual ke artikel glosarium "Apa itu X" atau review tool (ILJ otomatis yang menangani); tautan manual hanya untuk (a) kombinasi per bagian: SATU tautan kontekstual di dalam kalimat badan (di titik rasa penasaran pembaca memuncak, jangkar frasa alami yang menyebut topik tujuan) + SATU baris "Baca juga:" di akhir bagian — tautan kontekstual dan "Baca juga:" SEBAIKNYA mengarah ke halaman relevan yang BERBEDA (keduanya tidak boleh ke artikel yang sama; bila hanya ada satu artikel relevan untuk suatu bagian, pakai SATU saja — kontekstual atau "Baca juga:" — jangan paksakan keduanya ke target yang sama), dan masing-masing HANYA bila lolos uji pembaca (jangan dipaksakan; bagian tanpa pasangan yang layak tetap hanya "Baca juga:" atau tanpa tautan), (b) eksternal/sumber, (c) CTA akhir. Jangan menaut di H2/H3. (Putusan pemilik 5 Des 2026; klarifikasi pemilik 7 Des 2026 ~02:16 — kontekstual dan "Baca juga:" sebaiknya ke halaman berbeda; preseden: Strategi Pemasaran Produk.)
- Setiap artikel baru wajib memuat tautan ke halaman Services (/services/) dengan anchor alami (aturan 6 Nov 2026) — satu paragraf penutup alami + satu anchor bervariasi per artikel. Anchor frasa jasa bordir spesifik → /services/; frasa umum → homepage (aturan 6 Nov 2026 19:06).
- Focus keyword artikel **tidak boleh** diawali "jasa" (aturan 6 Nov 2026 19:04) — keyword "jasa" adalah milik halaman Services.

## §9.4 Panjang artikel — mengikuti jenis, bukan target kata

Google: "No, we don't" punya jumlah kata yang disukai. Panjang mengikuti kelengkapan (§4.3) — bukan sebaliknya.

**Keputusan (batas kata per jenis — acuan, bukan vonis lolos/gagal):**
- **Pedia / definisi komprehensif:** **tanpa batas** (keputusan pemilik situs 21 Nov 2026 14:07 — "lebih dari yang pernah ada di internet"; plafon lama 2.000–3.500 tidak berlaku).
- **Budaya / adat:** **tanpa batas** (keputusan pemilik situs 21 Nov 2026 04:37).
- **Panduan:** acuan 2.500–4.500 kata. Di bawah 1.500 kata tidak boleh tayang sebagai "panduan" — diperpanjang atau dibingkai ulang sebagai artikel pendek.
- **"Apa itu X" (SEO, non-Pedia):** acuan 1.500–2.500 kata.
- **Berita harian:** sepanjang yang dibutuhkan fakta — ringkas diutamakan.
- **Kepadatan data:** ≥3 angka per 100 kata **hanya** untuk evergreen/panduan. Untuk Pedia: minimal 3 angka konkret bersumber per artikel (mutlak, bukan per 100 kata — karena artikel 4.000–6.500 kata tidak mungkin memuat 120+ angka bermakna). Untuk budaya/adat: minimal 1 angka bersumber per bagian besar bila klaimnya membutuhkan. Untuk berita: tidak berlaku (berita melaporkan fakta yang ada).

## §9.5 Ritme kalimat (sinyal, bukan vonis)

Tulisan manusia bervariasi: kalimat 8 kata, lalu pukulan 3 kata, lalu kalimat 31 kata yang berliku. Teks mesin cenderung mengelompok di kisaran panjang yang sama (sering 15–25 kata) dan jatuh ke deret kalimat yang panjangnya hampir sama.
- **Cara menguji (alat bantu audit):** periksa variasi panjang kalimat — bila ada deret **≥5 kalimat berurutan** yang panjangnya hampir sama (selisih ≤2 kata), tandai dan variasikan. Alat ukur lokal (mis. humanizer-lint: burstiness, MATTR, frasa template) boleh dipakai sebagai alat bantu — skornya **bukan** syarat lolos/gagal.
- **Ilustrasi dari riset (bukan ambang):** penulisan ulang ritme semata (isi sama) menaikkan burstiness sebuah paragraf dari CV 0,16 ke 0,78 (DEV, 31 Okt 2026). Angka itu menunjukkan ritme bisa diukur — bukan menetapkan ambang wajib.

## §9.6 Suara per situs (tidak diseragamkan)

Standar ini menyatukan **larangan dan uji**, bukan suara. Suara tetap berbeda per situs:
- **Garuda Website:** konsultan praktisi berbasis data — sapaan "Anda", jawaban langsung di awal tiap bagian, jujur soal batas data, angka selalu dengan sumber + tahun, korelasi ≠ kausalitas, penutup CTA konkret. Tolok ukur rasa: "Panduan Link Building" (28901) dan "Apa itu PBN" (3462) — AHLI, PRAKTISI, KONTEKS, CONTOH.
- **Garuda Citizen:** jurnalis.
- **Bordir / Sablon / Pusat:** praktisi bengkel yang menjual.
- **Bunda Usaha:** ibu praktisi berpengalaman — praktis, hangat, jujur soal sulitnya, sapaan "Bu" di momen kunci.
- **WordPress.com GLOBAL INDO AURA:** pemandu GBP untuk UMKM.
- **Sora (klien):** mengikuti aturan Sora sendiri — tetapi aturan kejujuran dokumen ini (tidak ada angka/kutipan karangan, §1.3 #15) tetap berlaku; bila aturan klien bertentangan dengan kejujuran, konfliknya dieskalasikan ke pemilik situs, bukan diselesaikan diam-diam.

## §9.7 Ritme paragraf — jangan terlalu rapi (gaya khas blog Garuda)

- Paragraf artikel **JANGAN** dibuat seragam/terpola rapi seperti template: variasikan panjang dan ritme antar paragraf — ada yang pendek 1 kalimat, ada yang lebih panjang, kalimat pembuka bervariasi — supaya terasa manusiawi khas Garuda Blog, bukan pola AI yang rapi seragam.
- Aturan maks 2 kalimat/paragraf dan maks 25 kata/kalimat (§9.1) **TETAP** berlaku; variasinya di dalam batas itu.
- Berlaku untuk semua artikel baru + refresh, semua situs.
- **Cara menguji di gate:** bila paragraf-paragraf sebuah artikel tampak seragam (panjang hampir sama semua, struktur sama semua), tandai sebagai temuan dan variasikan. (Putusan pemilik 5 Des 2026 ~23:13.)


---

# §10 — Media Pendukung

Media adalah **bukti, bukan hiasan** — tiap media baru harus menjawab "Bukti apa yang ditunjukkannya?" Satu media, satu bukti: jangan dua media menunjukkan hal yang sama. **Paket media adalah bagian dari "selesai"**: artikel yang medianya belum lengkap tidak boleh dilaporkan selesai tanpa menyebut medianya masih kurang — follow-up media harus punya pemilik dan batas waktu, dan QC menagihnya (temuan pemilik situs 21 Nov 2026, artikel 3242 Halaman Satu).

## §10.1 Aturan global

- **Semua gambar baru WAJIB WebP** di semua situs. Foto/featured/ilustrasi: lossy ~80, target <100KB/berkas (featured 1200×675). Logo/ikon/transparan: WebP LOSSLESS (JPG dilarang untuk logo transparan — JPG tidak bisa transparan). Pengecualian tunggal: gambar postingan GBP wajib JPG (komposer GBP menolak WebP). Gambar baru bukan WebP = gate GAGAL.
- **Media lama dipertahankan** — jangan dihapus tanpa persetujuan pemilik situs. Media lama yang hidup + relevan **dihitung** sebagai bagian paket (hitung per peran, bukan jumlah): kekurangan = paket minimal − peran yang sudah terisi.
- **Verifikasi live dengan URL persis** termasuk sufiks ukuran — varian ukuran bisa 404 walau berkas dasar hidup. Cek gambar harus memakai URL yang dirujuk halaman, bukan file dasarnya.
- **Alt text** = apa yang ditampilkan gambar, bukan tumpukan kata kunci. Caption jujur (sumber + tahun untuk foto/screenshot).

## §10.2 Jenis media

- **Featured:** 1200×675 WebP, sinematik AI, dominan hitam + kuning (Garuda), watermark "GARUDA SEO" kecil kanan bawah, relevan dengan topik, orang = wanita berkuning (bila ada manusia). Foto asli **tidak** dipakai sebagai featured.
  **Keputusan (featured saat update):** keputusan pemilik situs 21 Nov 2026 14:03 berlaku — **setiap artikel yang di-update (rebuild/refresh/de-pattern) WAJIB ganti featured dengan yang baru** sesuai standar. Aturan lama "featured tetap" di dokumen media dinyatakan usang. Pengecualian: Glosarium §4 featured 35524 tetap (sudah sesuai standar secara visual, diperiksa live 21 Nov 2026 14:04).
- **Foto nyata:** foto di dalam artikel WAJIB foto asli dari subjek yang namanya tertulis (sumber di caption). Bila tidak ada foto nyatanya, entri dibiarkan tanpa foto — tidak diganti AI/poster/infografis. Foto AI yang disajikan seolah foto nyata subjek tertentu **dilarang di mana pun**.
- **Screenshot bukti:** diunggah ke Pustaka Media (jangan hotlink); potong ke bukti; alt + caption sumber + tanggal akses. Screenshot sumber sekunder yang disajikan seolah bukti **dilarang**. Bila screenshot resmi tidak bisa diambil (bot check), jangan memaksa — catat "gagal diambil" di draf dan serahkan ke pemilik situs.
- **Infografis:** 900×1200 WebP; teks isi terbaca di HP 360px; tanpa baris sumber di dalam gambar; branding situs di kanan bawah. Model utama: infografis HTML semat (template semat) untuk panduan/penjelas; Penjelajah Data (motion) + 4 infografis statis berdampingan untuk statistik; "Lembar" terang untuk urutan berfoto. **Keputusan (palet):** palet infografis V.1 (teal #26B2D3 + oranye #E96F2C) **dicabut** pemilik situs 15 Nov 2026 ("ganti semua") — V.1 hanya arsip, bukan standar. Aksen tiap situs mengikuti branding-nya (Garuda kuning #FFEB00→#FFD400; Citizen/Bengkulu #FFD400→#F9C100; Bordir teal→lime; Sablon teal→hijau #377A00; Pusat teal→teal terang; Bunda biru→navy; GLOBAL INDO AURA oranye→cokelat; ungu→cyan hanya untuk Sora). Infografis dibuat di Gemini (alat utama; ChatGPT dan PIL hanya cadangan) — khusus infografis.
- **Video/motion:** Penjelajah Data motion — semua teks WAJIB `<div>`/`<span>` (jangan pernah `<p>` di dalam motion: tema memaksa teks `<p>` tampil hitam di atas latar navy). Setiap blok infografis WAJIB dibungkus `<!-- wp:html -->` saat dipasang (tanpa pembungkus, wpautop memutus tab motion). Kotak semat bentuk akhir: kolom kode **satu baris** (textarea rows="1" wrap="off") + tombol pill "Salin kode semat" (aksen brand), **tanpa judul dan tanpa paragraf keterangan**.
  **Keputusan (kotak semat):** bentuk akhir 18 Nov 2026 06:39 yang berlaku. Dokumen/skill lama yang masih memuat bentuk sebelumnya (judul + textarea + tombol, atau kolom multi-baris) dinyatakan usang dan harus diselaraskan.
- **Tabel:** tanpa garis tepi (border: 0), header kuning #FFD400 teks hitam tebal, zebra #F7F7F7/putih, padding 10px 14px, min-width 560px + overflow-x:auto + nowrap; setiap `<table>` **wajib** di dalam `<figure class="wp-block-table">` (gate memeriksa jumlah figure = jumlah tabel); caption jujur.
- **Baris kredit motion Penjelajah Data (baku semua situs):** "[Judul Artikel] oleh [Brand] — data ini bebas dikutip dan disematkan." Dua tautan saja (judul → halaman statistik terkait, brand → homepage).

## §10.3 Paket media per jenis artikel

- **Artikel baru:** featured baru + 2 infografis + 1 tabel + screenshot bukti klaim utama + FAQ 5 + Referensi.
- **Pilar panduan:** featured (baru bila update) + 2 infografis + 1 tabel baru + screenshot bukti klaim utama.
- **Definisi "Apa itu X":** featured + 1 infografis komprehensif + 1 tabel + foto nyata bila subjeknya nyata.
- **Artikel statistik:** 1 featured + 4 infografis statis + 1 motion Penjelajah Data + 5 tabel + 5 FAQ + Metodologi + Referensi + screenshot bukti.
- **Artikel budaya/adat:** 2 motion Remotion bertab CSS (1 penjelajah konsep/anatomi + 1 garis waktu, masing-masing + kotak semat) + 1 infografis statis "dalam Angka" (6 kartu, tanpa kotak semat). Model: Keris (21 Nov 2026).
- **Review tools:** screenshot harga + fitur resmi per tool + tabel perbandingan + 1 infografis langkah.
- **Skala paket menurut panjang/kompleksitas:** <1.000 kata = minimal 1 media pembukti klaim utama; 1.000–2.500 kata = infografis peringkas + tabel (bila membandingkan) + screenshot bukti klaim utama; >2.500 kata = infografis + tabel + screenshot + foto nyata bila subjeknya nyata, disebar satu media per bagian besar. Batas atas: satu media, satu bukti — jangan duplikasi peran.

## §10.4 Label ilustrasi AI — kejujuran visual

**Keputusan:** setiap gambar hasil AI yang tampil di artikel diberi label jujur yang terlihat pembaca — featured sinematik AI membawa caption/credit **"Ilustrasi AI"** (atau catatan setara di kredit media artikel). Foto nyata dan screenshot tidak diberi label ini. Alasan: featured sinematik dirancang fotorealistis dan bisa dibaca sebagai foto nyata oleh pembaca yang tidak tahu — label adalah kejujuran, bukan penghapusan AI. Keputusan ini baru dan dapat dibatalkan pemilik situs.

## §10.5 Cara menguji di gate

- Semua gambar HTTP 200 di URL persis (termasuk sufiks ukuran); jumlah media live = jumlah di draf; alt terisi; infografis tanpa baris sumber + terbaca di 360px; tabel ber-caption + scroll di figure; featured 1200×675 + watermark; tanpa hotlink; media lama dipertahankan masih hidup; motion: uji klik tab di halaman publik + 0 `<p>` + 0 `<br />` di dalam motion + isi textarea identik dengan sumber.

---

# §11 — Cakupan per Jenis Konten

| Jenis konten | Aturan yang berlaku | Pengecualian |
|---|---|---|
| **Artikel definisi / Pedia** | Semua (§0–§10, §12); tanpa batas kata (§9.4); banding kompetitor wajib (§4.2); motion Penjelajah Data per istilah inti | Pembuka definisi fungsional **tidak** berlaku — pembuka Pedia harus unik, bukan "X adalah…" |
| **Panduan / tutorial** | Semua; acuan 2.500–4.500 kata; langkah berurutan sampai selesai; biaya sebagai aritmetika; alat bantu langsung pakai (checklist/langkah/template) minimal 1 | — |
| **Artikel budaya / adat** | Semua; tanpa batas kata; wajib lebih lengkap dari Wikipedia Indonesia (§4.2); paket media §10.3 budaya | — |
| **Artikel statistik** | Semua + **format baku §11.1** + paket statistik §10.3; edisi tahunan dibekukan; sumber via Referensi (news kita, §11.1); screenshot + foto nyata wajib | Tanggal terbit tidak disetel ke hari pemasangan (edisi beku) |
| **Berita harian (Citizen)** | §0, §1 (larangan mengarang, judul jujur, angka bersumber), §5 (akurasi/atribusi), §6 bila YMYL, §7.2 (koreksi), §10.1 (WebP, media lama dipertahankan) | **Tidak** di-refresh (berita tidak diperbarui); uji manusiawi §2 tidak diterapkan penuh — berita dinilai dari akurasi + kecepatan yang wajar, bukan dari "suara"; standar keunikan tidak berlaku untuk berita harian |
| **Artikel situs bisnis (Bordir/Sablon/Pusat)** | Semua larangan §1 dan uji §2 berlaku — dengan suara praktisi bengkel yang menjual (§9.6). Bukti pengalaman = fakta bisnis nyata: mesin, bahan, harga dari tabel live, proses pengerjaan, foto asli hasil kerja (§3.3 butir 3) | — |
| **Halaman layanan / komersial (/services/, /backlink/, dan sejenisnya)** | §0 (kejujuran), §1.3 #15 (tidak ada klaim karangan), §5 (akurasi), §6 bila YMYL; isi halaman **wajib** konsisten dengan posisi layanan yang dinyatakan di artikel-artikel situs | Bukan artikel — tidak memakai struktur §9.2 (Ringkasan/FAQ) dan tidak masuk gate artikel; perbaikannya mengikuti keputusan pemilik situs |
| **Opini** | — | **Dikecualikan dari gate QC** (keputusan pemilik situs 14 Nov 2026). Aturan opini sendiri: gaya Dahlan Iskan, ~700–1.000 kata, tautan hanya di Referensi akhir, penulis "Redaksional", tiap opini baru selalu mendapat featured sinematik baru tanpa diminta, tidak ada dua opini berbagi tanggal terbit |
| **Sora (klien)** | Aturan Sora sendiri; **tetapi** larangan mengarang (§1.3 #15) dan kejujuran angka (§1.2 #12) tetap berlaku | Bila aturan klien bertentangan dengan kejujuran, konflik dieskalasikan ke pemilik situs (§9.6) |
| **Postingan GBP** | Gambar wajib JPG (pengecualian WebP); teks singkat sesuai format GBP | Bukan artikel — tidak masuk gate artikel |

## §11.1 Format baku artikel statistik (standar baru, 23 Nov 2026)

**Keputusan pemilik situs 23 Nov 2026: format ini adalah format baku untuk SELURUH artikel statistik di SEMUA situs** (Garuda, Citizen, Bunda Usaha, Blogspot, PBN, dan situs lainnya). Artikel statistik baru wajib mengikutinya; artikel statistik lama yang di-refresh mengikutinya bila datanya memungkinkan.

### §11.1.1 Struktur artikel statistik

- Jawaban langsung di awal; Ringkasan 3–4 butir sesudah pembuka; H2 sebagian besar pernyataan; 5 tabel data (dari sumber terverifikasi — inilah yang nanti divisualisasikan motion + infografis); 5 FAQ (jawaban 1–3 kalimat); Metodologi 3–6 kalimat (§8.1: dari mana data, kapan dikumpulkan, bagaimana dicek, apa batasnya); Referensi hanya sumber yang benar-benar dipakai, judul sebagai anchor text, tanpa URL mentah panjang.
- Setiap angka di badan membawa sumber + tahun di kalimat yang sama/sebelumnya (§1.2 #12). Korelasi ≠ kausalitas. Yang tidak diketahui ditulis tidak diketahui.
- Paket media: §10.3 (1 featured + 4 infografis statis + 1 motion Penjelajah Data + 5 tabel + 5 FAQ + Metodologi + Referensi + screenshot bukti).
- Edisi tahunan dibekukan (§7.4): tahun baru = artikel baru, edisi lama tidak diubah.

### §11.1.2 Cluster news — sumber statistik adalah news itu sendiri

- Setiap artikel statistik punya cluster berupa artikel NEWS, 3–5 news per statistik. Masing-masing news membahas satu angka/topik kunci dari statistik, dengan angka yang **sama persis** dengan angka di artikel statistik.
- **Rantai kutipan:** data primer → news kita → statistik kita. Referensi artikel statistik mengutip artikel NEWS kita sendiri sebagai sumbernya. Di dalam tiap artikel news, sumber data primernya (BPS, Kemenkes, DJP, JNTO, IFPI, dan sejenisnya) disebutkan dengan jelas di badan + tanggal akses. Pola ini terbukti di Garuda Citizen (eksperimen Pengangguran: 2 artikel news lolos gate, lalu statistik mengutip news-nya).
- News ditulis sebagai berita (judul berita, tanggal peristiwa/data yang jelas, sumber primer disebut di badan), dalam bahasa situs yang sama. Standar penulisan yang sama berlaku untuk news (paragraf, awalan, larangan §1, "dibantu AI" 0×, checker LOLOS 0).
- **Urutan kerja:** draf statistik dulu (tetapkan angka-angkanya) → draf news cluster yang angkanya sama persis → finalisasi Referensi statistik agar mengutip news-nya. Angka di news dan di statistik HARUS sama persis — bila ada selisih, perbaiki sampai sama.
- Bila data satu topik terlalu tipis untuk statistik + news-nya, topik itu tidak dipaksakan — laporkan tidak layak, bukan draf lemah.

### §11.1.3 Patokan kualitas: lebih lengkap dari apa pun yang pernah ada

- Setiap artikel statistik harus **lebih komprehensif, lengkap, dan tuntas dari artikel mana pun yang pernah ada di internet tentang topik itu**.
- Riset pesaing diperdalam (§4.2): baca 10 hasil teratas, katalogkan persis apa yang dicakup dan apa yang dilewatkan masing-masing; draf kita mencakup semua yang benar dari mereka DITAMBAH semua yang mereka lewatkan. Perbandingan ini dicatat di catatan draf.
- Cakupan: lebih banyak tabel data, tren multi-tahun (bukan satu tahun saja), rincian per wilayah/segmen/kelompok — selama datanya nyata dan terverifikasi.
- Panjang mengikuti kelengkapan (§9.4): acuan 2.000–3.500 kata adalah batas bawah, bukan batas atas — tanpa pengisi; setiap paragraf membawa data, keputusan, atau jawaban.
- Bila satu sub-topik tidak punya data, tulis jujur bahwa datanya tidak tersedia — jangan diam-diam dilewati, jangan dikarang.
- Sebelum diserahkan, periksa ulang: adakah pertanyaan penting tentang topik ini yang belum dijawab draf? Bila ada, lengkapi (uji tuntas §2.3).

**Keputusan:** larangan §1 dan uji §2 berlaku penuh untuk artikel situs bisnis (Bordir/Sablon/Pusat) dengan suara praktisi bengkel yang menjual; bukti pengalaman mereka adalah fakta bisnis nyata (§3.3 butir 3). Pernyataan standar lama bahwa perangkat anti-AI khusus situs bisnis "belum ditulis" dinyatakan selesai oleh dokumen ini.

**Keputusan (halaman /backlink/):** halaman /backlink/ diketahui tidak sepenuhnya mencerminkan posisi layanan (menjual PBN/piramid/garansi halaman 1, klaim "100% Terindeks", otoritas BBC/TheGuardian — bertentangan dengan artikel Garuda sendiri). Perbaikan bahasanya **tetap ditunda** sesuai perintah pemilik situs 20 Nov 2026 ("Nanti dulu..") — standar ini tidak membatalkannya. Yang diputuskan di sini: **mulai sekarang**, halaman layanan baru atau yang di-refresh wajib konsisten dengan posisi layanan yang dinyatakan di artikel (§11 baris halaman layanan), dan ketidakkonsistenan yang ditemukan dicatat sebagai temuan — bukan dibiarkan tanpa jejak.

**Keputusan (komentar/UGC):** komentar spam (tautan judi dan sejenisnya) **dihapus** — pemilik: room situs yang bersangkutan, diperiksa dalam pemeriksaan situs berkala. Koreksi faktual dari pembaca diteruskan ke QC dan ditindaklanjuti (§7.3). Tidak ada pra-moderasi wajib. Komentar spam yang ditemukan di bawah artikel 3746 dan 26086 (2020) wajib dihapus sebagai penerapan pertama aturan ini.

---

# §12 — Checklist Gate QC (Per Artikel)

Gate pra-terbit QC (keputusan pemilik situs 13 Nov 2026 19:01, berlaku semua situs): **tidak ada artikel boleh dilaporkan "selesai + terverifikasi" sebelum halaman LIVE-nya diperiksa.** Checker draf BUKAN bukti live. Bila gagal, perbaiki dulu, baru laporkan selesai. Format opini dikecualikan.

## §12.1 Gerbang (gagal bila 1 butir tidak lolos)

- [ ] **Paragraf live:** tiap paragraf blok `<p>` terpisah, 0 kalimat menempel, 0 kalimat terbelah antar blok, 0 `<br>` antar kalimat — diperiksa di HTML live, bukan draf.
- [ ] **Checker paragraf:** LOLOS 0 pelanggaran (draf + URL live).
- [ ] **Awalan (§1.1 #5):** prosa maks 2×, daftar maks 3× — dihitung manual dari **teks akhir**; hitung ulang sesudah tiap perbaikan.
- [ ] **Larangan §1:** #1–#20 semua 0 (atau di ambang yang diizinkan: #5 maks 2×/3×).
- [ ] **Uji §2:** 14 uji dijawab YA/TIDAK dengan satu kalimat bukti tiap-tiapnya; yang wajib YA: #3, #6, #7, #8, #9, #10, #11, #12, #13, #14; yang wajib TIDAK: #1, #2, #4, #5.
- [ ] **Information gain (§4):** minimal 1 butir gain terverifikasi ada di teks akhir + dicatat di catatan draf.
- [ ] **Angka (§1.2 #12):** tiap angka di badan punya sumber + tahun; tiap angka penting terverifikasi ke sumbernya.
- [ ] **Kutipan (§5.3):** tiap kutipan persis + siapa + kapan + di mana; terverifikasi ke sumbernya.
- [ ] **Referensi:** semua tautan HTTP 200 (GET) + judul target cocok dengan anchor + satu tautan per domain + hanya sumber yang benar-benar dipakai.
- [ ] **Statistik (§11.1):** angka di news cluster sama persis dengan angka di artikel statistik; Referensi statistik mengutip news kita (bukan langsung sumber primer); sumber primer disebut di dalam tiap news + tanggal akses.
- [ ] **Judul (§1.3 #16):** janji judul terpenuhi di isi; angka dan tahun di judul cocok dengan isi.
- [ ] **Gambar live:** semua gambar HTTP 200 di URL persis (termasuk sufiks ukuran); jumlah media live = jumlah di draf; alt terisi; featured 1200×675 WebP + watermark (atau pengecualian tercatat).
- [ ] **Tautan live:** semua tautan internal dan eksternal di badan HTTP 200 (GET, bukan HEAD).
- [ ] **Tanggal dan judul live benar** (tanggal terbit = tanggal pemasangan untuk evergreen; edisi statistik beku dikecualikan; tanggal tidak berubah tanpa pembaruan substansial).
- [ ] **Tabel:** tiap `<table>` di dalam `<figure class="wp-block-table">` (jumlah figure = jumlah tabel).
- [ ] **YMYL (§6):** bila topik YMYL — sumber primer resmi tiap klaim penting + disclaimer + (tingkat B) tinjauan pakar bernama.
- [ ] **Schema (ringan):** FAQ schema cocok dengan FAQ yang tampil; Article schema (datePublished/dateModified/author) cocok dengan yang tampil; tidak ada blok JSON-LD basi/bertentangan. **Keputusan:** pemeriksaan schema menjadi butir gate baku — temuan lapangan 26086 (JSON-LD basi) dan 3242 (blok JSON-LD kedua bertanggal 2019) membuktikan schema basi lolos gate teks bila tidak diperiksa.
- [ ] **Media lengkap (§10):** paket media per jenis artikel terpenuhi — bila belum, artikel **tidak** dilaporkan selesai tanpa menyebut medianya masih kurang (dengan pemilik + batas waktu follow-up).
- [ ] **Koreksi/pembaruan (§7):** bila ada koreksi faktual, catatan bertanggal sudah ditulis; bila refresh, tanggal + catatan pembaruan sudah benar.

## §12.2 Sinyal pendukung (dicatat, bukan vonis)

- [ ] **Skor detektor AI** (GPTZero/Pangram/bebas): dicatat bila dijalankan — **tidak pernah** menjadi syarat lolos/gagal (§0.3).
- [ ] **Ritme kalimat (§9.5):** tidak ada deret ≥5 kalimat berurutan dengan panjang hampir sama; bila ada, tandai dan variasikan.
- [ ] **Penilaian pemilik situs di HP:** uji terakhir tiap artikel — bila pemilik menilai "belum terasa manusia", standar direvisi dan artikel diperbaiki.

## §12.3 Cara memeriksa (pelajaran lapangan yang wajib diingat pemeriksa)

1. **Periksa TEKS, bukan instruksi.** Penggantian yang hanya tertulis di blok Edit = belum diperbaiki (preseden Forum Posting Edit 19). Draf adalah sumber instalasi final.
2. **Jangan percaya klaim verifikasi mandiri room** soal awalan — hitung sendiri dari teks akhir (preseden Batch A re-check #1: klaim "maks 2×" salah di 4 dari 6 draf).
3. **Ekstrak href verbatim** dari konten (regex `href="([^"]+)"`) — jangan menulis ulang URL dari tampilan yang terpotong (preseden 36384).
4. **Bila REST dan halaman live berbeda, halaman live yang berlaku** (preseden 35137 re-gate ke-2: REST mengembalikan konten basi).
5. **Sebelum menyimpulkan bagian kosong, strip tag dulu** dan cocokkan jumlah `<p>` (preseden 29760: H2 terbungkus `<strong>` membutakan regex).
6. **Bila room menyebut frasa tertentu, cari frasa itu langsung** di teks yang sudah di-strip (hitung + konteks) — jangan mengandalkan cuplikan paragraf yang terpotong (preseden 33227, 3242, 37852).
7. **Perbandingan teks memakai multiset kalimat (Counter)** sebagai penentu bila ada kalimat berulang — bukan SequenceMatcher (preseden 18 Nov).
8. **Tugas instal ditulis dari berkas draf yang dibaca ulang** — jangan pernah dari ringkasan atau ingatan (preseden 35804, 34906, Wayang Kulit, Nasi Tumpeng).
9. **Eksternal 403/000 via curl sering kali bot protection** — bukan bukti halaman mati; verifikasi via browser atau pencarian sebelum menyimpulkan.

---

## §12.4 — Panduan Ejaan dan Format (pelengkap)

**Keputusan:** acuan ejaan adalah **KBBI dan EYD**. Format baku:
- **Desimal:** koma — "27,6%" (bukan "27.6%").
- **Ribuan:** titik — "Rp950.000", "21.900" (bukan "21,900").
- **Mata uang:** "Rp" tanpa spasi sebelum angka ("Rp950.000"); "US$" diikuti angka dengan desimal koma ("US$361,44").
- **Tanggal:** "21 November 2026" di badan artikel; "21 Nov 2026" boleh di caption/konteks ringkas.
- **Istilah:** utamakan istilah Indonesia ("kata kunci", "tautan", "mesin pencari") pada pemakaian pertama; istilah Inggris boleh dalam kurung bila perlu; setelah itu konsisten.
- **Singkatan/akronim:** kembangkan pada pemakaian pertama ("Search Engine Optimization (SEO)").
- **Elipsis:** "…" (satu karakter) di badan artikel — bukan ".." atau "...".
- **Typo khas** yang sudah dicatat di checklist QC lama ("Tehnik", "Efesien", "streategi", "pinalty", "nihce") tetap 0.

---

# Lampiran A — Sumber Acuan

## A.1 Panduan resmi Google

| # | Dokumen | URL | Tanggal |
|---|---|---|---|
| G1 | Creating Helpful, Reliable, People-First Content (Search Central) | https://developers.google.com/search/docs/fundamentals/creating-helpful-content | Isi diverifikasi 21 Nov 2026 |
| G2 | Google Search's guidance about AI-generated content (Search Central Blog) | https://developers.google.com/search/blog/2023/02/google-search-and-ai-content | 8 Februari 2023 |
| G3 | Guidance on Generative AI Content on Your Website (Search Central) | https://developers.google.com/search/docs/fundamentals/using-gen-ai-content | Diperbarui 1 Oktober 2026 (menurut beberapa pembacaan independen) |
| G4 | Spam Policies for Google Web Search (Search Central) | https://developers.google.com/search/docs/essentials/spam-policies | Diperbarui 28 Agustus 2026 (menurut beberapa pembacaan independen) |
| G5 | What web creators should know about our March 2024 core update and new spam policies (Search Central Blog) | https://developers.google.com/search/blog/2024/03/core-update-spam-policies | 5 Maret 2024 |
| G6 | Search Quality Evaluator Guidelines (PDF) | https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf | Edisi 11 September 2025 |
| G7 | Our latest update to the quality rater guidelines: E-A-T gets an extra E for Experience (Search Central Blog) | https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t | 15 Desember 2022 |
| G8 | Guide to Optimizing for Generative AI Features on Google Search (Search Central) | https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | Diperbarui 10 Juli 2026 |

## A.2 Tulisan manusiawi, detektor AI, dan standar editorial

| # | Dokumen | URL | Tanggal |
|---|---|---|---|
| M1 | Human Writing Principles (dokumen GitHub) | https://github.com/ehsankolivand/job-hunter/blob/HEAD/research/job-hunt/human_writing.md | Terverifikasi 27 Jun 2026 |
| M2 | Why AI Detectors Flag Your Writing (DEV) | https://dev.to/yanstd888/why-ai-detectors-flag-your-writing-and-how-to-actually-fix-it-not-bypass-it-1co5 | 31 Okt 2026 |
| M3 | The 'Burstiness' Factor (CheckAndCalc) | https://checkandcalc.com/the-burstiness-factor-how-variation-in-sentence-length-beats-ai-detectors.html | — |
| M4 | How AI Detection Actually Works (and Fails) — CASRAI | https://casrai.org/guides/how-ai-detection-actually-works | Terverifikasi 16 Agu 2026 |
| M5 | Liang dkk., "GPT detectors are biased against non-native English writers", Patterns 4(7) | https://arxiv.org/html/2304.02819v3 | 10/14 Jul 2023 |
| M6 | OpenAI shuts down AI classifier — TechCrunch | https://techcrunch.com/2023/07/25/openai-scuttles-ai-written-text-detector-over-low-rate-of-accuracy/ | 25 Jul 2023 |
| M7 | NYT, Ethical Journalism (pedoman integritas) | https://geoff.greer.fm/archive/Ethical Journalism - The New York Times (2020-06-23 1_48_23 PM).html | 7 Mei 1999; diperbarui 25 Sep 2008 |
| M8 | GNM Editorial Code of Practice and Guidance | https://sup1f1bqpgvrl3flr1rlhqrlf0.vcsolaris.top/2023/07/27/GNM_editorial_code_of_practice_and_guidance_2023.pdf | Diamandemen Jul 2023 |
| M9 | BBC Editorial Guidelines (extracts) | https://vrahlcekrooyfpxw.majjvcq1kz1m.online/___bbc_co_uk/___subd-646f776e6c6f616473/bbctrust/assets/files/pdf/review_report_research/impartiality_21century/f_editorial_guidelines_extracts.pdf | — |
| M10 | SPJ Code of Ethics | https://www.spj.org/spj-code-of-ethics/ | Revisi 4 Okt 2026 |
| M11 | What Is Information Gain in SEO? (Ahrefs) | https://ahrefs.com/blog/information-gain/ | Diterbitkan 20 Agu 2026; diperbarui 28 Okt 2026 |
| M12 | What Is Information Gain in SEO (Semrush) | https://www.semrush.com/blog/information-gain/ | — |
| M13 | Information Gain — PromptWatch Glossary | https://promptwatch.com/glossary/information-gain | — |
| M14 | How to Create Research-Based Content That Ranks (Vincent Goh) | https://vincentgoh.com/research-based-content/ | — |
| M15 | How to Build a Content Moat (InstantPress) | https://www.instantpress.co/blog/how-to-create-a-content-moat | — |

**Catatan kehati-hatian (dari laporan riset):** paten Google US 11,354,342 B2 (diajukan Oktober 2018, dikabulkan 7 Juni 2022) menjelaskan konsep information gain — Google **belum mengonfirmasi** pemakaiannya di ranking live; standar ini memakainya sebagai logika mutu, bukan klaim faktor ranking. Klaim satu vendor soal information gain sebagai "sinyal dominan" (Digital Applied, 18 Apr 2026) bertentangan dengan Ahrefs/Semrush dan **tidak** dipakai di standar ini. Angka-angka 2026 dari sumber sekunder (Averi.ai, Digital Applied, Semrush 2026, Content Marketing Institute 2026) dikutip melalui perantara dan **tidak** dijadikan aturan — bila dikutip di artikel, verifikasi dulu ke sumber primernya. Daftar kata penanda AI bersifat historis (era 2023–2024) dan **bukan** aturan permanen. AP Stylebook dan Chicago Manual of Style tidak berhasil dibaca langsung dalam riset ini — prinsip akurasi/atribusinya tercakup melalui NYT, Guardian, BBC, dan SPJ.

## A.3 Dokumen kita sendiri (bahan baku internal)

| # | Dokumen | Status |
|---|---|---|
| K1 | `~/workspace/konsep-standar-penulisan-manusiawi.md` | FINAL 16 Nov 2026 (8 larangan §2.2 + 5 larangan nilai §3.2 + 11 uji) |
| K2 | `~/workspace/garuda-blog/standar-artikel-seo-link-building.md` | FINAL/dikunci 14 Nov 2026 22:59 (detail genre SEO/link building Garuda) |
| K3 | `~/workspace/garuda-blog/standar-media-pendukung.md` | FINAL 14 Nov 2026; diperluas 16 Nov; direvisi 20 Nov 2026 |
| K4 | `~/workspace/goals/divisi-pemantau-kualitas/files/strategi-konsep-qc-anti-ai.md` | Disetujui 14 Nov 2026 (standar pemeriksaan QC) |
| K5 | `~/AGENTS.md` | Pelajaran lapangan (gate, verifikasi live, media, Referensi, penulis/tanggal) |
| K6 | Laporan riset penyusunan standar ini: `~/workspace/tmp-verif/standar-riset-google.md`, `~/workspace/tmp-verif/standar-riset-manusiawi.md`, `~/workspace/tmp-verif/standar-riset-kita.md` | 21 Nov 2026 |

---

# Lampiran B — Daftar Keputusan (ringkas, untuk dibatalkan pemilik situs)

Semua keputusan di bawah ini ditandai "Keputusan:" di badan dokumen. Daftar ini hanya ringkasannya.

| # | Keputusan | Lokasi |
|---|---|---|
| 1 | Dokumen ini sumber kebenaran tunggal; dokumen lama berlaku sepanjang tidak bertentangan | Pembuka |
| 2 | Skor detektor AI hanya sinyal pendukung, tidak pernah syarat lolos/gagal | §0.3 |
| 3 | Pengecualian pembuka definisi fungsional hanya untuk genre SEO/link building Garuda | §1.1 #1 |
| 4 | Atribusi singkat (nama + tahun) di badan untuk angka/fakta; detail lengkap hanya di Referensi; sumber tidak dipromosikan di intro/caption/Metodologi | §1.2 #12 |
| 5 | Penulis update = tetap penulis sebelumnya (21 Nov 2026); artikel baru Garuda = "Admin" dengan halaman penulis yang jujur | §3.2 |
| 6 | Slot "saya" dihapus sementara (interim); pembuktian pengalaman wajib dari bukti terlihat sampai kalimat dipasok | §3.3 |
| 7 | Featured update = WAJIB ganti (21 Nov 2026); pengecualian Glosarium 35524 | §10.2 |
| 8 | Palet infografis V.1 dicabut; aksen per situs mengikuti branding | §10.2 |
| 9 | Kotak semat bentuk akhir: satu baris + tombol pill, tanpa judul/keterangan | §10.2 |
| 10 | Bagian "Yang salah dari artikel lama ini" dilarang di semua artikel dan dokumen turunan | §1.3 #19 |
| 11 | Batas kata per jenis: Pedia/budaya tanpa batas; panduan acuan 2.500–4.500; "Apa itu X" acuan 1.500–2.500; kepadatan data ≥3/100 kata hanya evergreen/panduan | §9.4 |
| 12 | Butir information gain wajib dicatat di catatan draf sebelum antrean pemasangan | §4.1 |
| 13 | Banding kompetitor (10 hasil teratas) menjadi langkah baku sebelum menulis | §4.2 |
| 14 | Uji "mengapa" (people-first) menjadi uji gate; kuota tidak mengalahkan kualitas | §2.4 #12 |
| 15 | Koreksi faktual ditulis ringkas + bertanggal; "jangan beritakan masalah kita" tetap berlaku — yang terlihat hanya fakta perubahannya | §7.1–§7.2 |
| 16 | Jadwal re-verifikasi interim: YMYL/harga/kebijakan 6 bulan; panduan 12 bulan; statistik beku; Keputusan 13 tetap menunggu pemilik situs | §7.4 |
| 17 | YMYL tingkat B tanpa peninjau pakar tidak terbit sebagai rekomendasi (turun ke tingkat A atau ditahan) | §6.4 |
| 18 | Featured sinematik AI wajib label "Ilustrasi AI" yang terlihat pembaca | §10.4 |
| 19 | Schema (FAQ + Article) masuk gate sebagai butir ringan | §12.1 |
| 20 | Komentar spam dihapus (pemilik: room situs); spam 3746/26086 wajib dihapus sebagai penerapan pertama | §11 |
| 21 | Halaman /backlink/: perbaikan bahasa tetap ditunda (20 Nov 2026); halaman layanan baru/di-refresh wajib konsisten dengan posisi layanan | §11 |
| 22 | Panduan ejaan/format: KBBI/EYD; desimal koma; ribuan titik; "Rp" tanpa spasi; tanggal "21 November 2026" di badan; istilah Indonesia diutamakan; elipsis "…" | §12.4 |
| 23 | Standar ini berlaku untuk situs bisnis (Bordir/Sablon/Pusat) dengan bukti pengalaman berupa fakta bisnis nyata | §3.3, §11 |
| 24 | Pembuka artikel tidak boleh terpola — metode baku adaptasi dari SATU artikel luar yang berbeda tiap artikel; satu gaya pembuka apa pun (storytelling, definisi, pertanyaan, data, kontras, pernyataan masalah) dilarang jadi template baku lintas artikel; berlaku SEMUA artikel di SEMUA situs termasuk PBN (putusan pemilik 5 Des 2026; preseden: 6 artikel kluster Peluang Usaha Garuda semuanya storytelling) | §1.1 #2 |
| 25 | Angka statistik wajib diambil dari artikel statistik kita bila ada yang relevan, dengan internal link ke artikel statistik itu — bukan menukil sumber luar langsung; bila tidak ada artikel statistik relevan, sumber luar terverifikasi tetap dipakai (nama + tahun) (putusan pemilik 5 Des 2026; preseden: pembuka Editing Video diperbaiki jadi menukil Statistik Media Sosial 2026 kita) | §1.2 #12, §9.3 |

---

*Dokumen selesai disusun 21 November 2026. Berlaku mulai disahkan pemilik situs; semua keputusan bertanda "Keputusan:" dapat dibatalkan pemilik situs kapan saja. Penilaian pemilik situs di HP tetap uji terakhir untuk tiap artikel.*
