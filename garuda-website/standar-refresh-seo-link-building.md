# Standar Update, Upgrade & Refresh Artikel — Garuda Website

> Standar final — 13 Nov 2026. Disusun dari pilot project "Apa itu Backlink"
> (post 46474) yang sudah live dan terverifikasi, ditambah seluruh aturan
> yang disetujui pemilik situs selama pengerjaan franchise Batch 1 & 2 dan
> audit SEO/link building. Berlaku untuk SEMUA artikel blog Garuda Website
> (garuda.website/blog/). Satu dokumen ini menggantikan catatan-catatan
> terpisah sebelumnya.

## 1. Prinsip dasar

- **Update / upgrade / refresh, BUKAN tulis ulang total.** Artikel lama
  diperbaiki dan ditambah nilainya, bukan diganti dengan artikel baru.
- Gaya tulisan lama TIDAK diubah (perintah user 11 Nov 2026 17:24).
- **GAYA BAHASA KHAS GARUDA — jangan hilang (pengingat user 13 Nov 2026 16:53).** Ciri-cirinya, berlaku untuk refresh maupun artikel baru: sapaan "Anda" (bukan "kamu"); jawaban/defini langsung di awal bagian, satu-dua kalimat, lalu penjelasan; jujur soal keterbatasan ("Jawaban jujurnya: ya, ... tetapi angkanya perlu dibaca dengan hati-hati", "satu studi, satu negara, satu bulan"); praktis dan to-the-point, tanpa basa-basi; angka selalu disertai sumber + tahun; korelasi dibedakan dari sebab-akibat; penutup berupa ajakan bertindak yang konkret, bukan kesimpulan normatif.
- Judul dan slug TIDAK berubah. Tanggal terbit DI-UPDATE ke tanggal terbaru
  saat pemasangan (perintah user 12 Nov 2026 17:58).
- Satu artikel dipasang dalam satu waktu, satu editor WP per situs.
  Produksi (draf + media) boleh paralel; pemasangan tidak.

## 2. Menambah nilai — apa yang harus bertambah di tiap artikel

Setiap refresh WAJIB menambah nilai nyata, bukan sekadar mengganti tanggal.
Nilai tambah yang dipakai (perintah user 11 Nov 2026 17:24):

1. Media pendukung baru (infografis, tabel, screenshot bukti).
2. Sudut pandang baru dari update algoritma Google terbaru.
3. Sudut pandang era AI (AI Overviews, jawaban AI, korelasi vs sebab-akibat).
4. Opini baru bila perlu.

Di luar itu, nilai tambah yang dihitung dalam standar ini:

- **Koreksi premis** — klaim yang salah diluruskan ke sumber primer
  (lihat §3). Artikel yang jujur tentang keterbatasannya lebih bernilai
  daripada artikel yang mempertahankan angka lama.
- **Angka bersumber** — klaim tanpa sumber dihapus atau diganti angka
  bersumber, dengan sumber + tahunnya ditulis jelas.
- **Tabel baru** yang merangkum inti artikel (lihat §5).
- **Infografis baru** (lihat §4).
- **FAQ baru** pola Rank Math + FAQ lama yang masih benar dipertahankan.
- **Ringkasan** poin penting setelah pembuka (lihat §7).
- **Tautan internal ke cluster** yang relevan (lihat §6).
- **Bukti visual** — screenshot resmi atau foto nyata, bukan ilustrasi
  yang menyamar sebagai bukti (lihat §4).

## 3. Cek premis dulu (sebelum produksi)

- ~10 menit per artikel: baca isi penuh, verifikasi klaim ke sumber
  resmi/primer.
- Klaim tanpa sumber → hapus atau ganti dengan angka bersumber. Jangan
  dipertahankan.
- Laporkan konflik sumber; pakai sumber resmi sampai user memutuskan lain.
- Contoh pilot: bobot backlink diluruskan (bukan tiga besar faktor peringkat
  — Gary Illyes 2023/2024; PageRank sendiri tetap bagian dari sistem
  peringkat inti Google); harga polling tanpa sumber diganti angka survei
  Ahrefs (US$361,44 niche edit / US$77,80 guest post, 450 situs).
- Periksa dulu inventaris audit (`raw/seo-link-building/analysis.csv`)
  sebelum menyatakan suatu artikel/cluster belum ada — pencarian REST
  hanya menampilkan 10 hasil teratas dan pernah membuat pemetaan salah
  (13 Nov 2026 14:33: Ask sempat diarahkan ke Skyscraper, Buy ke White
  Hat SEO, padahal artikel Outreach Email, Guest Blogging, "Haruskah
  Membeli Backlink?" dan "Cara Beli Backlink" sudah ada).

## 4. Media

- **Featured TETAP yang sudah live.** Jangan buat featured baru, kecuali
  user memerintahkan. Konsep featured Garuda: sinematik dominan kuning
  (#FFFF00/#FFEB00, palet hitam/putih/charcoal), 1200×675 WebP,
  watermark kecil "GARUDA SEO" kanan bawah, tanpa teks lain.
- **Semua gambar lama di dalam artikel DIPERTAHANKAN.** Jangan hapus media
  apa pun tanpa konfirmasi user (aturan global media 12 Nov 2026 18:50).
  Berlaku untuk semua situs/artikel, termasuk draf Blogspot.
- **Pengecualian — gambar BOLEH DIGANTI bila sudah tidak relevan**
  (aturan user 13 Nov 2026 14:10). Diganti dengan gambar yang relevan,
  bukan sekadar dihapus.
  - Cara menilai relevansi (ide disetujui user 13 Nov 2026 14:16): tiap
    gambar dicek terhadap teks di sekitarnya. Tidak relevan bila:
    screenshot tampilan tool/situs yang sudah berubah versi; ilustrasi
    berisi angka/nama yang sudah tidak berlaku; foto produk/merek yang
    sudah tidak ada atau ganti nama; gambar generik yang isinya tidak
    nyambung dengan bagiannya.
  - Urutan pengganti: (1) screenshot baru dari sumber resmi yang sama;
    (2) foto nyata subjek yang sekarang; (3) infografis baru yang
    merangkum poin bagiannya; (4) ilustrasi sinematik gaya Garuda.
    Dilarang: gambar AI yang disajikan seolah foto nyata.
  - Cara kerja: draf memuat daftar penggantian (gambar lama → alasan →
    gambar baru → alt/caption baru); user menyetujui sekali per batch,
    bukan per gambar. Berkas lama tetap disimpan di Pustaka Media —
    hanya bloknya yang diganti, jadi bisa dikembalikan bila keliru.
- **STANDAR BAKU INFOGRAFIS — konsep "Infographic Elements V.1"**
  (aturan user 13 Nov 2026 15:07, ditetapkan sebagai standar baku
  15:09): ini standar infografis artikel untuk isi umum. Tata letak DAN
  warna mengikuti template V.1 — latar terang; palet teal #26B2D3,
  oranye #E96F2C, gelap #2B3A42, latar #F2F2F2 (diambil dari template).
  Elemen tata letaknya: donat (INFO1), lingkaran pangsa/market share,
  diagram core concept (pusat + node), piramida/piramida prioritas.
  Ukuran 900×1200, tanpa baris sumber, branding "GARUDA SEO" kanan
  bawah. Dua jenis:
  - Infografis komprehensif gaya V.1 (donat + core concept + piramida):
    cara kerja, nilai/dampak, faktor algoritma. Subjudul memakai framing
    user bila ada ("Bukan sinyal terkuat lagi — tapi tetap pemain kunci",
    untuk backlink).
  - Infografis cara/praktik (mis. "5 Cara Aman Mendapat Backlink").
  - Konsep V.1 ini MENGGANTIKAN palet lama (navy + #FFD400) untuk
    infografis artikel. Gambar unggulan (featured) TETAP sinematik
    dominan kuning — itu standar yang berbeda dan tidak berubah.
  - PENGECUALIAN (keputusan user 13 Nov 2026 15:08): 5 infografis yang
    sudah dibuat sebelum aturan ini (34430: komprehensif 9 faktor,
    pop-up, exact-match-domain; AI Overviews: cara kerja + 6 langkah)
    TETAP dengan palet navy — tidak dibuat ulang. V.1 dipakai mulai
    infografis baru berikutnya.
  - PEMBARUAN 13 Nov 2026 17:07 (user, "Konsep infografis seperti ini.
    Boleh penuh warna"): 3 infografis 34430 DIBUAT ULANG ke V.1 penuh
    warna (latar terang, teal/oranye/gelap) — pengecualian di atas
    dicabut untuk ketiganya atas permintaan user. 2 infografis AI
    Overviews tetap navy sampai user memutuskan lain.
  - TEKS LEBIH BESAR UNTUK HP (permintaan user 13 Nov 2026 17:04):
    teks isi/deskripsi di dalam infografis minimal ~20px pada lebar
    900px (naik ~20-25% dari sebelumnya); judul dan angka besar ikut
    dibesarkan. Bila tidak muat, pendekkan kalimatnya — jangan kecilkan
    font kembali dan jangan biarkan teks meluber. Berlaku untuk semua
    infografis baru mulai 13 Nov 2026, termasuk versi V.1 ulang 34430.
- **ATURAN BAKU INFOGRAFIS DATA — "Penjelajah Data"** (aturan user 15 Nov 2026; detail di Standar Media Pendukung §2.4): infografis yang menyajikan DATA (angka, perbandingan, tren, peringkat) dibuat sebagai motion HTML "Penjelajah Data", BUKAN gambar statis — karena gambar mengecil di HP sampai teksnya tidak terbaca. V.1 di atas DICABUT (keputusan user 15 Nov 2026, "ganti semua") — Penjelajah Data berlaku untuk semua infografis. Motion 7-slide lama artikel statistik DIGANTI Penjelajah Data (pilot satu artikel dulu).
- **LAYOUT STANDAR INFOGRAFIS TIMELINE/SEJARAH** (aturan user 13 Nov
  2026 16:31, dari gambar referensi "Timeline Infographic" yang dikirim
  user): untuk infografis yang isinya urutan waktu/sejarah, pakai layout
  timeline — jalur titik-titik menanjak/diagonal, simpul tahun berbentuk
  lingkaran, tiap tahap pil/kotak warna dengan ikon, palet vibrant
  (oranye, coral, teal, biru), teks pendek per tahap. V.1 TETAP untuk
  infografis isi umum; timeline hanya untuk konten berurutan waktu.
  Ukuran mengikuti standar infografis artikel (900×1200), tanpa baris
  sumber, branding "GARUDA SEO" kanan bawah.
- **TAMBAH media baru bila perlu (aturan user 14 Nov 2026 21:40).**
  Refresh bukan hanya mempertahankan dan mengganti — bagian yang klaim
  datanya belum punya bukti visual DITAMBAHI media pendukung: screenshot
  dari sumber resmi sebagai bukti angka/fakta (dashboard, halaman harga
  resmi, hasil pencarian), infografis baru yang merangkum poin bagiannya,
  atau foto nyata bila subjeknya nyata. Media ditambah karena memperkuat
  klaim, bukan hiasan: tiap media baru harus menjawab "bukti apa yang
  ditunjukkannya". Urutan pilihan sama seperti pengganti di atas
  (screenshot resmi → foto nyata → infografis → ilustrasi sinematik);
  bila screenshot resmi tidak bisa diambil, pakai foto nyata atau
  infografis baru — jangan screenshot sumber sekunder yang disajikan
  seolah bukti.
- **Screenshot bukti HARUS di Pustaka Media** — jangan pernah menumpang di
  layanan screenshot eksternal (thum.io dsb.). Bila screenshot resmi tidak
  bisa diambil, penggantinya foto nyata, bukan screenshot sumber sekunder
  (aturan user 12 Nov 2026 17:25).
- Alt text terisi untuk semua media baru; caption jujur (sumber + tahun
  bila foto nyata). Foto nyata subjek tertentu WAJIB foto asli dengan
  sumber di caption; gambar AI sinematik hanya untuk gambar unggulan,
  sebagai ilustrasi suasana, bukan dokumentasi.

## 5. Struktur tambahan (wajib di tiap artikel refresh)

- 1 tabel baru yang merangkum inti artikel (jenis, perbandingan, atau angka).
- 5 FAQ pola Rank Math (sebelum Referensi). FAQ lama yang tidak masuk blok
  baru dipertahankan sebagai teks biasa bila isinya masih benar.
- Referensi di akhir artikel:
  - HANYA situs luar (asing) berkredibilitas tinggi
    (aturan user 13 Nov 2026 13:18).
  - BUKAN kompetitor kita — bukan agensi/blog SEO lain yang menjual jasa SEO.
  - Satu domain cukup SATU tautan hidup (aturan 12 Nov 2026 17:08).
  - Semua URL dicek HTTP 200 via curl sebelum pemasangan.
- Penutup: H2 "Kesimpulan" diganti "Sebelum Memutuskan" (pola house).
- Daftar isi manual diperbarui bila ada H2 baru.
- Sumber HANYA lewat tautan Referensi — tidak disebut/dipromosikan di
  intro, isi, caption, atau Metodologi. Tidak ada ajakan untuk mengutip.

## 6. Tautan internal ke cluster (aturan user 13 Nov 2026 14:21)

- Setiap bagian artikel yang punya cluster yang cocok HARUS ditautkan ke
  cluster itu (tautan internal, anchor alami pada frasa yang relevan).
- Bila cluster-nya belum ada, BUATKAN RENCANANYA (judul + garis besar isi)
  — cluster baru dibuat mengikuti antrean.
- Topik yang melanggar kebijakan (mis. cara membeli backlink untuk
  memanipulasi peringkat) TIDAK dibuatkan cluster cara-melakukannya —
  tautkan ke artikel peringatan/kebijakan yang relevan. Namun bila artikel
  tentang topik itu SUDAH ADA di blog, tautkan ke artikel yang sudah ada
  (bukan ke artikel kebijakan umum).
- Contoh pilot ("Apa itu Backlink", bagian "4 Cara Mendapatkan Backlink"):
  Add → Cara Membuat Backlink; Earn → Link Bait; Ask → Outreach Email
  ("4 Langkah Mudah Mendapat Backlink Melalui Outreach Email"; artikel
  Guest Blogging juga ada); Buy → "Haruskah Membeli Backlink?"
  (artikel "Cara Beli Backlink Seperti Profesional" juga ada).
- Rencana cluster baru dari pilot: "Menambah Backlink Manual (Add):
  Forum, Direktori, dan Profil" — satu-satunya yang belum ada artikelnya.

## 7. Standar AI Overview (aturan user 13 Nov 2026 14:32)

Artikel harus memenuhi standar agar mudah dikutip Google AI Overviews dan
jawaban AI lainnya:

- Jawaban langsung di awal: paragraf pertama memberi definisi singkat
  (1–2 kalimat) yang menjawab pertanyaan utama artikel.
- Ringkasan poin penting ("Ringkasan") setelah pembuka: 3–4 butir singkat
  berisi kesimpulan utama artikel (fakta + angka kunci bila ada).
- Heading berupa pertanyaan untuk bagian-bagian utama, bila wajar
  ("Apa itu…?", "Apakah … masih penting?").
- Jawaban langsung di bawah tiap heading: kalimat pertama tiap bagian
  menjawab pertanyaan heading-nya, baru penjelasan menyusul.
- Data terstruktur: tabel, daftar bernomor, dan blok FAQ Rank Math (skema FAQ)
  — mesin AI mudah mengutipnya.
- Klaim faktual bersumber (Referensi, lihat §5) dan ditulis sebagai korelasi
  bila memang korelasi, bukan sebab-akibat.
- E-E-A-T terlihat: definisi tepat, istilah dijelaskan, angka berlabel
  sumber dan tahunnya.
- Kalimat pendek dan jelas; tanpa jargon yang tidak dijelaskan.

## 8. Aturan paragraf

- Maks. 2 kalimat per paragraf (aturan baku Garuda).
- SATU kalimat TIDAK BOLEH terbelah menjadi dua blok `<p>` (paragraf pertama berakhir tanpa tanda akhir kalimat, paragraf berikut dimulai huruf kecil melanjutkan kalimat yang sama). Checker paragraf TIDAK mendeteksi cacat ini — tiap belahan bisa <25 kata sehingga lolos hitungan — jadi wajib dicek manual di HTML live: setiap blok `<p>` harus diakhiri tanda akhir kalimat (`.`, `!`, `?`) kecuali pengantar daftar/tabel yang diakhiri `:`. Contoh nyata yang lolos gate (14 Nov 2026, "Cara Riset Keyword"): "Tabel ini merangkum keunggulan versi berbayar dari masing-masing alat, memungkinkan Anda untuk" + "memaksimalkan strategi SEO melalui fitur tambahan yang tidak tersedia dalam versi gratis." — diperbaiki dengan menggabung kedua blok menjadi satu paragraf. (Aturan ditambahkan ke standar atas perintah user 14 Nov 2026 21:34.)
- Jalankan `~/workspace/cek-aturan-paragraf.py` pada draf sebelum pemasangan;
  harus 0 pelanggaran.

## 9. Pemasangan & verifikasi

- Pasang SATU artikel dalam satu waktu, satu editor WP per situs.
- Verifikasi live secara anonim (HTTP 200 + probe isi) sebelum dilaporkan:
  featured, alt, tabel, infografis, 5 FAQ, Referensi hidup, klaim lama yang
  dihapus sudah 0, tanggal terbaru, judul/slug tidak berubah.
- GATE PRA-TERBIT QC (user 13 Nov 2026 19:01, berlaku SEMUA situs): sebelum
  artikel dilaporkan "selesai + terverifikasi", periksa STRUKTUR PARAGRAF di
  HTML live — tiap paragraf blok `<p>` terpisah, 0 kalimat menempel (pola
  huruf kecil + titik + huruf besar tanpa spasi), 0 kalimat terbelah menjadi
  dua blok `<p>` (lihat §8), tidak ada paragraf raksasa
  hasil gabungan. Checker draf BUKAN bukti live. Bila gagal, perbaiki dulu,
  baru laporkan selesai. Divisi Quality Control memegang gate ini.
- Klaim "live terverifikasi" dari tugas browser saja TIDAK cukup — induk
  memverifikasi sendiri via curl (pelajaran dari insiden Janji Jiwa:
  artikel masih berstatus terjadwal, bukan terbit).
- Laporkan ke user: apa yang berubah, media apa yang dipertahankan, dan apa
  yang masih butuh keputusan user.

## 10. Urutan antrean (dari audit 13 Nov 2026)

- Pilot: "Apa itu Backlink" (46474) — pola acuan, sudah live.
- P0: 46 artikel bergambar rusak (138 URL 404, file lama 2020–2022).
- P1: 21 artikel pilar (Apa itu Backlink sudah selesai; berikutnya 9 Faktor
  Ranking Google, Sejarah SEO, dst.).
- P2: 160 artikel bukti lemah. P3: 291 artikel sisanya.
- Catatan: tanpa data GSC, urutan P1 disusun dari kondisi + tingkat penting
  saja. Bila data GSC tersedia, urutkan ulang berdasarkan impresi yang turun.

## 11. Berkas acuan

- Audit: `~/workspace/garuda-website/inventaris-seo-link-building-2026-11-13.md`
- Data mentah: `~/workspace/garuda-website/raw/seo-link-building/`
- Pilot: `~/workspace/garuda-website/media-seo-link-building/apa-itu-backlink/`
  (`draf-edit-apa-itu-backlink.md`, 2 infografis + generator PIL-nya)
- Skill: `~/workspace/custom-skills/garuda_website_article_refresh/SKILL.md`
- Standar media franchise (pola yang sama dipakai untuk cluster bisnis):
  `~/workspace/garuda-website/rencana-franchise-batch1-2026-11-12.md`

## 12. Riwayat perubahan standar

- 11 Nov 2026: refresh bukan tulis ulang; gaya tidak diubah; cek premis dulu.
- 12 Nov 2026: aturan global media (jangan hapus); satu domain satu tautan
  hidup; screenshot gagal diganti foto nyata; tanggal terbit di-update;
  featured sinematik kuning, foto nyata di dalam artikel.
- 13 Nov 2026: Referensi hanya situs luar berkredibilitas tinggi, bukan
  kompetitor; aturan ganti gambar tidak relevan (+ kriteria, urutan
  pengganti, persetujuan per batch); tautan internal ke cluster (+ rencana
  cluster bila belum ada); standar AI Overview; konsolidasi seluruh aturan
  ke dokumen ini; konsep infografis V.1 (tata letak + warna teal/oranye)
  masuk standar, menggantikan palet navy + #FFD400 untuk infografis artikel.
- 14 Nov 2026: §4 media dokumen ini DIGANTIKAN oleh Standar Media
  Pendukung (`~/workspace/garuda-blog/standar-media-pendukung.md`) sebagai
  acuan tunggal media — §4 tetap dibaca sebagai ringkasan, bila
  bertentangan soal media yang berlaku adalah standar media. Standar
  artikel uji coba dikunci FINAL (pilot "Apa itu Backlink" disetujui user
  22:59).
- 15 Nov 2026: aturan baku "Penjelajah Data" untuk SEMUA infografis (motion HTML, bukan gambar statis); V.1 dicabut; motion 7-slide artikel statistik diganti Penjelajah Data (pilot satu artikel dulu); inventaris 34 artikel statistik + rencana rollout 4 gelombang.
