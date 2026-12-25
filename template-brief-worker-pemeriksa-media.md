# Template Brief Worker + Pemeriksa Media Garuda Blog

PENEGAKAN-MEDIA-WORKER-2026-12-25 — pemilik 25 Desember 2026 19:55 WIB:
"pastikan worker melakukan hal yang sama saat memproduksi konten artikel".

Template ini WAJIB disertakan apa adanya pada setiap brief worker produksi
artikel Garuda Blog (artikel baru, refresh, penggabungan, perbaikan media):
penulis, pembuat media, pemeriksa, penerbit. Brief yang tidak menyertakannya
tidak membebaskan worker — standar sekali-baca
(`standar-sekali-baca-garuda-blog.md` §6) tetap mengikat dan wajib diterapkan
worker sendiri. Induk dilarang publish/share artikel yang buktinya tidak
memenuhi template ini.

## Klausul media wajib (salin ke brief worker)

1. Audit SELURUH media badan + gambar unggulan artikel ini, bukan hanya media
   yang ditunjuk pemilik. Media lama yang gagal standar dibuat ulang semuanya
   dalam pekerjaan yang sama.
2. Bentuk sah hanya:
   - foto/mockup ultra realistis detail mikro (contoh halaman = mockup utuh
     memanjang, bukan kartu padat);
   - modul adegan: adegan/subjek realistis + panel label garis halus;
   - screenshot situs/panel nyata yang diedit sah (identitas contoh.com,
     anotasi label besar, crop diperiksa);
   - infografis bentuk garis halus ber-art disengaja, hanya untuk hubungan
     sulit yang tidak bisa ditunjukkan layar nyata.
3. NOL kartun, ikon datar/generik primitif, lingkaran/kotak kasar, avatar/blob
   pastel, coretan anak TK, teks dalam kotak sebagai pengganti gambar.
   Terbaca saja tidak cukup; minimalis bukan asal jadi.
4. Tiap gambar dua tugas: mengajar poin seksinya DAN memberi jeda
   art/estetika — subjek relevan detail, komposisi/hierarki terencana, warna
   hidup terkendali, ruang napas dirancang.
5. Label terbaca tanpa zoom di desktop DAN render HP lebar 342. WebP sendiri
   <102.400 byte, metadata AI dihilangkan, turunan mobile HTTP 200 termuat.
   Caption/alt deskriptif, tanpa kata "fiktif", tanpa label dapur bentuk media.
6. Gerbang QC mesin wajib EXIT 0 sebelum publish: manifest bentuk media
   (kartu-teks ≤25%), lantai huruf HP 7,2px render 342 dua polaritas untuk
   media bentuk/kartu-teks, beserta seluruh cek gerbang lain. Pengecualian
   hanya tertulis pemilik dan tercatat di keluaran gerbang.
7. Satu gambar gagal = buat ulang gambar itu. Artikel tidak dilaporkan
   selesai dan URL tidak di-share sebelum semua gambar lulus; gelombang
   berhenti pada artikel yang gagal.

## Bukti wajib dari worker pembuat

- [ ] Inventaris seluruh media lama per seksi + vonis pertahankan/buat ulang
- [ ] Lembar kontak HP342 seluruh media baru + manifest bentuk media
- [ ] Berkas media final WebP <102.400 byte, alt/caption deskriptif
- [ ] Keluaran gerbang QC EXIT 0 (draf dan, sesudah publish, HTML live)
- [ ] Paket publish exact (src/alt/caption) + penjaga hitungan

## Klausul pemeriksa terpisah (salin ke brief pemeriksa)

Pemeriksa BUKAN pembuat media/penulis artikel. Vonis pembuat sendiri tidak
sah. Pemeriksa mengisi tabel berikut untuk SETIAP gambar badan + unggulan di
render HP lebar 342 (bukan hanya lembar kontak ukuran penuh), tanpa kolom
kosong:

| Berkas | Seksi | Bentuk sah? | Art/estetika/jeda | Label HP342 | Ejaan/angka | Vonis |
|---|---|---|---|---|---|---|
| … | … | ultra realistis/modul adegan/screenshot nyata/bentuk | layak/gagal + alasan | terbaca/gagal + px gerbang | benar/gagal | LULUS/BUAT ULANG |

- Satu "gagal"/"BUAT ULANG"/kolom kosong = artikel BELUM selesai; gambar itu
  dibuat ulang lalu diperiksa ulang sebelum publish/share.
- Pemeriksa juga memvonis suara Garuda eksplisit, tautan renggang, istilah
  penting, Referensi resmi, dan unggulan terpisah dari media badan.
- Laporan selesai wajib melampirkan: URL live, judul, meta, kata/media lama
  vs baru vs referensi, keluaran gerbang EXIT 0, tabel vonis art per gambar,
  screenshot mobile, dan sisa yang belum terbukti disebut apa adanya.

## Penajaman format infografis (pemilik 25 Desember 2026 19:59 WIB)
Penajaman pemilik 25 Des 2026 19:59 WIB: bentuk infografis menyesuaikan konteks dan menggunakan beberapa format — format dipilih dari konteks seksi dan hubungan data yang diajarkan (modul adegan, dua halaman berdampingan, panel/screenshot nyata, foto ultra realistis + panel, garis halus, tabel visual, peta, alur/langkah, perbandingan, corong, anatomi, sebab-akibat, kurva/data, dsb.), bukan satu templat seragam untuk semua media/artikel; variasi format antarmedia dalam satu artikel dan antarartikel adalah kewajiban, templat yang sama diulang-ulang tanpa alasan konteks = gagal. Namun standar kualitas tetap sangat tinggi tanpa kompromi: pilihan format bebas, mutu tidak — art/estetika/jeda, detail, komposisi, label terbaca desktop+HP342, gerbang QC EXIT 0, dan vonis art per gambar pemeriksa terpisah tetap gerbang mutlak untuk format apa pun.

Brief worker wajib menyebut format terpilih per media beserta alasan konteks/hubungan datanya; pemeriksa memvonis kesesuaian format dan variasi antarmedia selain art/estetika/jeda/keterbacaan. Format seragam berulang tanpa alasan konteks = GAGAL, buat ulang dengan format yang tepat.
