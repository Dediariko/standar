# Aturan Artikel Statistik — Garuda Blog

Aturan tetap. Ditetapkan 10 November 2026 atas perintah pemilik blog.
Alasan: artikel statistik adalah dokumen referensi. Audiens mencarinya untuk info
tahun tertentu, dan banyak situs lain serta skripsi mengutipnya untuk tahun itu.

## 1. Definisi: apa itu artikel statistik

Artikel statistik adalah artikel yang isi utamanya adalah DATA ANGKA yang terikat
pada satu periode atau tahun tertentu — tabel angka, peringkat, persentase, jumlah
pengguna, ukuran pasar — di mana angka-angka itu sendiri adalah nilai artikelnya,
dan pembaca merujuk artikel itu sebagai sumber untuk periode tersebut.

### Ciri-ciri (bila 2 atau lebih terpenuhi, artikel itu artikel statistik)

1. Judul atau isi memuat angka tahun / periode data (2024, 2025, "Digital 2026",
   "Januari 2025", dst.), atau angka-angka menjadi tulang punggung isi.
2. Sumber datanya adalah laporan berkala yang terbit per tahun / per periode
   (DataReportal Digital, Gartner, BPS, Statista, dan sejenisnya).
3. Artikelnya dirujuk sebagai sumber untuk tahun itu — banyak situs mengutipnya,
   dipakai sebagai rujukan skripsi atau tulisan lain.
4. Isinya usang secara alami ketika edisi data berikutnya terbit — tetapi edisi
   lama tetap punya nilai sebagai referensi tahun itu.

### Yang BUKAN artikel statistik

Tutorial dan cara (301 Redirect, Linktree, Bookmark), konsep dan kerangka
(5 C's, Copywriting, Fili Wiese), panduan dan opini — meski memuat angka,
angkanya bukan tulang punggung isi dan tidak terikat edisi tahunan.
Artikel-artikel ini BOLEH ditulis ulang seperti biasa.

## 2. Aturan edisi

1. **Edisi lama DIBEKUKAN.** Isi, angka, dan tanggal terbit tetap apa adanya.
   Tidak ditulis ulang, tidak disegarkan tanggalnya, tidak diperbarui angkanya.
   Tidak ada penyesuaian apa pun.
2. **Edisi tahun baru = ARTIKEL BARU terpisah.** Judul dan slug baru dengan
   tahunnya, tanggal terbit baru, dan tautan ke edisi lama sebagai
   "Baca juga" / referensi.
3. **Sebelum menulis ulang artikel apa pun, periksa dulu:** apakah artikel itu
   artikel statistik (cek judul, kategori, tabel angka, sumber laporan tahunan)?
   Bila ya — JANGAN tulis ulang. Buat edisi baru.
4. **Bila artikel statistik terlanjur ditulis ulang**, kembalikan edisi lama
   dari Revisi WordPress (catatan revisi tersimpan di editor pos — BUKAN dari
   web arsip), lalu pindahkan konten baru ke artikel baru yang terpisah.

## 3. Contoh

- **Benar:** "Data Pengguna Internet di Indonesia 2025" (edisi 2025-12-30) dan
  "Data Pengguna Internet di Indonesia 2026" sebagai artikel baru terpisah.
- **Pelanggaran (diperbaiki 10 Nov 2026):** "Dampak Media Sosial pada Bisnis"
  edisi 2024 (26 Nov 2024, 775 kata) tertimpa data Jan 2025 + Okt 2025 pada
  tulis ulang AI #3. Perbaikan: kembalikan edisi 2024 dari Revisi WordPress,
  terbitkan konten 2025 sebagai artikel baru.
- **Catatan kejujuran:** edisi 2024 "Dampak Media Sosial" memuat klaim
  "27 juta menjadi 202,6 juta pengguna" yang tidak ditemukan sumbernya. Bila
  edisi lama dikembalikan verbatim, klaim itu ikut kembali apa adanya sebagai
  dokumen historis — bukan sebagai fakta yang dibenarkan.

## 4. Daftar artikel statistik

Daftar lengkap hasil klasifikasi: `klasifikasi-artikel-statistik.md`
(dibuat 10 Nov 2026 dari CSV 1.431 artikel). Setiap artikel statistik baru
yang terbit WAJIB ditambahkan ke daftar itu dengan tahun edisinya.

## 5. Media — infografis sebagai motion "Penjelajah Data" (aturan baku)

Aturan baku (user 15 Nov 2026, berlaku untuk setiap kebutuhan media
infografis): infografis artikel statistik dibuat sebagai motion HTML
"Penjelajah Data" — BUKAN gambar statis.

1. **Format:** satu kotak motion berisi 3 angka kunci (penghitung animasi),
   tombol geser tahun bila ada data 2 tahun sebanding, batang perbandingan
   (mis. adopsi vs dampak), branding "GARUDA SEO" + catatan tambahan bila
   ada + baris kredit WAJIB yang menaut ke artikel itu sendiri (format:
   <a>Judul Artikel</a> by Garuda Website). TANPA baris sumber eksternal
   — sumber sudah ada di Referensi di bawah artikel (aturan user
   15 Nov 2026). Baris kredit itu PENTING: itulah tautan yang otomatis
   didapat saat orang melakukan embed.
2. **Teks adalah teks HTML asli** yang me-reflow di HP — bukan teks di dalam
   gambar.
3. **Responsif:** container width:100% (maks 720px), kartu penghitung
   flex-wrap:wrap (flex:1 1 150px, min-width:0), menumpuk ke bawah di
   ≤560px. Diuji di HP 360px: tidak ada geser kiri-kanan, tidak ada kartu
   terpotong.
4. **Satu file mandiri tanpa dependensi eksternal** + versi semat untuk blok
   Custom HTML WordPress; menghormati prefers-reduced-motion.
5. **Alasan:** infografis gambar mengecil utuh di HP — landscape 1200px
   tampil skala 0,26, teks ~7px, tidak terbaca (inventaris 15 Nov 2026:
   34 artikel statistik, `inventaris-statistik-penjelajah-data.md`).
6. **Pengecualian:** gambar statis hanya bila visualnya tidak bisa dibangun
   dalam HTML (peta, tangkapan layar antarmuka asli, foto). Bila dipakai,
   teks di dalamnya harus tetap terbaca di HP 360px (orientasi portrait
   atau dipecah beberapa gambar).
7. **Motion 7-slide lama DIGANTI Penjelajah Data** (keputusan user 15 Nov
   2026) — bukan didampingi. Berkas motion lama tetap di Pustaka Media
   (aturan global media: jangan hapus).
8. **Featured tetap sinematik** (standar terpisah); paket media: 1 featured + 4 infografis statis + 1 motion Penjelajah Data + 5 tabel + 5 FAQ + Metodologi + Referensi + screenshot bukti. Infografis statis dipasang BERDAMPINGAN dengan motion (ralat user 16 Nov 2026 18:26).
9. **Warna teks WAJIB eksplisit** (color di CSS tiap elemen teks) — warna
   tema (mis. h2 gelap) menimpa warna putih warisan dari container; judul
   motion sempat tampil gelap di atas latar gelap di halaman live
   (pilot Internet 2026, 15 Nov 2026). Periksa judul di halaman live,
   bukan hanya di pratinjau editor.
10. **Kotak semat di bawah motion:** textarea readonly berisi kode lengkap
    motion + tombol "Salin Kode Embed" + skrip salin clipboard. TANPA judul
    H3 dan TANPA paragraf keterangan (perintah user 11 Nov 2026). Preceden
    live: kotak embed motion TikTok 2025 (11 Nov 2026).

## Perubahan 16 November 2026

- **Paket media (ralat user 16 Nov 2026 18:26, "Ralat infografis statis juga pasang"):** 1 featured + 4 infografis statis + 1 motion Penjelajah Data + 5 tabel + 5 FAQ + Metodologi + Referensi + screenshot bukti. Infografis statis data dipasang BERDAMPINGAN dengan motion. Penafsiran sebelumnya ("aturan baru menghapus infografis statis", dari jawaban user "Sesuai aturan baru ya" 18:15) SALAH dan sudah diralat — jangan ulangi. Preseden: artikel Penduduk Bengkulu #1 sempat dilepas 4 infografis statisnya (18:18), lalu dipasang kembali.
- **Referensi tanpa URL mentah panjang (user 16 Nov 2026 18:22, "Pastikan untuk artikel selanjutnya juga" — berlaku SEMUA artikel ke depan):** judul sumber menjadi teks tautan (anchor text); URL mentah yang panjang TIDAK ditampilkan sebagai teks — URL 141 karakter meluber keluar layar HP 360px (terbukti di artikel Penduduk Bengkulu, URL PDF PKP terpotong di tepi kanan; preseden sama di artikel Gibran). Draf ditulis langsung dengan format ini, bukan diperbaiki saat pemasangan.
