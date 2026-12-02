# Standar Urutan Keyword → Judul SEO → URL

**Status:** v2.0 BERLAKU — disetujui pemilik 3 Desember 2026 ~01:49 ("Ya, berlakukan standar ini"). Perluasan dari v1.0 (BERLAKU sejak 3 Des 2026 ~01:16, GitHub commit `4474cea9`).
**Menggabungkan:** standar v1.0 (3 Des 2026) · `rencana-focus-keyword-judul.md` (28 Nov 2026) · `standar-konten-data-driven.md` §4.2 · `format-penulisan-v2.1.md` · aturan pemilik 26–28 Nov 2026.
**Berlaku untuk:** SEMUA situs yang dikelola — **kecuali artikel BERITA** (putusan pemilik 3 Des 2026 ~02:07: "Berita tidak dalam standar SEO").

---

## 0. Urutan (tiga langkah, tidak boleh dibalik)

Sebelum membuat artikel, urutannya TETAP — **focus keyword dulu, baru judul SEO, baru URL**. Rincian tiap langkah ada di §1 (keyword), §2 (judul), §3 (URL).

---

## 1. Focus keyword — memilih dan menetapkan

### 1.1 Syarat keyword

- **Focus keyword = istilah yang benar-benar dicari orang**, punya demand pencarian, ditentukan di awal perencanaan dari riset. Keyword adalah istilah pencarian yang nyata, bukan rangkaian kata yang dirangkai dari judul.
- **JANGAN PERNAH mengarang keyword dari kata-kata judul.** Preseden salah: "warga Indonesia masih offline" pernah diusulkan menggantikan "pengguna internet Indonesia" hanya karena frasa itu ada di judul — TIDAK ADA yang mencari frasa itu; keyword yang benar tetap "pengguna internet Indonesia" (§5, preseden U2).
- **Satu artikel, satu focus keyword**, didukung kata kunci turunan yang terkait erat. Tidak ada dua keyword, tidak ada keyword ganda.
- **Data-riset wajib memuat catatan format SERP 10 besar** untuk keyword itu (mulai U10): format apa yang mendominasi (panduan langkah? daftar? apa yang ditanyakan? judul mereka?) — bukan sekadar verifikasi angka di sumber primer.

### 1.2 Penempatan wajib

Focus keyword wajib ada di:

| Posisi | Aturan |
|---|---|
| Judul SEO | Verbatim, ≤60 karakter (§2) |
| Paragraf pembuka | Wajib — ditegakkan QC sejak gate U7 (temuan F3); kelalaian gate sebelumnya (U1) disebut oversight, bukan pencabutan aturan |
| Slug | = keyword bentuk slug (§3) |
| Alt gambar | Di alt gambar utama; diperiksa saat paket instal dibuat (alt ada di paket/media, bukan di draf) |
| Meta description | Verbatim, 140–160 karakter (§2.5) |

- **H2 TIDAK wajib memuat keyword.** Dicatat faktual: 0 H2 memuat keyword di satu pun dari 11 draf program data-driven (28 Nov 2026) — aturan pemilik yang dipakai di sini menyebut judul, pembuka, alt, dan slug, sehingga H2 tidak dijadikan syarat.
- Penempatan keyword diukur dengan grep atas draf di disk (huruf kecil, frasa persis): judul / slug (bentuk ber-strip) / kalimat pembuka / paragraf pertama / jumlah H2 isi yang memuat keyword / total kemunculan di berkas.

### 1.3 Keyword TETAP — tidak pernah diubah agar cocok judul

- **Keyword ditentukan DI AWAL, termasuk judul.** Judul DITURUNKAN dari keyword; bila judul tidak memuat keyword, yang diubah adalah JUDUL, bukan keyword.
- Keyword yang sudah ditetapkan di rencana/draf adalah TETAP. Perubahan judul, pembuka, atau slug mengikuti keyword — tidak sebaliknya.
- Bila judul diubah, kalimat pembuka ikut menyesuaikan (supaya tetap memuat keyword); slug TIDAK mengikuti judul (§3).

---

## 2. Judul SEO — diturunkan dari focus keyword

### 2.1 Syarat judul

- **Judul WAJIB memuat focus keyword verbatim, ≤60 karakter, bombastis-formal** (keputusan pemilik 28 Nov ~04:51). Judul tetap wajar dibaca manusia — bukan tempelan keyword yang kaku.
- Judul diturunkan dari keyword — bukan sebaliknya.

### 2.2 Judul wajib memuat 4 unsur (aturan standar dan baku, pemilik 28 Nov ~22:35)

| # | Unsur | Arti | Contoh |
|---|---|---|---|
| 1 | ANGKA | Jumlah butir/cara/langkah isi (angka judul = jumlah butir isi) | 55 Juta, 12 Titik, 5 Cara |
| 2 | POWER WORD | Kata pemikat/manfaat | Proven, Fast, Complete, Ultimate, Best, Easy, Praktis |
| 3 | FOCUS KEYWORD | Verbatim | "pengguna internet Indonesia" |
| 4 | JANJI | Hasil/manfaat yang dijanjikan ke pembaca | Get Paid, First Client, First Sale, Masih Offline |

- Total ≤60 karakter (aturan §2.1 tetap berlaku). Judul yang hanya memuat keyword + angka belum cukup.
- **4 unsur dipakai bila relevan — jangan memaksakan** (putusan pemilik 3 Des 2026 ~02:08: "Jika relevan, gunakan 4 unsur. Tapi jangan memaksakan"). Bila satu unsur — terutama JANJI atau power word — tidak cocok dengan isi/topik dan memaksakannya akan mengubah fakta atau terdengar dipaksakan, unsur itu BOLEH tidak dipakai: judul 3 unsur yang jujur lebih baik daripada 4 unsur yang dipaksakan. Gate TIDAK menggagalkan judul semata-mata karena satu unsur tidak relevan, selama keyword verbatim + ≤60 karakter terpenuhi.
- Berlaku semua artikel SEO (Garuda, PBN, data-driven, Trio). **Kecuali BERITA — berita tidak dalam standar SEO** (putusan pemilik 3 Des 2026 ~02:07). Penegakan: dicek di gate draf dan saat instal.
- Contoh patuh (usulan terverifikasi Python, rencana 28 Nov 2026): "Pengguna Internet Indonesia: 55 Juta Masih Offline" (50 kar); "Jumlah UMKM di Indonesia: 56 Juta, 60% PDB, Ekspor Hanya 16%" (60 kar — tepat di batas); "Perilaku Belanja Online Gen Z: Scroll, Lalu Checkout" (52 kar).

### 2.3 Bila judul tidak memuat keyword — ubah JUDUL

- Judul kini yang tidak memuat keyword verbatim mendapat judul usulan (bukan keyword yang diubah). Usulan judul dihitung panjangnya dengan Python dan keyword verbatim-nya diverifikasi dengan grep.
- Keadaan saat standar ini ditulis (28 Nov 2026): **1 dari 12 artikel patuh (U6 "transaksi QRIS")**; 11 perlu usulan judul. Per-artikel: lihat `rencana-focus-keyword-judul.md`.

### 2.4 Judul artikel SUDAH LIVE

- Perubahan judul di artikel live berarti perubahan URL + redirect + gate ulang: **jangan diputuskan sendiri — perlu keputusan pemilik.** Yang tercatat perlu keputusan pemilik: TikTok (post 52425) dan U2 (post 52444).
- **Perhatian waktu:** bila gate draf atas artikel itu sudah diminta dan verdict menunggu, JANGAN ubah judul sekarang — perubahan membatalkan gate yang sedang berjalan; putuskan sesudah verdict keluar (preseden U4, 28 Nov 2026).

### 2.5 Meta description

- **Meta description 140–160 karakter, 1–2 kalimat, memuat keyword verbatim** (berlaku mulai U9).
- **Excerpt = meta description persis** di setiap instalasi. Excerpt tampil sebagai subtitle di bawah judul dan deskripsi item di RSS — excerpt yang salah adalah temuan wajib gate live.

### 2.6 Berita dikecualikan — tidak dalam standar SEO

- **Artikel BERITA tidak dalam standar ini** (putusan pemilik 3 Des 2026 ~02:07: "Berita tidak dalam standar SEO").
- Berita TIDAK wajib: focus keyword (§1), judul 4 unsur (§2.2), slug = keyword (§3), maupun meta description memuat keyword verbatim (§2.5).
- Judul berita ditulis faktual mengikuti peristiwa — tanpa angka/power word/janji yang dipaksakan. Gate draf dan instal TIDAK memeriksa berita terhadap standar ini.
- Berlaku semua berita di semua situs (Garuda news-harian, Citizen news harian, berita PBN/LoD).

---

## 3. URL (slug) sesuai focus keyword

- Slug = focus keyword dalam bentuk slug: huruf kecil, spasi → tanda hubung (-), tanpa kata tambahan, tanpa angka/tahun.
- Contoh: "pengguna internet Indonesia" → `pengguna-internet-indonesia`; "skill SEO specialist" → `skill-seo-specialist`.
- Slug TIDAK mengikuti judul — judul diturunkan dari keyword dan wajib memuat keyword, tetapi slug hanya keyword itu sendiri.
- Slug target per artikel (program data-driven): lihat `rencana-focus-keyword-judul.md` (aturan 6 + tabel slug target).
- Artikel SUDAH LIVE yang slug-nya bukan keyword perlu keputusan pemilik sebelum slug diubah (ubah slug = ubah URL + redirect + gate ulang) — jangan diubah sendiri.

---

## 4. Penegakan

- **Gate draf:** focus keyword di header draf; judul memuat keyword verbatim + ≤60 kar + 4 unsur; slug = keyword bentuk slug; keyword ada di paragraf pembuka; meta 140–160 kar memuat keyword verbatim.
- **Berita dikecualikan dari semua pemeriksaan di atas** (§2.6) — tidak ada focus keyword wajib, judul 4 unsur, slug = keyword, atau meta keyword untuk berita.
- **Saat instal:** slug diisi dari keyword, bukan dari judul; excerpt = meta persis (diperiksa dari REST segar sebelum minta gate live); alt gambar utama memuat keyword.
- **Pengukuran penempatan** memakai grep atas draf di disk (§1.2) — bukan dari ingatan.
- **H2 tidak diperiksa untuk keyword** (§1.2); alt diperiksa saat paket dibuat, bukan saat draf (§1.2).

---

## 5. Preseden yang mengikat

- **U2 (28 Nov 2026):** keyword TIDAK PERNAH diubah agar cocok judul. Pada 28 Nov ~13:37–13:39 keyword U2 sempat diubah menjadi "warga Indonesia masih offline" (header draf diubah + tugas Rank Math diluncurkan) atas salah tafsir pesan pemilik. Pemilik mengoreksi ("Mengapa mengubah fokus keyword..", "Focus keyword itu ditentukan di awal. Termasuk judul!!!!") — perubahan DIBATALKAN total: header draf dikembalikan ke "pengguna internet Indonesia" (md5 kembali `e5cc109c`, sama persis seperti sebelum edit, terverifikasi dari disk); tugas SI dibatalkan sebelum bekerja; DB terverifikasi: `rank_math_focus_keyword` post 52444 tetap "pengguna internet Indonesia", tidak ada jejak "warga Indonesia masih offline" di DB.
- **Post 53524 (Garuda Website, 3 Des 2026):** judul lama "5 Cara Terbukti Membaca Laporan Tautan Google Search Console" dinilai pemilik janggal — "Terbukti" tidak cocok untuk cara membaca. Judul baru: "5 Cara Praktis Membaca Laporan Tautan Google Search Console" (59 kar). Focus keyword "laporan tautan google search console" (= slug) tetap, dan judul baru memuatnya verbatim.
- **U7 F3 (28 Nov 2026):** keyword wajib di paragraf pembuka — ditegakkan QC sejak gate ini; kelalaian gate sebelumnya (U1) disebut oversight, bukan pencabutan aturan. Resep F3: ubah kalimat pembuka menjadi "Industri esports Indonesia mencatat 154,9 juta pemain gim pada 2024, menurut Laporan Peta Ekosistem Gim Indonesia (PEGI) 2024 yang dikutip ANTARA." (21 kata; awalan tetap LOLOS 0).
- **U6 (28 Nov 2026):** satu-satunya dari 12 artikel yang patuh di posisi judul — "Transaksi QRIS Melonjak 148%, tetapi Pengguna Masih Sedikit" (59 kar) memuat "transaksi QRIS" verbatim; pembuka dan slug juga patuh.
- **U4 (28 Nov 2026):** gate draf sudah diminta dan verdict menunggu — perubahan judul sekarang membatalkan gate yang berjalan; putuskan sesudah verdict keluar.

---

## 6. Hubungan dengan standar lain

- `standar-artikel-seo-pbn.md` §5.5 sudah memuat "URL = kata kunci fokus" untuk situs PBN; dokumen ini menjadikan urutan tiga langkahnya baku untuk SEMUA situs. Rumus judul PBN 3 unsur (§5.5) tetap sebagai dasar; unsur ke-4 (JANJI) ditambahkan bila relevan, jangan dipaksakan (putusan pemilik 3 Des ~02:08).
- `format-penulisan-v2.1.md` — aturan format penulisan (paragraf, awalan, suara Garuda); standar ini mengatur keyword, judul, dan URL-nya.
- `standar-konten-data-driven.md` §4.2 — aturan keyword + judul untuk artikel data-driven; standar ini adalah versi lengkapnya yang berlaku umum.
- `standar-artikel-statistik.md` v1.0 — judul artikel statistik mengikuti standar ini (keyword verbatim, ≤60 kar, 4 unsur), dengan pembuka bombastis + Ringkasan angka/poin di awal sebagai kekhususan statistik.

---

## Riwayat

- **v1.0 — 3 Desember 2026:** aturan urutan tiga langkah ditetapkan pemilik (ditegaskan ~01:07 sesudah perbaikan judul post 53524; diperintah masuk GitHub ~01:08, "Ini aturan standar dan baku.. Untuk seluruh situs."). Push GitHub `4474cea9` (md5 `0d945002`).
- **v2.0 — 3 Desember 2026 (R&D):** perluasan menjadi standar lengkap atas perintah pemilik ("Buat juga standar fokus keyword, judul SEO dan slug nya" + "Fokus keyword+ judul SEO"). Menambah §1 (memilih dan menetapkan keyword, penempatan wajib, keyword TETAP), §2 (judul 4 unsur, judul live, meta), §4 (penegakan + pengukuran grep), §5 (preseden U2/U7 F3/U6/53524/U4), §6 (hubungan standar). §0 dan §3 tidak berubah dari v1.0. Disetujui pemilik 3 Des 2026 ~01:49. BERLAKU.
- **Amandemen 3 Desember 2026 ~02:07 (putusan pemilik: "Berita tidak dalam standar SEO"):** artikel BERITA dikecualikan dari seluruh standar ini — tanpa focus keyword wajib, judul 4 unsur, slug = keyword, maupun meta keyword (§2.6). Berlaku semua berita di semua situs.
- **Amandemen 3 Desember 2026 ~02:08 (putusan pemilik: "Jika relevan, gunakan 4 unsur. Tapi jangan memaksakan"):** 4 unsur judul dipakai bila relevan — jangan memaksakan unsur (terutama JANJI/power word) yang tidak cocok dengan isi/topik (§2.2). Menutup pertanyaan PBN 3 vs 4 unsur: PBN tetap berdasar rumus 3 unsur, tambah JANJI bila relevan.
